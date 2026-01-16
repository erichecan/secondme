#!/usr/bin/env python3
"""
Daily Briefing Generator for SecondMe Digital Twin.

This script generates a morning briefing by:
1. Loading user identity from L4 (Core Values).
2. Loading current context from L1 (Current Projects).
3. Fetching today's calendar events from Google Calendar.
4. Fetching and triaging recent emails from Gmail.
5. Generating a Markdown summary file.
6. Optionally sending the briefing via email.

Usage:
    python daily_briefing.py --memory-path /path/to/secondme/记忆系统

Requirements:
    - pyyaml
    - google-auth-oauthlib
    - google-api-python-client
"""

import argparse
import os
import smtplib
from datetime import datetime, timedelta
from email.mime.text import MIMEText
from pathlib import Path

try:
    import yaml
except ImportError:
    print("Error: pyyaml is required. Install with: pip install pyyaml")
    exit(1)

# Google API imports (optional - graceful degradation if not available)
GOOGLE_API_AVAILABLE = False
try:
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    from googleapiclient.discovery import build
    GOOGLE_API_AVAILABLE = True
except ImportError:
    pass

# Google API scopes
SCOPES = [
    'https://www.googleapis.com/auth/calendar.readonly',
    'https://www.googleapis.com/auth/gmail.readonly',
    'https://www.googleapis.com/auth/gmail.send',
]

CONFIG_DIR = Path(__file__).parent.parent.parent / "config"


