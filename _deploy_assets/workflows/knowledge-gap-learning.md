---
description: How the Knowledge Manager Agent detects and fills knowledge gaps. Run this workflow periodically to ensure L3 knowledge stays current with L1 context.
---

# Knowledge Gap Learning Workflow

This workflow detects knowledge gaps by comparing L1 episodic logs against L3 knowledge_structure, then helps you research and fill those gaps.

## Prerequisites

*   Python 3.8+ installed.
*   `pyyaml` library installed (`pip install pyyaml`).
*   SecondMe memory system populated (L1, L3 at minimum).

## Steps

### 1. Navigate to the skills directory

```bash
cd /Users/eric/Desktop/secondme/skills/knowledge-manager-agent/scripts
```

### 2. Run the gap detector script
// turbo

```bash
python gap_detector.py --memory-path /Users/eric/Desktop/secondme/记忆系统
```

### 3. Review detected gaps

The script will output a list of topics mentioned in L1 that are not yet in L3.

Example output:
```
Knowledge Gaps Detected:
  - comfyui
  - golf college recruitment
  - high-ticket consulting
```

### 4. Prioritize and research

For each gap, ask the AI assistant (or use web search) to:
1.  Research the topic.
2.  Draft a proposed entry for L3.

### 5. Update L3 manually

Add approved entries to `记忆系统/Memory/L3_认知层.yaml` under `knowledge_structure`.

## Automation (Future)

A future `auto_learner.py` script can automate the research step by:
1.  Taking a topic as input.
2.  Performing a web search.
3.  Generating a draft L3 entry in YAML format.
