import argparse
import os
import sys
from datetime import datetime
from pathlib import Path

# Ensure Jinja2 is installed (or handle lack of it, but environment likely has it or we can stick to simple replace if needed. 
# For robustness in agent env, let's use simple string replacement if jinja2 isn't guaranteed, but the plan said Jinja2. 
# actually let's assume standard python libs for safety if we can, or just try import.)
try:
    from jinja2 import Template
except ImportError:
    print("Error: jinja2 is not installed. Please install it with 'pip install jinja2'")
    sys.exit(1)

def generate_repo(name, topics_str, role):
    # Setup paths
    base_path = Path("/Users/eric/Desktop/secondme/references") / name
    skills_path = Path("/Users/eric/Desktop/secondme/skills/study-repo-generator")
    
    if base_path.exists():
        print(f"Error: Directory {base_path} already exists.")
        sys.exit(1)
        
    # Parse topics
    topics = [t.strip() for t in topics_str.split(",") if t.strip()]
    
    # Create directories
    (base_path / "sessions").mkdir(parents=True)
    (base_path / "tracker").mkdir(parents=True)
    
    print(f"Created directories at {base_path}")
    
    # Context for templates
    context = {
        "project_name": name,
        "role": role,
        "topics": topics
    }
    
    # 1. Generate CLAUDE.md
    with open(skills_path / "templates/CLAUDE.md.j2", "r") as f:
        claude_template = Template(f.read())
        
    with open(base_path / "CLAUDE.md", "w") as f:
        f.write(claude_template.render(context))
        print("Generated CLAUDE.md")
        
    # 2. Generate Tracker
    with open(skills_path / "templates/tracker.md.j2", "r") as f:
        tracker_template = Template(f.read())
        
    with open(base_path / "tracker/study-tracker.md", "w") as f:
        f.write(tracker_template.render(context))
        print("Generated tracker/study-tracker.md")
        
    # 3. Generate Session Template (basic string write)
    session_template_content = """# Session Notes - [DATE]

## 📅 Session Overview
- **Date**: [YYYY-MM-DD]
- **Focus Topic**: [Topic]

---

## 📝 Learning Log

### Concept: [Name]
**Starting Point**:
*   [What did you know before?]

**Explanation Summary**:
*   [Key points covered]

**Check for Understanding**:
*   **Question**: [Verification question]
*   **Result**: [Understanding level]

---

## 🚩 Progress Updates

### New Mastery (Add to Tracker)
*   [ ] [Topic Name] - **Confidence**: [Low/Med/High]

### Knowledge Gaps
*   [ ] [Topic Name] - [Specific struggle]
"""
    with open(base_path / "sessions/SESSION-TEMPLATE.md", "w") as f:
        f.write(session_template_content)
        print("Generated sessions/SESSION-TEMPLATE.md")
        
    # 4. Generate README
    readme_content = f"""# {name} Study Repo 🎓

A personalized AI-powered study system for **{name}**.

## Topics
{chr(10).join([f'*   {t}' for t in topics])}

## How to Use
1.  **Start**: Open this folder and run your AI assistant.
2.  **Learn**: Ask "I want to study {topics[0] if topics else 'this'} today."
3.  **Track**: AI will log sessions in `sessions/` and update `tracker/study-tracker.md`.
"""
    with open(base_path / "README.md", "w") as f:
        f.write(readme_content)
        print("Generated README.md")
        
    print(f"\n✅ SUCCESS: Study repository created at {base_path}")
    print("You can now open that folder and start studying!")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate a study repository")
    parser.add_argument("--name", required=True, help="Name of the project/skill")
    parser.add_argument("--topics", required=True, help="Comma-separated list of topics")
    parser.add_argument("--role", default="Expert Tutor", help="Role of the AI")
    
    args = parser.parse_args()
    
    generate_repo(args.name, args.topics, args.role)
