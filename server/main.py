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

app = FastAPI(title="SecondMe Brain (Cloud)")

# CORS configuration
origins = [
    "https://sm.vettlab.com",
    "http://localhost:5173",
    "http://localhost:3000",
    "https://secondme-brain-547318332290.us-central1.run.app",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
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

# Logic initialization
engine = WorkflowEngine()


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


from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from server.database import init_db, get_db, InboxItem, AsyncSessionLocal
from sqlalchemy import select

# ... (Previous imports)

@app.on_event("startup")
async def startup_event():
    await init_db()

from sqlalchemy import text

@app.post("/api/admin/migrate_schema")
async def migrate_schema_manual():
    """
    Temporary endpoint to patch DB schema.
    """
    async with AsyncSessionLocal() as session:
        try:
            # Add status column
            await session.execute(text("ALTER TABLE inbox_items ADD COLUMN IF NOT EXISTS status VARCHAR DEFAULT 'unread'"))
            # Add summary column
            await session.execute(text("ALTER TABLE inbox_items ADD COLUMN IF NOT EXISTS summary TEXT"))
            await session.commit()
            return {"status": "migrated", "message": "Added status and summary columns"}
        except Exception as e:
            return {"status": "error", "message": str(e)}

# ... (Previous code)

# Mount static files (Frontend)
# We check if 'static' directory exists (it will in Docker, maybe not locally)
if os.path.exists("static"):
    app.mount("/assets", StaticFiles(directory="static/assets"), name="assets")

@app.get("/")
async def serve_frontend():
    if os.path.exists("static/index.html"):
        return FileResponse("static/index.html")
    return {"message": "SecondMe Brain API is running. (Dashboard build not found)"}

# Catch-all for React Router (if we had client-side routing, which we might later)
# For now, let's keep it simple. If we need deep links, we'd add a /{rest_of_path} handler returning index.html

from server.todo_engine import TodoEngine
from server.database import init_db, get_db, InboxItem, Task, AsyncSessionLocal, WorkSession

class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None
    priority: Optional[str] = None
    quadrant: Optional[str] = None
    impact: Optional[str] = None
    urgency: Optional[str] = None

class TaskResponse(BaseModel):
    id: int
    title: str
    description: Optional[str]
    status: str
    priority: str
    quadrant: str
    created_at: str

    class Config:
        orm_mode = True

@app.post("/api/tasks")
async def create_task(task_in: TaskCreate):
    """
    Create a new task with intelligent auto-evaluation.
    """
    async with AsyncSessionLocal() as session:
        # Create DB object
        db_task = Task(
            title=task_in.title,
            description=task_in.description,
            priority=task_in.priority,
            quadrant=task_in.quadrant,
            impact=task_in.impact,
            urgency=task_in.urgency,
            status="pending"
        )
        
        # Intelligent Evaluation (If fields are missing)
        db_task = await TodoEngine.evaluate_task(db_task)
        
        session.add(db_task)
        await session.commit()
        await session.refresh(db_task)
        
        return {
            "status": "success", 
            "task": {
                "id": db_task.id,
                "title": db_task.title,
                "priority": db_task.priority,
                "quadrant": db_task.quadrant
            }
        }

from server.brain_service import enrich_task_with_llm

class TaskUpdate(BaseModel):
    status: Optional[str] = None
    priority: Optional[str] = None
    quadrant: Optional[str] = None
    description: Optional[str] = None

@app.patch("/api/tasks/{task_id}/status")
async def update_task_status(task_id: int, task_update: TaskUpdate):
    async with AsyncSessionLocal() as session:
        result = await session.execute(select(Task).where(Task.id == task_id))
        task = result.scalars().first()
        if not task:
            raise HTTPException(status_code=404, detail="Task not found")
        
        if task_update.status:
            task.status = task_update.status
        if task_update.priority:
            task.priority = task_update.priority
        if task_update.quadrant:
            task.quadrant = task_update.quadrant
        if task_update.description:
            task.description = task_update.description
            
        await session.commit()
        await session.refresh(task)
        return {"status": "success", "task_id": task.id, "new_status": task.status}

class InboxUpdate(BaseModel):
    content: Optional[str] = None

@app.patch("/api/inbox/{item_id}")
async def update_inbox_item(item_id: int, item_update: InboxUpdate):
    """
    Update an inbox item (Idea/Bookmark).
    """
    async with AsyncSessionLocal() as session:
        result = await session.execute(select(InboxItem).where(InboxItem.id == item_id))
        item = result.scalars().first()
        if not item:
             raise HTTPException(status_code=404, detail="Item not found")
        
        if item_update.content:
            item.content = item_update.content
            
        await session.commit()
        return {"status": "success", "id": item.id}

@app.delete("/api/tasks/{task_id}")
async def delete_task(task_id: int):
    async with AsyncSessionLocal() as session:
        result = await session.execute(select(Task).where(Task.id == task_id))
        task = result.scalars().first()
        if not task:
             raise HTTPException(status_code=404, detail="Task not found")
        
        await session.delete(task)
        await session.commit()
        return {"status": "deleted", "task_id": task_id}

@app.post("/api/tasks/{task_id}/enrich")
async def enrich_task(task_id: int):
    """
    On-Demand: Calls LLM to generate 'Consult Brain' analysis.
    Prepends result to task description, archiving old analysis.
    """
    async with AsyncSessionLocal() as session:
        # Fetch Task
        result = await session.execute(select(Task).where(Task.id == task_id))
        task = result.scalars().first()
        
        if not task:
            raise HTTPException(status_code=404, detail="Task not found")
            
        # Call Brain Service
        analysis_report = await enrich_task_with_llm(task.title, task.description)
        
        # Format logic: Prepend new, fold old
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
        version_header = f"### 🧠 Brain Consultation (v{timestamp})\n"
        
        current_desc = task.description or ""
        
        # Check if there is existing content
        if current_desc.strip():
            # If previous content exists, wrap it in a foldable details block
            # But we only want to wrap the *previous analysis* if it was an analysis, 
            # or just wrap the whole previous description?
            # User said "fold old content". Let's wrap the entire previous description in a details block.
            
            # Simple approach: New Analysis + \n\n + <details>Old</details>
            new_desc = f"{version_header}\n{analysis_report}\n\n<details><summary>📜 点击查看历史分析 / 原始描述</summary>\n\n{current_desc}\n\n</details>"
            task.description = new_desc
        else:
            task.description = f"{version_header}\n{analysis_report}"
            
        await session.commit()
        await session.refresh(task)
        
        return {"status": "success", "analysis": analysis_report, "full_description": task.description}

@app.get("/api/tasks")
async def get_tasks(status: Optional[str] = None):
    """
    Get tasks. If status is None, returns all non-archived tasks (pending, in_progress).
    If status is 'all', returns everything including done.
    """
    async with AsyncSessionLocal() as session:
        query = select(Task)
        
        if status and status != 'all':
            query = query.where(Task.status == status)
        elif status is None:
             # Default: show pending and in_progress
             query = query.where(Task.status.in_(["pending", "in_progress"]))
             
        query = query.order_by(Task.priority.asc(), Task.created_at.desc())
        
        result = await session.execute(query)
        tasks = result.scalars().all()
        
        return {"tasks": [
            {
                "id": t.id,
                "title": t.title,
                "desc": t.description,
                "priority": t.priority,
                "quadrant": t.quadrant,
                "status": t.status
            }
            for t in tasks
        ]}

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
                "source": item.source,
                "timestamp": item.created_at.strftime("%Y-%m-%d %H:%M:%S") if item.created_at else "Unknown"
            }
            for item in items
        ]}

