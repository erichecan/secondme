import uvicorn
from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from apscheduler.schedulers.background import BackgroundScheduler
from typing import Optional, Dict, Any
import logging
import os
import yaml
import importlib.util
from datetime import datetime

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("SecondMe-Server")

app = FastAPI(title="SecondMe Local Brain")

# CORS for Chrome Extension
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In local dev, allow all. refine for production.
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Scheduler
scheduler = BackgroundScheduler()
scheduler.start()

# --- Models ---
class CaptureRequest(BaseModel):
    content: str
    type: str = "idea"  # idea, task, bookmark
    source: Optional[str] = None
    metadata: Optional[Dict[str, Any]] = {}

from server.utils import run_skill_func
from server.engine import WorkflowEngine

# ... (logging setup) ...

app = FastAPI(title="SecondMe Local Brain")
engine = WorkflowEngine()

# ... (CORS and Scheduler) ...

# ... (Models) ...

# --- Routes ---

@app.get("/api/health")
async def health_check():
    return {"status": "ok", "time": datetime.now().isoformat()}

@app.post("/api/capture")
async def capture(request: CaptureRequest, background_tasks: BackgroundTasks):
    """
    Universal capture endpoint for Chrome Extension
    """
    logger.info(f"Received capture: {request.type} - {request.content}")
    
    # Logic to route based on type
    skill_module = "memo_skills"
    skill_func = "save_to_inbox"
    
    try:
        # Use util function
        result = await run_skill_func(skill_module, skill_func, {
            "content": request.content, 
            "type": request.type,
            "source": request.source
        })
        return {"status": "success", "result": result}
    except Exception as e:
        logger.error(f"Capture failed: {e}")
        return {"status": "error", "message": str(e)}

@app.post("/api/workflow/{name}")
async def trigger_workflow(name: str, background_tasks: BackgroundTasks, payload: Dict[str, Any] = None):
    """
    Manually trigger a named workflow with optional input payload
    """
    input_data = payload or {}
    # Trigger in background
    background_tasks.add_task(engine.execute_workflow, name, input_data)
    return {"status": "triggered", "workflow": name, "input": input_data}


from server.database import init_db, get_db, InboxItem, AsyncSessionLocal
from sqlalchemy import select

# ... (Previous imports)

@app.on_event("startup")
async def startup_event():
    await init_db()

# ... (Previous code)

@app.get("/api/inbox/{type}")
async def get_inbox_items(type: str):
    """
    Reads items from the database.
    type: idea, task, bookmark
    """
    valid_types = ["idea", "task", "bookmark"]
    if type not in valid_types:
        raise HTTPException(status_code=400, detail=f"Invalid type. Must be one of {valid_types}")

    async with AsyncSessionLocal() as session:
        result = await session.execute(
            select(InboxItem).where(InboxItem.type == type).order_by(InboxItem.created_at.desc())
        )
        items = result.scalars().all()
        
        # Format for frontend
        return {"items": [
            {
                "id": item.id,
                "content": item.content,
                "type": item.type,
                "source": item.source,
                "timestamp": item.created_at.strftime("%Y-%m-%d %H:%M:%S")
            }
            for item in items
        ]}


if __name__ == "__main__":
    uvicorn.run("server.main:app", host="0.0.0.0", port=8000, reload=True)
