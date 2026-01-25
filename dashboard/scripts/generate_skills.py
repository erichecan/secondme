import os
import glob
import json
import yaml

SKILLS_DIR = os.path.expanduser("~/.agent/skills")
OUTPUT_FILE = os.path.abspath(os.path.join(os.path.dirname(__file__), "../src/data/skills.json"))

def parse_skill_md(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Extract YAML frontmatter
    if content.startswith('---'):
        try:
            parts = content.split('---', 2)
            if len(parts) >= 3:
                frontmatter = yaml.safe_load(parts[1])
                body = parts[2]
                return {
                    **frontmatter,
                    "content": body.strip(),
                    "path": file_path
                }
        except Exception as e:
            print(f"Error parsing frontmatter for {file_path}: {e}")
    
    return {
        "name": os.path.basename(os.path.dirname(file_path)),
        "description": "No description available",
        "content": content,
        "path": file_path
    }

def main():
    skills = []
    
    # Ensure output directory exists
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    
    # Find all SKILL.md files
    skill_files = glob.glob(os.path.join(SKILLS_DIR, "*/SKILL.md"))
    
    for skill_file in skill_files:
        print(f"Processing {skill_file}...")
        skill_data = parse_skill_md(skill_file)
        # Use directory name as ID/fallback name
        skill_data['id'] = os.path.basename(os.path.dirname(skill_file))
        if 'name' not in skill_data:
            skill_data['name'] = skill_data['id']
            
        skills.append(skill_data)
        
    # Sort by name
    skills.sort(key=lambda x: x.get('name', '').lower())
    
    def json_serial(obj):
        """JSON serializer for objects not serializable by default json code"""
        from datetime import date, datetime
        if isinstance(obj, (date, datetime)):
            return obj.isoformat()
        raise TypeError (f"Type {type(obj)} not serializable")

    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        json.dump(skills, f, indent=2, default=json_serial)
        
    print(f"Generated {OUTPUT_FILE} with {len(skills)} skills.")

if __name__ == "__main__":
    main()
