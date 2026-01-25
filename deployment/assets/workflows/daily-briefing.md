---
description: How to generate and receive a daily morning briefing from the Personal Assistant Agent. Run this workflow each morning to get a summary of priorities, calendar, and emails.
---

# Daily Briefing Workflow

This workflow generates a personalized morning briefing using the SecondMe memory system.

## Prerequisites

*   Python 3.8+ installed.
*   `pyyaml` library installed (`pip install pyyaml`).
*   SecondMe memory system populated (L1, L4 at minimum).

## Steps

### 1. Navigate to the skills directory

```bash
cd /Users/eric/Desktop/secondme/skills/personal-assistant-agent/scripts
```

### 2. Run the daily briefing script
// turbo

```bash
python daily_briefing.py --memory-path /Users/eric/Desktop/secondme/记忆系统
```

### 3. Review the generated briefing

The briefing is saved to:
```
/Users/eric/Desktop/secondme/记忆系统/对话记录/YYYY-MM-DD_daily_briefing.md
```

Open this file to review your priorities for the day.

## Automation (Optional)

To run this automatically every morning, create a macOS launchd plist or cron job:

```bash
# Example cron entry (runs at 7:00 AM daily)
0 7 * * * /usr/bin/python3 /Users/eric/Desktop/secondme/skills/personal-assistant-agent/scripts/daily_briefing.py --memory-path /Users/eric/Desktop/secondme/记忆系统
```
