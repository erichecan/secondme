#!/usr/bin/env python3
"""
Knowledge Gap Detector for SecondMe Digital Twin.

This script scans L1 episodic logs and compares against L3 knowledge_structure
to identify topics that are mentioned but not yet documented.

Usage:
    python gap_detector.py --memory-path /path/to/secondme/记忆系统

Requirements:
    - pyyaml
"""

import argparse
import re
from pathlib import Path

try:
    import yaml
except ImportError:
    print("Error: pyyaml is required. Install with: pip install pyyaml")
    exit(1)


def load_yaml(filepath: Path) -> dict:
    """Load a YAML file and return its contents as a dictionary."""
    with open(filepath, "r", encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def extract_topics_from_l1(l1_data: dict) -> set:
    """Extract significant topics mentioned in L1 episodic summaries."""
    topics = set()
    
    episodic_summaries = l1_data.get("storage", {}).get("episodic_summaries", [])
    
    for episode in episodic_summaries:
        # Extract from topic field
        topic_field = episode.get("topic", "")
        if topic_field:
            topics.add(topic_field.strip())
        
        # Extract key points
        key_points = episode.get("key_points", [])
        for point in key_points:
            # Simple extraction: look for capitalized multi-word terms or quoted terms
            quoted_terms = re.findall(r"'([^']+)'", str(point))
            topics.update(quoted_terms)
    
    # Extract from project status
    project_status = l1_data.get("storage", {}).get("current_project_status", {})
    for project_name in project_status.keys():
        topics.add(project_name.replace("_", " "))
    
    return topics


def extract_known_topics_from_l3(l3_data: dict) -> set:
    """Extract all documented topics from L3 knowledge_structure."""
    known_topics = set()
    
    knowledge_structure = l3_data.get("storage", {}).get("knowledge_structure", {})
    
    def extract_from_dict(d, prefix=""):
        for key, value in d.items():
            known_topics.add(key.replace("_", " "))
            if isinstance(value, dict):
                extract_from_dict(value, prefix=key)
            elif isinstance(value, list):
                for item in value:
                    if isinstance(item, dict):
                        for k in item.keys():
                            known_topics.add(k.replace("_", " "))
    
    extract_from_dict(knowledge_structure)
    
    # Also extract from mental_models and decision_frameworks
    for model in l3_data.get("storage", {}).get("mental_models", []):
        known_topics.add(model.get("name", ""))
    for framework in l3_data.get("storage", {}).get("decision_frameworks", []):
        known_topics.add(framework.get("name", ""))
    for thought in l3_data.get("storage", {}).get("thought_models", []):
        known_topics.add(thought.get("name", ""))
    
    return known_topics


def detect_gaps(memory_path: Path) -> list:
    """Detect knowledge gaps by comparing L1 topics against L3 knowledge."""
    l1_path = memory_path / "Memory" / "L1_情境层.yaml"
    l3_path = memory_path / "Memory" / "L3_认知层.yaml"
    
    l1_data = load_yaml(l1_path) if l1_path.exists() else {}
    l3_data = load_yaml(l3_path) if l3_path.exists() else {}
    
    l1_topics = extract_topics_from_l1(l1_data)
    l3_topics = extract_known_topics_from_l3(l3_data)
    
    # Find gaps: topics in L1 but not in L3
    # Normalize for comparison
    l1_normalized = {t.lower().strip() for t in l1_topics if t}
    l3_normalized = {t.lower().strip() for t in l3_topics if t}
    
    gaps = l1_normalized - l3_normalized
    
    # Filter out very short or generic terms
    gaps = {g for g in gaps if len(g) > 3}
    
    return list(gaps)


def main():
    parser = argparse.ArgumentParser(description="Detect knowledge gaps in SecondMe.")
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
    
    gaps = detect_gaps(memory_path)
    
    if gaps:
        print("Knowledge Gaps Detected:")
        for gap in sorted(gaps):
            print(f"  - {gap}")
    else:
        print("No knowledge gaps detected. L3 is aligned with L1.")


if __name__ == "__main__":
    main()
