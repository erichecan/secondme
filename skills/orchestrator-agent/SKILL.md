---
name: orchestrator-agent
description: Central coordinator that schedules and invokes specialized agents based on time, events, and context. This skill should be used as the main entry point for the SecondMe proactive system. It runs on a schedule and decides which agents to invoke (personal-assistant, knowledge-manager, project-manager).
license: MIT
---

# Orchestrator Agent

This skill serves as the **central coordinator** for the SecondMe Digital Twin system.

## Core Responsibilities

1.  **Morning Trigger (7:00 AM)**: Invoke `personal-assistant-agent` for daily briefing.
2.  **Periodic Check**: Invoke `knowledge-manager-agent` for gap detection.
3.  **Event-Driven**: Invoke `project-manager-agent` when context changes.

## How to Use

### Automated Execution

The orchestrator is designed to run automatically via macOS launchd.

**Setup**:
```bash
# Copy the plist to LaunchAgents
cp /Users/eric/Desktop/secondme/skills/orchestrator-agent/com.secondme.orchestrator.plist ~/Library/LaunchAgents/

# Load the agent
launchctl load ~/Library/LaunchAgents/com.secondme.orchestrator.plist

# Check status
launchctl list | grep secondme
```

**Unload** (to stop automation):
```bash
launchctl unload ~/Library/LaunchAgents/com.secondme.orchestrator.plist
```

### Manual Execution

Run the orchestrator manually:
```bash
python3 /Users/eric/Desktop/secondme/skills/orchestrator-agent/scripts/orchestrator.py
```

## Decision Logic

The orchestrator uses the following logic:

```
IF current_hour == 7:
    RUN personal-assistant-agent (daily briefing)
    SEND email notification

IF day_of_week == Sunday:
    RUN knowledge-manager-agent (weekly gap check)

IF new_high_priority_task_detected:
    RUN project-manager-agent (reprioritize)
```

## Configuration

Edit `config/orchestrator_config.yaml` to customize:
- Briefing time (default: 7:00 AM)
- Email recipient
- Knowledge gap check frequency

## Bundled Resources

### Scripts

*   `scripts/orchestrator.py`: Main orchestrator loop.

### Config

*   `com.secondme.orchestrator.plist`: macOS launchd configuration.