def load_yaml(filepath: Path) -> dict:
    """Load a YAML file and return its contents as a dictionary."""
    with open(filepath, "r", encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def get_google_credentials() -> "Credentials":
    """Get or refresh Google API credentials."""
    if not GOOGLE_API_AVAILABLE:
        return None
    
    creds = None
    token_path = CONFIG_DIR / "token.json"
    credentials_path = CONFIG_DIR / "credentials.json"
    
    if token_path.exists():
        creds = Credentials.from_authorized_user_file(str(token_path), SCOPES)
    
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not credentials_path.exists():
                print(f"Warning: {credentials_path} not found. See GCP_SETUP_GUIDE.md")
                return None
            flow = InstalledAppFlow.from_client_secrets_file(str(credentials_path), SCOPES)
            creds = flow.run_local_server(port=0)
        
        with open(token_path, "w") as token:
            token.write(creds.to_json())
    
    return creds


def get_calendar_events(creds) -> list:
    """Fetch today's calendar events from Google Calendar."""
    if not creds:
        return []
    
    try:
        service = build("calendar", "v3", credentials=creds)
        
        now = datetime.utcnow()
        start_of_day = now.replace(hour=0, minute=0, second=0, microsecond=0)
        end_of_day = start_of_day + timedelta(days=1)
        
        events_result = service.events().list(
            calendarId="primary",
            timeMin=start_of_day.isoformat() + "Z",
            timeMax=end_of_day.isoformat() + "Z",
            maxResults=10,
            singleEvents=True,
            orderBy="startTime",
        ).execute()
        
        events = events_result.get("items", [])
        return [
            {
                "time": e.get("start", {}).get("dateTime", e.get("start", {}).get("date", "")),
                "summary": e.get("summary", "No Title"),
            }
            for e in events
        ]
    except Exception as e:
        print(f"Warning: Could not fetch calendar events: {e}")
        return []


def get_gmail_messages(creds, max_results: int = 10) -> list:
    """Fetch recent unread emails from Gmail."""
    if not creds:
        return []
    
    try:
        service = build("gmail", "v1", credentials=creds)
        
        results = service.users().messages().list(
            userId="me",
            q="is:unread",
            maxResults=max_results,
        ).execute()
        
        messages = results.get("messages", [])
        email_list = []
        
        for msg in messages[:5]:  # Limit to 5 for briefing
            msg_data = service.users().messages().get(
                userId="me",
                id=msg["id"],
                format="metadata",
                metadataHeaders=["From", "Subject"],
            ).execute()
            
            headers = {h["name"]: h["value"] for h in msg_data.get("payload", {}).get("headers", [])}
            email_list.append({
                "from": headers.get("From", "Unknown"),
                "subject": headers.get("Subject", "No Subject"),
            })
        
        return email_list
    except Exception as e:
        print(f"Warning: Could not fetch emails: {e}")
        return []


def triage_email(email: dict, memory_path: Path) -> str:
    """Apply triage rules to categorize email priority."""
    subject = email.get("subject", "").lower()
    sender = email.get("from", "").lower()
    
    # Q1: Cash Cow (client, invoice, payment)
    if any(kw in subject for kw in ["invoice", "payment", "contract"]):
        return "Q1"
    if any(kw in sender for kw in ["client", "customer"]):
        return "Q1"
    
    # Q2: Core Venture (partnership, strategy)
    if any(kw in subject for kw in ["partnership", "strategy", "opportunity"]):
        return "Q2"
    
    # Q3: Survival (urgent, action required)
    if any(kw in subject for kw in ["urgent", "action required", "deadline"]):
        return "Q3"
    
    # Q4: Growth (newsletter, digest)
    return "Q4"


def send_email_notification(briefing_content: str, recipient_email: str, creds) -> bool:
    """Send the briefing via Gmail API (email to self)."""
    if not creds:
        return False
    
    try:
        service = build("gmail", "v1", credentials=creds)
        
        message = MIMEText(briefing_content)
        message["to"] = recipient_email
        message["from"] = recipient_email
        message["subject"] = f"[SecondMe] Daily Briefing - {datetime.now().strftime('%Y-%m-%d')}"
        
        import base64
        raw = base64.urlsafe_b64encode(message.as_bytes()).decode()
        
        service.users().messages().send(
            userId="me",
            body={"raw": raw},
        ).execute()
        
        return True
    except Exception as e:
        print(f"Warning: Could not send email: {e}")
        return False


def generate_briefing(memory_path: Path, creds) -> str:
    """Generate the daily briefing content."""
    today = datetime.now().strftime("%Y-%m-%d")
    
    # Load L4 Core Layer
    l4_path = memory_path / "Memory" / "L4_核心层.yaml"
    l4_data = load_yaml(l4_path) if l4_path.exists() else {}
    core_values = l4_data.get("storage", {}).get("core_values", [])
    
    # Load L1 Context Layer
    l1_path = memory_path / "Memory" / "L1_情境层.yaml"
    l1_data = load_yaml(l1_path) if l1_path.exists() else {}
    todo_list = l1_data.get("storage", {}).get("todo_list", [])
    project_status = l1_data.get("storage", {}).get("current_project_status", {})
    
    # Fetch calendar events
    calendar_events = get_calendar_events(creds)
    
    # Fetch and triage emails
    emails = get_gmail_messages(creds)
    triaged_emails = {
        "Q1": [],
        "Q2": [],
        "Q3": [],
        "Q4": [],
    }
    for email in emails:
        quadrant = triage_email(email, memory_path)
        triaged_emails[quadrant].append(email)
    
    # Build briefing
    briefing_lines = [
        f"# Daily Briefing for {today}",
        "",
        "## Today's Core Values Reminder",
        "",
    ]
    
    for value in core_values[:3]:
        briefing_lines.append(f"- {value}")
    
    # Calendar section
    briefing_lines.extend([
        "",
        "## Today's Calendar",
        "",
    ])
    
    if calendar_events:
        for event in calendar_events:
            time_str = event.get("time", "")
            if "T" in time_str:
                time_str = time_str.split("T")[1][:5]
            briefing_lines.append(f"- **{time_str}**: {event.get('summary', 'No Title')}")
    else:
        briefing_lines.append("- No calendar events today (or API not connected).")
    
    # Priorities section
    briefing_lines.extend([
        "",
        "## Top Priorities (from L1 Todo List)",
        "",
    ])
    
    p0_tasks = [t for t in todo_list if t.get("priority") in ["P0", "high"]]
    for task in p0_tasks[:3]:
        briefing_lines.append(f"- [ ] {task.get('item', 'Unknown task')}")
    
    if not p0_tasks:
        briefing_lines.append("- No P0 tasks. Consider reviewing your Sovereignty Slot.")
    
    # Email triage section
    briefing_lines.extend([
        "",
        "## Email Triage",
        "",
    ])
    
    if any(triaged_emails.values()):
        for quadrant, quad_emails in triaged_emails.items():
            if quad_emails:
                briefing_lines.append(f"### {quadrant}")
                for email in quad_emails:
                    briefing_lines.append(f"- **{email.get('from', 'Unknown')}**: {email.get('subject', 'No Subject')}")
    else:
        briefing_lines.append("- No new emails (or API not connected).")
    
    # Projects section
    briefing_lines.extend([
        "",
        "## Active Projects",
        "",
    ])
    
    for project_name, project_info in project_status.items():
        status = project_info.get("status", "Unknown")
        briefing_lines.append(f"- **{project_name}**: {status}")
    
    briefing_lines.extend([
        "",
        "---",
        "",
        "*Generated by SecondMe Personal Assistant Agent.*",
    ])
    
    return "\n".join(briefing_lines)


def main():
    parser = argparse.ArgumentParser(description="Generate a daily briefing for SecondMe.")
    parser.add_argument(
        "--memory-path",
        type=Path,
        required=True,
        help="Path to the SecondMe 记忆系统 directory.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=None,
        help="Output path for the briefing file. Defaults to 对话记录/YYYY-MM-DD_daily_briefing.md.",
    )
    parser.add_argument(
        "--send-email",
        type=str,
        default=None,
        help="Email address to send the briefing to (uses Gmail API).",
    )
    args = parser.parse_args()
    
    memory_path = args.memory_path.resolve()
    
    if not memory_path.exists():
        print(f"Error: Memory path does not exist: {memory_path}")
        exit(1)
    
    # Get Google credentials
    creds = get_google_credentials()
    if not creds:
        print("Warning: Google API not configured. Running in offline mode.")
    
    briefing_content = generate_briefing(memory_path, creds)
    
    # Determine output path
    if args.output:
        output_path = args.output.resolve()
    else:
        today = datetime.now().strftime("%Y-%m-%d")
        output_path = memory_path / "对话记录" / f"{today}_daily_briefing.md"
    
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(briefing_content)
    
    print(f"Briefing generated: {output_path}")
    
    # Send email if requested
    if args.send_email and creds:
        if send_email_notification(briefing_content, args.send_email, creds):
            print(f"Briefing sent to: {args.send_email}")
        else:
            print("Warning: Failed to send email notification.")


if __name__ == "__main__":
    main()
