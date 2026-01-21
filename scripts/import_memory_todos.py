import requests
import yaml
import os

API_BASE = "http://localhost:8000"

def import_todos():
    memory_path = "/Users/eric/Desktop/secondme/记忆系统/Memory/L1_情境层.yaml"
    
    if not os.path.exists(memory_path):
        print(f"File not found: {memory_path}")
        return

    with open(memory_path, 'r') as f:
        data = yaml.safe_load(f)

    todos = data.get('storage', {}).get('todo_list', [])
    
    print(f"Found {len(todos)} todos in Memory System.")

    for item in todos:
        payload = {
            "title": item['item'],
            "priority": item.get('priority', 'P2'),
            "description": f"Imported from Memory System (Created: {item.get('created', 'Unknown')})",
            "quadrant": "Q2_PLAN" if item.get('priority') == 'P0' else "Q1_DO", # Simple mapping
            "status": "pending"
        }
        
        try:
            res = requests.post(f"{API_BASE}/api/tasks", json=payload)
            if res.status_code == 200:
                print(f"✅ Imported: {item['item']}")
            else:
                print(f"❌ Failed to import: {item['item']} - {res.text}")
        except Exception as e:
            print(f"❌ Error: {e}")

if __name__ == "__main__":
    import_todos()
