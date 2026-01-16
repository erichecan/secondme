---
name: study-repo-generator
description: Generates a dedicated study repository for mastering a specific skill or subject using AI-guided Socratic tutoring.
---

# Study Repo Generator Skill

This skill allows you to instantly create a new "Study Repository" for any topic (e.g., "Python Programming", "Grade 10 History", "Piano Theory").
It creates a folder with a custom `CLAUDE.md` (System Prompt) and a Progress Tracker, effectively acting as a dedicated AI Tutor for that subject.

## Usage

Run the generator script with the topic name and a list of sub-topics/curriculum.

```bash
python3 skills/study-repo-generator/generate_repo.py --name "Project Name" --topics "Topic 1, Topic 2, Topic 3"
```

## Arguments

*   `--name`: The name of the study project (e.g., "Learn-Python"). The repo will be created in `references/{name}`.
*   `--topics`: A comma-separated list of major topics to track (e.g., "Variables, Loops, Functions, Classes").
*   `--role`: (Optional) The specific role/persona for the AI (e.g., "Senior Python Dev", "History Professor"). Defaults to "Expert Tutor".

## Example

```bash
python3 skills/study-repo-generator/generate_repo.py --name "Learn-Guitar" --topics "Chords, Scales, Strumming Patterns, Songs" --role "Professional Guitar Instructor"
```
