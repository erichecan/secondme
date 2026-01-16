#!/usr/bin/env python3
"""
Task Evaluator for SecondMe Todo System.

This script evaluates a task using the 4-Quadrant and 5-D model,
assigns priority, and saves to active.yaml.

Usage:
    python evaluate_task.py --title "任务标题" --description "详细描述"

Requirements:
    - pyyaml
"""

import argparse
import uuid
from datetime import datetime
from pathlib import Path

try:
    import yaml
except ImportError:
    print("Error: pyyaml is required. Install with: pip install pyyaml")
    exit(1)


MEMORY_PATH = Path("/Users/eric/Desktop/secondme/记忆系统")
TODO_FILE = MEMORY_PATH / "Todo" / "active.yaml"
L4_FILE = MEMORY_PATH / "Memory" / "L4_核心层.yaml"


def load_yaml(filepath: Path) -> dict:
    """Load a YAML file."""
    with open(filepath, "r", encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def save_yaml(filepath: Path, data: dict):
    """Save data to a YAML file."""
    with open(filepath, "w", encoding="utf-8") as f:
        yaml.dump(data, f, allow_unicode=True, default_flow_style=False, sort_keys=False)


def calculate_priority(impact: str, urgency: str) -> str:
    """Calculate priority based on impact and urgency."""
    impact_score = {"高": 3, "中": 2, "低": 1}.get(impact, 1)
    urgency_score = {"极高": 4, "高": 3, "中": 2, "低": 1}.get(urgency, 1)
    
    combined = impact_score * urgency_score
    
    if combined >= 9:
        return "P0"
    elif impact_score >= 2 and combined >= 4:
        return "P1"
    elif urgency_score >= 2:
        return "P2"
    else:
        return "P3"


def determine_quadrant(title: str, description: str) -> str:
    """Heuristically determine quadrant based on keywords."""
    text = (title + " " + description).lower()
    
    # Q1: Cash Cow - client, revenue, project, payment
    if any(kw in text for kw in ["client", "客户", "外包", "收入", "invoice", "项目交付"]):
        return "Q1"
    
    # Q2: Core Venture - startup, product, IP, brand
    if any(kw in text for kw in ["创业", "产品", "ip", "品牌", "ai", "saas", "核心"]):
        return "Q2"
    
    # Q3: Survival - urgent, tax, crisis, debt
    if any(kw in text for kw in ["紧急", "税", "cra", "危机", "债务", "deadline"]):
        return "Q3"
    
    # Q4: Growth - learn, study, tool, health
    if any(kw in text for kw in ["学习", "研究", "工具", "健康", "修行"]):
        return "Q4"
    
    # Default to inbox
    return "unknown"


def add_task_to_inbox(title: str, description: str):
    """Add a new task to the inbox for manual evaluation."""
    todo_data = load_yaml(TODO_FILE)
    
    if "inbox" not in todo_data:
        todo_data["inbox"] = []
    
    task = {
        "id": f"todo_{uuid.uuid4().hex[:8]}",
        "title": title,
        "description": description,
        "created": datetime.now().strftime("%Y-%m-%d"),
        "quadrant": determine_quadrant(title, description),
        "evaluation": {
            "impact": None,
            "urgency": None,
            "time_estimate": None,
            "energy_type": None,
            "dependencies": [],
        },
        "priority": None,
        "status": "pending",
        "linked_knowledge": [],
    }
    
    todo_data["inbox"].append(task)
    todo_data["last_updated"] = datetime.now().strftime("%Y-%m-%d")
    
    save_yaml(TODO_FILE, todo_data)
    
    print(f"Task added to inbox: {task['id']}")
    print(f"  Title: {title}")
    print(f"  Suggested Quadrant: {task['quadrant']}")
    print("\nTo complete evaluation, run the AI assistant to assign Impact, Urgency, etc.")


def main():
    parser = argparse.ArgumentParser(description="Evaluate and add a task to SecondMe Todo.")
    parser.add_argument("--title", "-t", type=str, required=True, help="Task title")
    parser.add_argument("--description", "-d", type=str, default="", help="Task description")
    args = parser.parse_args()
    
    add_task_to_inbox(args.title, args.description)


if __name__ == "__main__":
    main()
