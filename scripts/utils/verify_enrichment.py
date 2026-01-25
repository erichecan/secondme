import requests
import json
import time

BASE_URL = "http://localhost:8000"

def verify_enrichment():
    print("🚀 Starting Verification: Task Enrichment logic...")
    
    # 1. Create a Task
    print("\n1. Creating Task...")
    task_data = {
        "title": "Launch Google Ads Campaign",
        "description": "Need to setup ads for the new furniture magazine.",
        "impact": "High",
        "urgency": "Medium" 
    }
    
    try:
        res = requests.post(f"{BASE_URL}/api/tasks", json=task_data)
        if res.status_code != 200:
            print(f"❌ Failed to create task: {res.text}")
            return
        
        task = res.json().get("task", {})
        task_id = task.get("id")
        print(f"✅ Task Created. ID: {task_id}, Title: {task.get('title')}")
        
    except Exception as e:
        print(f"❌ Connection Error: {e}")
        return

    # 2. Call Enrich Endpoint
    print(f"\n2. Calling /api/tasks/{task_id}/enrich (This triggers Gemini Flash)...")
    start_time = time.time()
    
    try:
        res = requests.post(f"{BASE_URL}/api/tasks/{task_id}/enrich")
        duration = time.time() - start_time
        
        if res.status_code != 200:
            print(f"❌ Enrichment Failed: {res.text}")
            return
            
        data = res.json()
        analysis = data.get("analysis", "")
        
        print(f"✅ Enrichment Successful! (Took {duration:.2f}s)")
        print("\n--- [Gemini Response Preview] ---")
        print(analysis[:500] + "...") 
        print("---------------------------------")
        
        if "Capability Check" in analysis and "L4 Alignment" in analysis:
             print("✅ Content Check Passed: Contains expected sections.")
        else:
             print("⚠️ Warning: Response format might be off.")
             
    except Exception as e:
        print(f"❌ Enrichment Error: {e}")

if __name__ == "__main__":
    verify_enrichment()
