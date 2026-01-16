---
name: todo-manager-agent
description: AI-powered task evaluation and prioritization agent. This skill should be used when the user dumps a new task, wants to evaluate/prioritize tasks, or needs help deciding what to work on next. The agent uses the 4-Quadrant framework and 5-D evaluation model to classify and prioritize tasks.
license: MIT
---

# Todo Manager Agent

This skill provides intelligent task management using the SecondMe memory system.

## Core Capabilities

1.  **Task Intake (Dump)**: Accept raw task descriptions and evaluate them.
2.  **4-Quadrant Classification**: Assign tasks to Q1-Q4 based on strategic alignment.
3.  **5-D Evaluation**: Analyze Impact, Urgency, Time, Energy, Dependencies.
4.  **Priority Assignment**: Assign P0-P3 priority based on evaluation.
5.  **Review & Retrospective**: Track actual time and learnings.

## How to Use

### Dump a New Task

When user says something like "我需要做 XXX" or "帮我加个任务":

1.  Load frameworks from `记忆系统/Knowledge/frameworks/`.
2.  Load core goals from `记忆系统/Memory/L4_核心层.yaml`.
3.  Ask clarifying questions using 5-D model.
4.  Assign quadrant and priority.
5.  Save to `记忆系统/Todo/active.yaml`.

### Evaluate Inbox

To process tasks in inbox:

1.  Read `记忆系统/Todo/active.yaml` → `inbox` section.
2.  For each task, apply 4-Quadrant and 5-D evaluation.
3.  Assign priority and move to appropriate P0-P3 list.

### Daily Priority Check

When user asks "今天做什么?" or during daily briefing:

1.  Load `active.yaml`.
2.  List P0 tasks first (must do today).
3.  Recommend which P1 tasks for Sovereignty Slot.
4.  Suggest time allocation based on energy patterns from L2.

## Evaluation Logic

### Quadrant Assignment

```python
def assign_quadrant(task):
    if task involves "client" or "revenue" and task is "short_term":
        return "Q1"  # Cash Cow
    if task involves "startup" or "IP" or "long_term_asset":
        return "Q2"  # Core Venture
    if task is "urgent" and "defensive":
        return "Q3"  # Survival
    if task involves "learning" or "health" or "tools":
        return "Q4"  # Growth
```

### Priority Calculation

```python
def calculate_priority(impact, urgency):
    impact_score = {"高": 3, "中": 2, "低": 1}[impact]
    urgency_score = {"极高": 4, "高": 3, "中": 2, "低": 1}[urgency]
    
    combined = impact_score * urgency_score
    
    if combined >= 9:
        return "P0"
    elif impact_score >= 2 and combined >= 4:
        return "P1"
    elif urgency_score >= 2:
        return "P2"
    else:
        return "P3"
```

## Bundled Resources

### References

*   `记忆系统/Knowledge/frameworks/4-quadrant.md`: Four-quadrant framework.
*   `记忆系统/Knowledge/frameworks/5d-evaluation.md`: Five-dimension evaluation model.

### Scripts

*   `scripts/evaluate_task.py`: Evaluate and prioritize a single task.
*   `scripts/daily_priorities.py`: Generate daily priority report.
