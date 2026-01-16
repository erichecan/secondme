---
name: project-manager-agent
description: Task tracking and project coordination agent that prioritizes work using the 4-Quadrant framework and L4 core values. This skill should be used when the user needs help managing tasks, prioritizing work, or coordinating across projects. The agent can also request time blocking from the personal-assistant-agent.
license: MIT
---

# Project Manager Agent

This skill enables intelligent task management by integrating with the SecondMe memory system.

## Core Capabilities

1.  **Task Prioritization**: Score and rank tasks using 4-Quadrant and ROI frameworks.
2.  **Project Status Tracking**: Monitor and update L1 project statuses.
3.  **Cross-Agent Coordination**: Request calendar blocks from Personal Assistant Agent.

## How to Use

### Task Prioritization

To prioritize pending tasks, execute the following steps:

1.  Load tasks from `记忆系统/Memory/L1_情境层.yaml -> todo_list`.
2.  Load decision frameworks from `记忆系统/Memory/L3_认知层.yaml`.
3.  For each task, calculate a priority score:
    ```
    Score = Quadrant_Weight * Urgency_Factor * Goal_Alignment
    ```
    - **Quadrant_Weight**: Q1=4, Q2=3, Q3=2, Q4=1
    - **Urgency_Factor**: Due today=2, This week=1.5, Later=1
    - **Goal_Alignment**: 1-3 based on relevance to L4 core values
4.  Sort tasks by score (descending).
5.  Output a prioritized task list.

### Project Status Update

When updating project status:

1.  Review `current_project_status` in L1.
2.  Check for completed milestones or blockers.
3.  Update status field (e.g., "Planning" -> "In Progress" -> "Blocked" -> "Done").
4.  If blocked, create a new P0 task to resolve the blocker.

### Cross-Agent Coordination

To coordinate with other agents:

*   **Block time for P0 task**: Call `personal-assistant-agent` to add a calendar block during Sovereignty Slot.
*   **Request knowledge**: Call `knowledge-manager-agent` if a task requires unfamiliar domain knowledge.

## Decision Framework Reference

| Priority | Quadrant | Description |
|---|---|---|
| P0 | Q2 | Sovereignty Slot tasks. Core Venture. |
| P1 | Q1 | Cash Cow. Revenue-critical. |
| P2 | Q3 | Survival. Urgent but not strategic. |
| P3 | Q4 | Growth. Batch for later. |

## Bundled Resources

### Scripts

*   `scripts/task_prioritizer.py`: Python script to calculate and output prioritized task list.