@app.delete("/api/inbox/{item_id}")
async def delete_inbox_item(item_id: int):
    async with AsyncSessionLocal() as session:
        result = await session.execute(select(InboxItem).where(InboxItem.id == item_id))
        item = result.scalars().first()
        if not item:
            raise HTTPException(status_code=404, detail="Item not found")
        
        await session.delete(item)
        await session.commit()
        return {"status": "deleted", "id": item_id}

@app.post("/api/inbox/{item_id}/promote")
async def promote_inbox_item(item_id: int):
    """
    Promote an Inbox Item (Idea) to a Task.
    """
    async with AsyncSessionLocal() as session:
        result = await session.execute(select(InboxItem).where(InboxItem.id == item_id))
        item = result.scalars().first()
        if not item:
            raise HTTPException(status_code=404, detail="Item not found")
            
        new_task = Task(
            title=item.content,
            description=f"Promoted from {item.type} (Source: {item.source or 'Unknown'})",
            status="pending",
            priority="P2",
            quadrant="Q2_PLAN"
        )
        
        new_task = await TodoEngine.evaluate_task(new_task)
        
        session.add(new_task)
        await session.delete(item)
        
        await session.commit()
        return {"status": "promoted", "new_task_id": new_task.id}

# --- Knowledge Engine Endpoints ---

@app.get("/api/knowledge")
async def get_knowledge_items():
    """
    Get bookmarks for Knowledge Engine (Reading Room).
    """
    async with AsyncSessionLocal() as session:
        # Get bookmarks (type='bookmark')
        result = await session.execute(
            select(InboxItem)
            .where(InboxItem.type == 'bookmark')
            .order_by(InboxItem.created_at.desc())
        )
        items = result.scalars().all()
        return {"items": items}

@app.post("/api/knowledge/{item_id}/process")
async def process_knowledge_item(item_id: int):
    """
    AI Summarization for a bookmark.
    """
    async with AsyncSessionLocal() as session:
        result = await session.execute(select(InboxItem).where(InboxItem.id == item_id))
        item = result.scalars().first()
        if not item:
             raise HTTPException(status_code=404, detail="Item not found")
        
        # Placeholder for AI Summarization
        # In real implementation, this would scrape URL and call LLM
        item.summary = f"### 🧠 AI Summary\nAuto-generated summary for {item.content}...\n- Key Point 1\n- Key Point 2\n"
        item.status = "processed"
        
        await session.commit()
        return {"status": "processed", "summary": item.summary}

# --- Flow Mode Endpoints ---

from server.database import WorkSession

class SessionCreate(BaseModel):
    task_id: Optional[int] = None
    duration_minutes: Optional[int] = None
    notes: Optional[str] = None

@app.post("/api/work-sessions")
async def log_work_session(session_in: SessionCreate):
    async with AsyncSessionLocal() as session:
        new_session = WorkSession(
            task_id=session_in.task_id,
            start_time=datetime.now(), # In real app, client should send start/end or duration
            duration_minutes=session_in.duration_minutes,
            notes=session_in.notes
        )
        session.add(new_session)
        await session.commit()
        return {"status": "logged", "id": new_session.id}


if __name__ == "__main__":
    uvicorn.run("server.main:app", host="0.0.0.0", port=8000, reload=True)
