#!/usr/bin/env python3
"""
Orchestrator Agent for SecondMe Digital Twin.

This script serves as the central coordinator that decides which
specialized agents to invoke based on time, events, and context.

Usage:
    python orchestrator.py [--force-briefing] [--force-gap-check]

Environment:
    SECONDME_MEMORY_PATH: Path to 记忆系统 directory
    SECONDME_EMAIL: Email address for notifications
"""

import argparse
import subprocess
import sys
from datetime import datetime
from pathlib import Path

# Configuration
MEMORY_PATH = Path("/Users/eric/Desktop/secondme/记忆系统")
SKILLS_PATH = Path("/Users/eric/Desktop/secondme/skills")
LOG_PATH = Path("/Users/eric/Desktop/secondme/logs")

# Agent paths
DAILY_BRIEFING_SCRIPT = SKILLS_PATH / "personal-assistant-agent" / "scripts" / "daily_briefing.py"
GAP_DETECTOR_SCRIPT = SKILLS_PATH / "knowledge-manager-agent" / "scripts" / "gap_detector.py"
TASK_PRIORITIZER_SCRIPT = SKILLS_PATH / "project-manager-agent" / "scripts" / "task_prioritizer.py"


def log(message: str):
    """Log a message with timestamp."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_line = f"[{timestamp}] {message}"
    print(log_line)
    
    # Also write to log file
    log_file = LOG_PATH / "orchestrator.log"
    log_file.parent.mkdir(parents=True, exist_ok=True)
    with open(log_file, "a", encoding="utf-8") as f:
        f.write(log_line + "\n")


def run_agent(script_path: Path, args: list = None) -> bool:
    """Run an agent script and return success status."""
    if not script_path.exists():
        log(f"ERROR: Script not found: {script_path}")
        return False
    
    cmd = [sys.executable, str(script_path)]
    if args:
        cmd.extend(args)
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        if result.returncode == 0:
            log(f"SUCCESS: {script_path.name}")
            if result.stdout:
                log(f"  Output: {result.stdout.strip()}")
            return True
        else:
            log(f"FAILED: {script_path.name}")
            if result.stderr:
                log(f"  Error: {result.stderr.strip()}")
            return False
    except subprocess.TimeoutExpired:
        log(f"TIMEOUT: {script_path.name}")
        return False
    except Exception as e:
        log(f"ERROR: {script_path.name} - {e}")
        return False


def should_run_daily_briefing() -> bool:
    """Check if it's time for daily briefing (7:00 AM)."""
    current_hour = datetime.now().hour
    return current_hour == 7


def should_run_gap_check() -> bool:
    """Check if it's time for knowledge gap check (Sunday)."""
    return datetime.now().weekday() == 6  # Sunday


def run_daily_briefing(send_email: str = None):
    """Run the daily briefing agent."""
    log("Running Daily Briefing Agent...")
    
    args = ["--memory-path", str(MEMORY_PATH)]
    if send_email:
        args.extend(["--send-email", send_email])
    
    return run_agent(DAILY_BRIEFING_SCRIPT, args)


def run_knowledge_gap_check():
    """Run the knowledge gap detector agent."""
    log("Running Knowledge Gap Detector...")
    
    args = ["--memory-path", str(MEMORY_PATH)]
    return run_agent(GAP_DETECTOR_SCRIPT, args)


def run_task_prioritizer():
    """Run the task prioritizer agent."""
    log("Running Task Prioritizer...")
    
    args = ["--memory-path", str(MEMORY_PATH)]
    return run_agent(TASK_PRIORITIZER_SCRIPT, args)


def main():
    parser = argparse.ArgumentParser(description="SecondMe Orchestrator Agent")
    parser.add_argument(
        "--force-briefing",
        action="store_true",
        help="Force run daily briefing regardless of time.",
    )
    parser.add_argument(
        "--force-gap-check",
        action="store_true",
        help="Force run knowledge gap check regardless of day.",
    )
    parser.add_argument(
        "--email",
        type=str,
        default=None,
        help="Email address to send briefing to.",
    )
    args = parser.parse_args()
    
    log("=" * 50)
    log("SecondMe Orchestrator Started")
    log("=" * 50)
    
    # Daily briefing
    if args.force_briefing or should_run_daily_briefing():
        run_daily_briefing(send_email=args.email)
    else:
        log(f"Skipping daily briefing (current hour: {datetime.now().hour}, trigger hour: 7)")
    
    # Knowledge gap check
    if args.force_gap_check or should_run_gap_check():
        run_knowledge_gap_check()
    else:
        log(f"Skipping gap check (today: {datetime.now().strftime('%A')}, trigger day: Sunday)")
    
    # Always run task prioritizer to keep priorities fresh
    run_task_prioritizer()
    
    log("Orchestrator completed.")
    log("=" * 50)


if __name__ == "__main__":
    main()
