import os
import yaml

SKILLS_DIR = os.path.expanduser("~/.agent/skills")
WORKFLOWS_DIR = "/Users/eric/Desktop/secondme/.agent/workflows"

# Custom mappings for shorter aliases
ALIASES = {
    "ui-ux-pro-max-skill": "uiux",
    "baoyu-comic": "comic",
    "baoyu-xhs-images": "xhs",
    "baoyu-image-gen": "image",
    "baoyu-infographic": "infographic",
    "baoyu-post-to-wechat": "wechat",
    "baoyu-post-to-x": "x",
    "bug-prompt-optimizer": "bug",
    "algorithmic-art": "art",
    "frontend-design": "frontend",
    "marketing-strategy-pmm": "marketing",
    "ceo-advisor": "ceo",
    "canvas-design": "canvas",
    "skill-creator": "newskill",
    "webapp-testing": "test",
    "safe-deployer": "deploy",
    "slack-gif-creator": "gif",
    "doc-coauthoring": "docs",
    "internal-comms": "comms",
    "web-artifacts-builder": "web",
}

def get_skill_description(skill_path):
    readme_path = os.path.join(skill_path, "SKILL.md")
    if os.path.exists(readme_path):
        with open(readme_path, 'r', encoding='utf-8') as f:
            content = f.read()
            if content.startswith('---'):
                try:
                    parts = content.split('---', 2)
                    if len(parts) >= 3:
                        frontmatter = yaml.safe_load(parts[1])
                        return frontmatter.get('description', '')
                except:
                    pass
    return ""

def create_workflow(skill_name, alias, description):
    filename = f"{alias}.md"
    filepath = os.path.join(WORKFLOWS_DIR, filename)
    
    # Don't overwrite existing workflows if they are not seemingly auto-generated/basic
    # For now, we overwrite or create.
    
    if not description:
        description = f"Use the {skill_name} skill."
        
    content = f"""---
description: {description}
---

1. Use the `{skill_name}` skill located at `~/.agent/skills/{skill_name}`.
2. Follow the instructions in the skill's `SKILL.md` to {description.lower().replace(skill_name, 'it')}
"""
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Created /{alias} -> {skill_name}")

def main():
    if not os.path.exists(WORKFLOWS_DIR):
        os.makedirs(WORKFLOWS_DIR)
        
    skills = [d for d in os.listdir(SKILLS_DIR) if os.path.isdir(os.path.join(SKILLS_DIR, d)) and not d.startswith('.')]
    
    for skill_name in skills:
        alias = ALIASES.get(skill_name, skill_name) # Default to folder name if no alias
        
        # Remove "baoyu-" prefix for default fallback if strictly necessary?
        # The user asked for "like a command line... /uiux".
        # If I map "baoyu-article-illustrator" -> "baoyu-article-illustrator", it's long.
        # Let's try to make them smart.
        if skill_name not in ALIASES and skill_name.startswith("baoyu-"):
             alias = skill_name.replace("baoyu-", "")
             
        description = get_skill_description(os.path.join(SKILLS_DIR, skill_name))
        create_workflow(skill_name, alias, description)

if __name__ == "__main__":
    main()
