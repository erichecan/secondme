---
name: trend-hunter
description: Finds trending home office keywords and generates content briefs for NOOK.
---

# TrendHunter Skill

This skill automates the "Research" phase of the Content Engine.
It uses Google Trends (via Serper/Browser) and Reddit to find what people are buying.

## Capabilities

1.  **Analyze Trends**: Checks keyword volume for specified niches (e.g., "standing desk", "ergonomic chair").
2.  **Scrape Sentiment**: Reads Reddit threads to find user complaints (e.g., "wobble", "assembly").
3.  **Generate Brief**: Outputs a JSON brief for the `EditorialWriter`.

## Usage

```bash
python scripts/hunt_trends.py --topic "standing desk"
```

## Structure
- `scripts/hunt_trends.py`: Main logic.
- `data/keywords.json`: Seed keywords.
