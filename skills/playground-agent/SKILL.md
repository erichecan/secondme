---
name: playground-agent
description: A learning playground for building automations and skills, similar to setting up workflows in n8n.
license: MIT
---

# Playground Agent

This agent is your sandbox for learning how to build "Skills" in Antigravity. Think of this as your personal n8n server, but instead of dragging nodes, you write simple Python scripts.

## How it works

In n8n, you have a **Workflow** made of **Nodes**.
In Antigravity:
- **Workflow** = A Python script in the `scripts/` folder.
- **Node** = A function or library call inside that script (e.g., `requests.get` is an HTTP Request node).
- **Trigger** = Running the script manually, via a slash command, or scheduling it with cron.

## Available Skills

### 1. Hello World (Quotes Fetcher)
A simple automation that:
1.  Fetches a random quote from an API (HTTP Request Node).
2.  Formats it (Function Item Node).
3.  Saves it to a "Daily Quotes" file (Write Binary File Node).

**Run it:**
```bash
python3 skills/playground-agent/scripts/fetch_quote.py
```
