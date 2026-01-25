
import json
import os

SKILLS_PATH = '/Users/eric/Desktop/secondme/dashboard/src/data/skills.json'
OUTPUT_PATH = '/Users/eric/Desktop/secondme/local_skills_cheatsheet.html'

def generate_html():
    if not os.path.exists(SKILLS_PATH):
        print(f"Error: Skills file not found at {SKILLS_PATH}")
        return

    with open(SKILLS_PATH, 'r') as f:
        skills = json.load(f)

    html_content = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Agent Skills Cheatsheet</title>
    <style>
        body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif; background: #f9fafb; color: #111827; padding: 2rem; }
        .container { max-width: 800px; margin: 0 auto; }
        h1 { font-size: 2rem; font-weight: 700; margin-bottom: 2rem; text-align: center; color: #4f46e5; }
        .search-box { width: 100%; padding: 1rem; font-size: 1.1rem; border: 2px solid #e5e7eb; border-radius: 0.5rem; margin-bottom: 2rem; outline: none; transition: border-color 0.2s; }
        .search-box:focus { border-color: #6366f1; }
        .skill-card { background: white; padding: 1.5rem; border-radius: 0.75rem; box-shadow: 0 1px 3px rgba(0,0,0,0.1); margin-bottom: 1rem; border: 1px solid #f3f4f6; }
        .skill-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.5rem; }
        .skill-name { font-weight: 600; font-size: 1.1rem; }
        .skill-command { font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; background: #eff6ff; color: #4338ca; padding: 0.25rem 0.5rem; border-radius: 0.375rem; font-size: 0.9rem; }
        .skill-desc { color: #4b5563; line-height: 1.5; font-size: 0.95rem; }
        .footer { text-align: center; margin-top: 3rem; color: #9ca3af; font-size: 0.875rem; }
        .hidden { display: none; }
    </style>
</head>
<body>
    <div class="container">
        <h1>Agent Skills Cheatsheet</h1>
        <input type="text" id="searchInput" class="search-box" placeholder="Search skills, commands, or descriptions..." autofocus>
        
        <div id="skillsList">
"""

    for skill in skills:
        name = skill.get('name', 'Unknown')
        desc = skill.get('description', 'No description provided.')
        # Provide a default alias if missing, usually matches name
        alias = skill.get('alias', name)
        
        html_content += f"""
            <div class="skill-card" data-search="{name.lower()} {alias.lower()} {desc.lower()}">
                <div class="skill-header">
                    <div class="skill-name">{name}</div>
                    <div class="skill-command">/{alias}</div>
                </div>
                <div class="skill-desc">{desc}</div>
            </div>
"""

    html_content += """
        </div>
        <div class="footer">Generate locally by Agent</div>
    </div>

    <script>
        const searchInput = document.getElementById('searchInput');
        const cards = document.querySelectorAll('.skill-card');

        searchInput.addEventListener('input', (e) => {
            const term = e.target.value.toLowerCase();
            cards.forEach(card => {
                const searchData = card.getAttribute('data-search');
                if (searchData.includes(term)) {
                    card.classList.remove('hidden');
                } else {
                    card.classList.add('hidden');
                }
            });
        });
    </script>
</body>
</html>
"""

    with open(OUTPUT_PATH, 'w') as f:
        f.write(html_content)
    
    print(f"Successfully generated: {OUTPUT_PATH}")

if __name__ == '__main__':
    generate_html()
