import requests
import json

BASE_URL = "https://secondme-brain-547318332290.us-central1.run.app/api"

def run_test():
    print("🚀 Starting API Verification (AI Evaluation)...")
    
    # 1. Create Task (No P/Q)
    task_payload = {
        "title": "Urgently Pay CRA Taxes", # Should be Q3 (Survival), P0
        "description": "Deadline is tomorrow. Very critical.",
    }
    print(f"1️⃣ Creating Smart Task: {task_payload}")
    res = requests.post(f"{BASE_URL}/tasks", json=task_payload)
    if res.status_code != 200:
        print(f"❌ Creation Failed: {res.text}")
        return
    
    task_data = res.json()["task"]
    task_id = task_data["id"]
    print(f"✅ Created Task ID: {task_id}")
    print(f"🧠 AI Classification: Priority={task_data['priority']}, Quadrant={task_data['quadrant']}")
    
    # 2. Check if categorization works
    if task_data['quadrant'] == 'Q3_DELEGATE' or 'Q3' in task_data['quadrant']:
         print("🎉 AI Correctly identified Q3 (Survival)!")
    else:
         print(f"⚠️ AI Result might be off: {task_data['quadrant']}")

if __name__ == "__main__":
    run_test()
