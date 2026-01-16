---
name: knowledge-manager-agent
description: Autonomous knowledge management agent that detects gaps in the user's knowledge base, researches topics, and proposes updates to the L3 Cognitive Layer. This skill should be used when the user wants to systematically learn new topics, organize their knowledge, or when the system detects knowledge gaps during daily operations.
license: MIT
---

# Knowledge Manager Agent

This skill enables autonomous knowledge management by integrating with the SecondMe memory system.

## Core Capabilities

1.  **Knowledge Gap Detection**: Scan L1 episodic logs for topics not yet in L3 knowledge_structure.
2.  **Auto-Learning**: Research detected gaps via web search and propose L3 entries.
3.  **Knowledge Organization**: Maintain the structure and consistency of L3.

## How to Use

### Knowledge Gap Detection

To detect knowledge gaps, execute the following steps:

1.  Load recent entries from `记忆系统/Memory/L1_情境层.yaml -> episodic_summaries`.
2.  Extract all significant nouns/topics mentioned in summaries and key_points.
3.  Compare against existing entries in `记忆系统/Memory/L3_认知层.yaml -> knowledge_structure`.
4.  Identify topics mentioned in L1 but NOT present in L3.
5.  Output a list of "Knowledge Gaps" for review.

### Auto-Learning Workflow

When a knowledge gap is detected:

1.  Prioritize gaps based on alignment with L4 core values (Wealth, Family, Education).
2.  For each prioritized gap, perform a web search.
3.  Synthesize findings into a proposed L3 entry format:
    ```yaml
    - topic: "Topic Name"
      summary: "Brief summary of the topic."
      relevance_to_goals: "How this relates to core values."
      source: "URL or reference."
    ```
4.  Save proposed entries to a staging file: `记忆系统/对话记录/YYYY-MM-DD_knowledge_proposals.yaml`.
5.  Notify user for approval before committing to L3.

### Learning Priorities

When deciding which gaps to fill first, consult `references/learning_priorities.md`.

## Bundled Resources

### References

*   `references/learning_priorities.md`: Strategic learning priorities aligned with L4 core values.

### Scripts

*   `scripts/gap_detector.py`: Python script to scan L1 for knowledge gaps.
*   `scripts/auto_learner.py`: Python script to research a topic and generate a proposed L3 entry.
