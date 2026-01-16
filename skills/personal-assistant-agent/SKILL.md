---
name: personal-assistant-agent
description: Proactive personal assistant that manages daily schedule, email triage, and morning briefings. This skill should be used when the user needs help with calendar management, email prioritization, or wants to receive a daily summary. The agent loads the user's identity from L4 (Core Values) and context from L1 (Current Projects) to act as a true digital twin.
license: MIT
---

# Personal Assistant Agent

This skill enables proactive personal assistance by integrating with the SecondMe memory system.

## Core Capabilities

1.  **Daily Briefing Generation**: Produce a morning summary of tasks, calendar, and priorities.
2.  **Email Triage**: Categorize incoming emails using the 4-Quadrant framework (Q1-Q4).
3.  **Proactive Reminders**: Alert user to important deadlines and upcoming events.

## How to Use

### Daily Briefing

To generate a daily briefing, execute the following steps:

1.  Load the user's identity from `记忆系统/Memory/L4_核心层.yaml`.
2.  Load current context from `记忆系统/Memory/L1_情境层.yaml`.
3.  Check today's calendar events (if calendar API is connected).
4.  Read recent emails and apply triage rules from `references/email_triage_rules.md`.
5.  Generate a Markdown file summarizing:
    *   Top 3 priorities for today (aligned with L4 core values).
    *   Key calendar events.
    *   Emails requiring immediate attention (P0/P1).
6.  Save the briefing to `记忆系统/对话记录/YYYY-MM-DD_daily_briefing.md`.

### Email Triage

When triaging emails, categorize them using the 4-Quadrant framework:

| Quadrant | Priority | Action |
|---|---|---|
| Q1 (Cash Cow) | P0 | Respond immediately. Client/revenue related. |
| Q2 (Core Venture) | P1 | Schedule time in Sovereignty Slot. Strategic. |
| Q3 (Survival) | P2 | Handle quickly. Taxes, admin, urgent but not strategic. |
| Q4 (Growth) | P3 | Batch for later. Learning, personal, low urgency. |

## Bundled Resources

### References

*   `references/email_triage_rules.md`: Detailed rules for categorizing emails based on sender, subject, and content patterns.

### Scripts

*   `scripts/daily_briefing.py`: Python script to automate briefing generation (requires calendar and email API setup).
