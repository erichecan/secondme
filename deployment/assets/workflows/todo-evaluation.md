---
description: How to dump, evaluate, and prioritize tasks using the AI-powered todo system. Use this workflow when you have a new task or need to decide what to work on.
---

# Todo Evaluation Workflow

This workflow helps you dump, evaluate, and prioritize tasks using the SecondMe todo system.

## Quick Dump (Add a Task)

### Option 1: Command Line
// turbo

```bash
python3 /Users/eric/Desktop/secondme/skills/todo-manager-agent/scripts/evaluate_task.py --title "任务标题" --description "详细描述"
```

### Option 2: Tell the AI

Just say:
- "我需要做 XXX"
- "帮我加个任务: XXX"
- "新任务: XXX"

The AI will:
1. Parse your request
2. Ask clarifying questions (5-D evaluation)
3. Assign quadrant and priority
4. Save to `记忆系统/Todo/active.yaml`

## Full Evaluation Process

When evaluating a task, the AI will ask:

### 1. Impact (影响力)
"完成这件事，能在多大程度上推动你的核心目标（1000w/家庭/教育）？"
- 高: 直接产生收入/解决重大危机
- 中: 为未来铺路
- 低: 锦上添花

### 2. Urgency (紧迫性)
"这件事有deadline吗？现在不做会怎样？"
- 极高: 今天必须做
- 高: 本周内
- 中: 本月内
- 低: 没有deadline

### 3. Time Estimate (预估时间)
"大概需要多长时间？"
- < 1小时 / 1-4小时 / 1天+ / 持续性

### 4. Energy Type (精力消耗)
"做这件事是让你充电还是消耗？"
- 充电型: 做完感觉good
- 消耗型: 做完身心俱疲

### 5. Dependencies (依赖关系)
"做之前需要先完成什么？"

## Daily Priority Review

Ask the AI:
- "今天做什么?"
- "我的优先级是什么?"

The AI will:
1. List all P0 tasks (must do today)
2. Recommend P1 tasks for Sovereignty Slot
3. Suggest time allocation
