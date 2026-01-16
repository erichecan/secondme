---
name: editorial-writer
description: Transforms research briefs into high-quality, Vibe-formatted Markdown articles.
---

# EditorialWriter Skill

This skill acts as the "Editor-in-Chief". It takes a raw JSON brief (from TrendHunter) and writes a full article.
Crucially, it knows how to inject the React components we built (`<ComparisonTable />`, `<VibeCard />`).

## Capabilities

1.  **Drafting**: Writes long-form content with strict "NOOK" tone (uncompromising, professional).
2.  **Component Injection**: Automatically inserts Comparison Tables and Product Cards.
3.  **Formatting**: Returns clean MDX compatible with Next.js.

## Usage

```bash
python scripts/write_article.py --brief_path "../trend-hunter/data/brief_standing_desk.json"
```

## Structure
- `scripts/write_article.py`: The writer logic (Template Engine).
- `templates/review_template.md`: The base structure.
