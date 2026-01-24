import os
import glob
import yaml
import re


# Support for Docker environment where paths might differ
if os.getenv("DOCKER_ENV") == "true":
    SKILLS_DIR = "/app/skills"
    WORKFLOWS_DIR = "/app/workflows"
else:
    SKILLS_DIR = os.getenv("SKILLS_DIR", os.path.expanduser("~/.agent/skills"))
    WORKFLOWS_DIR = os.getenv("WORKFLOWS_DIR", os.path.expanduser("~/.agent/workflows"))

# Default mapping for auto-generation (same as script)
DEFAULT_ALIASES = {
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

class SkillsService:
    @staticmethod
    def get_all_skills():
        """
        Scans SKILLS_DIR for SKILL.md files and returns list of skills.
        Also scans WORKFLOWS_DIR to find current aliases.
        """
        skills = []
        aliases_map = SkillsService._get_current_aliases()
        
        # Ensure directories exist
        if not os.path.exists(SKILLS_DIR):
            return []
            
        skill_files = glob.glob(os.path.join(SKILLS_DIR, "*/SKILL.md"))
        
        for skill_file in skill_files:
            skill_data = SkillsService._parse_skill_md(skill_file)
            skill_id = os.path.basename(os.path.dirname(skill_file))
            
            skill_data['id'] = skill_id
            if 'name' not in skill_data:
                skill_data['name'] = skill_id
                
            # Attach alias if found
            skill_data['alias'] = aliases_map.get(skill_id)
            
            skills.append(skill_data)
            
        skills.sort(key=lambda x: x.get('name', '').lower())
        return skills

    @staticmethod
    def update_alias(skill_id, new_alias):
        """
        Updates alias for a skill.
        1. Removes old workflow file if it exists for this skill.
        2. Creates new workflow file with new alias.
        """
        if not os.path.exists(WORKFLOWS_DIR):
            os.makedirs(WORKFLOWS_DIR)
            
        # 1. Find and remove old alias(es) pointing to this skill
        current_aliases = SkillsService._get_current_aliases()
        old_alias = current_aliases.get(skill_id)
        
        # If the alias definition file exists, delete it
        # Note: This is tricky if multiple aliases point to same skill, 
        # but our map is 1:1 for simplicity in this logic (last one wins in _get_current_aliases logic if reversed, but here we scan files).
        
        # Instead of relying on map, let's scan all files to find ones that point to this skill
        if old_alias:
             old_path = os.path.join(WORKFLOWS_DIR, f"{old_alias}.md")
             if os.path.exists(old_path):
                 os.remove(old_path)

        # 2. Create new workflow file
        if new_alias:
            skill_path = os.path.join(SKILLS_DIR, skill_id)
            description = SkillsService._get_skill_description_only(skill_path)
            
            SkillsService._create_workflow_file(skill_id, new_alias, description)
            return True
            
        return False

    @staticmethod
    def regenerate_defaults():
        """
        Regenerates default aliases for all skills that don't have one? 
        Or just runs the full generation logic again (potentially checking for conflicts).
        For simplicity, strict regeneration of defaults if missing.
        """
        if not os.path.exists(WORKFLOWS_DIR):
            os.makedirs(WORKFLOWS_DIR)

        current_aliases = SkillsService._get_current_aliases()
        skills = [d for d in os.listdir(SKILLS_DIR) if os.path.isdir(os.path.join(SKILLS_DIR, d)) and not d.startswith('.')]
        
        count = 0
        for skill_id in skills:
            # Check if skill already has an alias
            if skill_id in current_aliases:
                continue
                
            # If not, try to assign default
            alias = DEFAULT_ALIASES.get(skill_id)
            if not alias:
                if skill_id.startswith("baoyu-"):
                    alias = skill_id.replace("baoyu-", "")
                else:
                    alias = skill_id # Fallback
            
            # Check if this alias is already taken by another skill?
            # For now, let's just write it.
            skill_path = os.path.join(SKILLS_DIR, skill_id)
            description = SkillsService._get_skill_description_only(skill_path)
            SkillsService._create_workflow_file(skill_id, alias, description)
            count += 1
            
        return count

    # --- Helpers ---

    @staticmethod
    def _parse_skill_md(file_path):
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
            
        data = {
            "content": content,
            "path": file_path
        }
        
        if content.startswith('---'):
            try:
                parts = content.split('---', 2)
                if len(parts) >= 3:
                    frontmatter = yaml.safe_load(parts[1])
                    if frontmatter:
                        data.update(frontmatter)
                        data['content'] = parts[2].strip()
            except Exception as e:
                print(f"Error parsing frontmatter {file_path}: {e}")
                
        return data

    @staticmethod
    def _get_skill_description_only(skill_path):
        readme_path = os.path.join(skill_path, "SKILL.md")
        if os.path.exists(readme_path):
             data = SkillsService._parse_skill_md(readme_path)
             return data.get('description', f"Use the {os.path.basename(skill_path)} skill.")
        return ""

    @staticmethod
    def _create_workflow_file(skill_id, alias, description):
        filename = f"{alias}.md"
        filepath = os.path.join(WORKFLOWS_DIR, filename)

        if not description:
            description = f"Use the {skill_id} skill."

        content = f"""---
description: {description}
---

1. Use the `{skill_id}` skill located at `~/.agent/skills/{skill_id}`.
2. Follow the instructions in the skill's `SKILL.md` to {description.lower().replace(skill_id, 'it') if description else 'use it'}
"""
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)

    @staticmethod
    def _get_current_aliases():
        """
        Returns map: { skill_id: alias }
        Parses all .md files in workflows dir.
        Looking for pattern: "Use the `SKILL_ID` skill"
        """
        mapping = {}
        if not os.path.exists(WORKFLOWS_DIR):
            return mapping
            
        for filename in os.listdir(WORKFLOWS_DIR):
            if not filename.endswith(".md"):
                continue
                
            alias = filename[:-3]
            filepath = os.path.join(WORKFLOWS_DIR, filename)
            
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    content = f.read()
                    
                # Regex to find skill ID
                # Matches: "Use the `skill-name` skill"
                match = re.search(r"Use the `([^`]+)` skill", content)
                if match:
                    skill_id = match.group(1)
                    mapping[skill_id] = alias
            except:
                continue
                
        return mapping
