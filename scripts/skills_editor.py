
import http.server
import socketserver
import json
import os
import webbrowser
from urllib.parse import parse_qs, urlparse

# Configuration
PORT = 8999
SKILLS_FILE = '/Users/eric/Desktop/secondme/dashboard-v2/src/data/skills.json'

class SkillsEditorHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            self.wfile.write(self.get_html().encode('utf-8'))
        elif self.path == '/api/skills':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            with open(SKILLS_FILE, 'r') as f:
                self.wfile.write(f.read().encode('utf-8'))
        else:
            self.send_error(404)

    def do_POST(self):
        if self.path == '/api/update_alias':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            data = json.loads(post_data.decode('utf-8'))
            
            skill_id = data.get('id')
            new_alias = data.get('alias')
            
            if self.update_alias(skill_id, new_alias):
                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps({'status': 'success', 'message': 'Alias updated'}).encode('utf-8'))
            else:
                self.send_error(500, "Failed to update alias")

    def update_alias(self, skill_id, new_alias):
        try:
            with open(SKILLS_FILE, 'r') as f:
                skills = json.load(f)
            
            updated = False
            for skill in skills:
                if skill.get('id') == skill_id:
                    skill['alias'] = new_alias
                    updated = True
                    break
            
            if updated:
                with open(SKILLS_FILE, 'w') as f:
                    json.dump(skills, f, indent=2, ensure_ascii=False)
                return True
            return False
        except Exception as e:
            print(f"Error updating file: {e}")
            return False

    def get_html(self):
        return """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Skills Editor</title>
    <style>
        body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; background: #f9fafb; color: #111827; padding: 2rem; }
        .container { max-width: 900px; margin: 0 auto; }
        h1 { font-size: 2rem; font-weight: 700; margin-bottom: 0.5rem; text-align: center; color: #4f46e5; }
        .subtitle { text-align: center; color: #6b7280; margin-bottom: 2rem; }
        .search-box { width: 100%; padding: 1rem; font-size: 1.1rem; border: 2px solid #e5e7eb; border-radius: 0.5rem; margin-bottom: 2rem; outline: none; }
        .search-box:focus { border-color: #6366f1; }
        .skill-card { background: white; padding: 1.5rem; border-radius: 0.75rem; box-shadow: 0 1px 3px rgba(0,0,0,0.1); margin-bottom: 1rem; border: 1px solid #f3f4f6; }
        .skill-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.5rem; }
        .skill-name { font-weight: 600; font-size: 1.1rem; }
        .skill-desc { color: #4b5563;font-size: 0.95rem; margin-bottom: 1rem; }
        
        .alias-editor { display: flex; align-items: center; gap: 0.5rem; background: #f3f4f6; padding: 0.5rem; border-radius: 0.5rem; }
        .prefix { color: #6b7280; font-family: monospace; }
        .alias-input { border: 1px solid #d1d5db; padding: 0.25rem 0.5rem; border-radius: 0.25rem; font-family: monospace; color: #4338ca; font-weight: 600; }
        .save-btn { background: #4f46e5; color: white; border: none; padding: 0.35rem 0.75rem; border-radius: 0.25rem; cursor: pointer; font-size: 0.9rem; }
        .save-btn:hover { background: #4338ca; }
        .status-msg { font-size: 0.8rem; margin-left: auto; color: #059669; opacity: 0; transition: opacity 0.5s; }
        .status-msg.show { opacity: 1; }
        
        .hidden { display: none; }
    </style>
</head>
<body>
    <div class="container">
        <h1>Skills Command Editor</h1>
        <p class="subtitle">Edits update <code>dashboard-v2/src/data/skills.json</code> directly. <strong>Redeploy required for changes to go live.</strong></p>
        
        <input type="text" id="searchInput" class="search-box" placeholder="Search skills..." autofocus>
        
        <div id="skillsList">Loading...</div>
    </div>

    <script>
        let skills = [];

        async function loadSkills() {
            const res = await fetch('/api/skills');
            skills = await res.json();
            renderSkills(skills);
        }

        function renderSkills(data) {
            const container = document.getElementById('skillsList');
            container.innerHTML = data.map(skill => `
                <div class="skill-card" data-search="${(skill.name + ' ' + (skill.alias||'') + ' ' + skill.description).toLowerCase()}">
                    <div class="skill-header">
                        <div class="skill-name">${skill.name}</div>
                    </div>
                    <div class="skill-desc">${skill.description || 'No description'}</div>
                    <div class="alias-editor">
                        <span class="prefix">Command: /</span>
                        <input type="text" class="alias-input" value="${skill.alias || ''}" id="input-${skill.id}">
                        <button class="save-btn" onclick="saveAlias('${skill.id}')">Save</button>
                        <span class="status-msg" id="msg-${skill.id}">Saved!</span>
                    </div>
                </div>
            `).join('');
            
            // Re-apply search filter if term exists
            filterSkills(document.getElementById('searchInput').value);
        }

        async function saveAlias(id) {
            const input = document.getElementById(`input-${id}`);
            const msg = document.getElementById(`msg-${id}`);
            const newAlias = input.value.trim();
            
            try {
                const res = await fetch('/api/update_alias', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({ id: id, alias: newAlias })
                });
                
                if (res.ok) {
                    msg.classList.add('show');
                    setTimeout(() => msg.classList.remove('show'), 2000);
                    // Update local data
                    const skill = skills.find(s => s.id === id);
                    if (skill) skill.alias = newAlias;
                } else {
                    alert('Failed to save');
                }
            } catch (e) {
                console.error(e);
                alert('Error saving');
            }
        }

        function filterSkills(term) {
            term = term.toLowerCase();
            document.querySelectorAll('.skill-card').forEach(card => {
                const searchData = card.getAttribute('data-search');
                // Also check current input value
                const inputVal = card.querySelector('input').value.toLowerCase();
                
                if (searchData.includes(term) || inputVal.includes(term)) {
                    card.classList.remove('hidden');
                } else {
                    card.classList.add('hidden');
                }
            });
        }

        document.getElementById('searchInput').addEventListener('input', (e) => filterSkills(e.target.value));

        loadSkills();
    </script>
</body>
</html>
        """

def run_server():
    if not os.path.exists(SKILLS_FILE):
        print(f"Error: {SKILLS_FILE} not found!")
        return

    print(f"Starting Local Skills Editor on port {PORT}...")
    print(f"Target file: {SKILLS_FILE}")
    
    # Open browser automatically
    webbrowser.open(f'http://localhost:{PORT}')
    
    with socketserver.TCPServer(("", PORT), SkillsEditorHandler) as httpd:
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nShutting down server.")

if __name__ == '__main__':
    run_server()
