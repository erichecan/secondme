#!/usr/bin/env python3
"""
Task Prioritizer for SecondMe Digital Twin.

This script loads tasks from L1 and prioritizes them using the 4-Quadrant
framework and L4 core values.

Usage:
    python task_prioritizer.py --memory-path /path/to/secondme/记忆系统

Requirements:
    - pyyaml
"""

import argparse
from pathlib import Path

try:
    import yaml
except ImportError:
    print("Error: pyyaml is required. Install with: pip install pyyaml")
    exit(1)


# Quadrant weights
QUADRANT_WEIGHTS = {
    "P0": 4,  # Q2 - Core Venture
    "P1": 3,  # Q1 - Cash Cow
    "P2": 2,  # Q3 - Survival
    "P3": 1,  # Q4 - Growth
    "high": 3,
    "medium": 2,
    "low": 1,
}


def load_yaml(filepath: Path) -> dict:
    """Load a YAML file and return its contents as a dictionary."""
    with open(filepath, "r", encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def prioritize_tasks(memory_path: Path) -> list:
    """Load and prioritize tasks from L1."""
    l1_path = memory_path / "Memory" / "L1_情境层.yaml"
    l1_data = load_yaml(l1_path) if l1_path.exists() else {}
    
    todo_list = l1_data.get("storage", {}).get("todo_list", [])
    
    prioritized = []
    for task in todo_list:
        item = task.get("item", "Unknown task")
        priority = task.get("priority", "medium")
        weight = QUADRANT_WEIGHTS.get(priority, 1)
        
        prioritized.append({
            "item": item,
            "priority": priority,
            "score": weight,
        })
    
    # Sort by score descending
    prioritized.sort(key=lambda x: x["score"], reverse=True)
    
    return prioritized


def main():
    parser = argparse.ArgumentParser(description="Prioritize tasks in SecondMe.")
    parser.add_argument(
        "--memory-path",
        type=Path,
        required=True,
        help="Path to the SecondMe 记忆系统 directory.",
    )
    args = parser.parse_args()
    
    memory_path = args.memory_path.resolve()
    
    if not memory_path.exists():
        print(f"Error: Memory path does not exist: {memory_path}")
        exit(1)
    
    tasks = prioritize_tasks(memory_path)
    
    if tasks:
        print("Prioritized Task List:")
        print("-" * 40)
        for i, task in enumerate(tasks, 1):
            print(f"{i}. [{task['priority']}] {task['item']}")
    else:
        print("No tasks found in L1 todo_list.")


if __name__ == "__main__":
    main()
