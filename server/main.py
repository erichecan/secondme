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
from fastapi.responses import JSONResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi import Request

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

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """
    Ensure CORS headers are present even on 500 Internal Server Errors.
    Otherwise, the browser masks the true error with a 'CORS Policy' block.
    """
    logger.error(f"Global exception: {exc}", exc_info=True)
    
    origin = request.headers.get("origin")
    content = {"status": "error", "message": "Internal Server Error", "detail": str(exc)}
    
    response = JSONResponse(status_code=500, content=content)
    
    # Manually attach CORS headers if origin is allowed
    if origin in origins:
        response.headers["Access-Control-Allow-Origin"] = origin
        response.headers["Access-Control-Allow-Credentials"] = "true"
        response.headers["Access-Control-Allow-Methods"] = "*"
        response.headers["Access-Control-Allow-Headers"] = "*"
        
    return response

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
            # Add energy_type to tasks
            await session.execute(text("ALTER TABLE tasks ADD COLUMN IF NOT EXISTS energy_type VARCHAR"))
            # Add due_date to tasks (just in case)
            await session.execute(text("ALTER TABLE tasks ADD COLUMN IF NOT EXISTS due_date TIMESTAMP WITH TIME ZONE"))
            
            await session.commit()
            return {"status": "migrated", "message": "Schema updated successfully."}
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
    impact: Optional[str] = None
    urgency: Optional[str] = None
    energy_type: Optional[str] = None
    due_date: Optional[datetime] = None
    small_bet_id: Optional[int] = None
    parent_id: Optional[int] = None
    auto_decompose: Optional[bool] = False

class TaskResponse(BaseModel):
    id: int
    title: str
    description: Optional[str]
    status: str
    priority: str
    quadrant: str
    energy_type: Optional[str]
    due_date: Optional[datetime]
    small_bet_id: Optional[int]
    parent_id: Optional[int]
    created_at: datetime
    completed_at: Optional[datetime]

    class Config:
        orm_mode = True

class SmallBetCreate(BaseModel):
    title: str
    description: Optional[str] = None

class SmallBetResponse(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    status: str
    revenue_generated: int
    created_at: datetime

    class Config:
        orm_mode = True

class SmallBetUpdate(BaseModel):
    status: Optional[str] = None
    revenue_generated: Optional[int] = None
    title: Optional[str] = None
    description: Optional[str] = None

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
            impact=task_in.impact,
            urgency=task_in.urgency,
            energy_type=task_in.energy_type,
            due_date=task_in.due_date,
            small_bet_id=task_in.small_bet_id,
            parent_id=task_in.parent_id,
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
                "quadrant": db_task.quadrant,
                "energy_type": db_task.energy_type,
                "small_bet_id": db_task.small_bet_id,
                "parent_id": db_task.parent_id
            }
        }

from server.brain_service import decompose_task_into_bets_and_missions, evaluate_task_category

@app.post("/api/tasks/smart-create")
async def smart_create_task(task_in: TaskCreate):
    """
    Intelligently decides if input is a Small Bet or Mission, 
    decomposes if necessary, and saves all items with hierarchy.
    """
    from server.database import SmallBet
    
    analysis = await decompose_task_into_bets_and_missions(task_in.title)
    
    async with AsyncSessionLocal() as session:
        created_bet_id = None
        parent_task_id = None
        
        # 1. Handle Small Bet Creation
        if analysis["type"] == "small_bet" and analysis["bet"]:
            db_bet = SmallBet(
                title=analysis["bet"]["title"],
                description=analysis["bet"]["description"]
            )
            session.add(db_bet)
            await session.commit()
            await session.refresh(db_bet)
            created_bet_id = db_bet.id
            
        # 2. Create the Parent Task (The original comprehensive idea)
        # Even if it becomes a Small Bet, we keep a "Master Task" for the dashboard
        parent_task = Task(
            title=task_in.title,
            description=f"Automated decomposition of: {task_in.title}",
            small_bet_id=created_bet_id or task_in.small_bet_id,
            status="pending"
        )
        import server.todo_engine
        parent_task = await server.todo_engine.TodoEngine.evaluate_task(parent_task)
        session.add(parent_task)
        await session.commit()
        await session.refresh(parent_task)
        parent_task_id = parent_task.id

        # 3. Handle Missions (Sub-tasks)
        processed_missions = []
        for m in analysis["missions"]:
            db_task = Task(
                title=m["title"],
                description=m.get("description", ""),
                energy_type=m.get("energy_type", "Shallow"),
                small_bet_id=created_bet_id or task_in.small_bet_id,
                parent_id=parent_task_id,
                status="pending"
            )
            # Evaluate P/Q for each sub-task
            db_task = await server.todo_engine.TodoEngine.evaluate_task(db_task)
            session.add(db_task)
            processed_missions.append(db_task)
            
        await session.commit()
        
        return {
            "status": "success",
            "type": analysis["type"],
            "bet_id": created_bet_id,
            "parent_task_id": parent_task_id,
            "mission_count": len(processed_missions)
        }

from server.brain_service import enrich_task_with_llm

class TaskUpdate(BaseModel):
    status: Optional[str] = None
    priority: Optional[str] = None
    quadrant: Optional[str] = None
    description: Optional[str] = None
    energy_type: Optional[str] = None
    small_bet_id: Optional[int] = None
    parent_id: Optional[int] = None
    due_date: Optional[datetime] = None
    completed_at: Optional[datetime] = None

@app.patch("/api/tasks/{task_id}/status")
async def update_task_status(task_id: int, task_update: TaskUpdate):
    async with AsyncSessionLocal() as session:
        result = await session.execute(select(Task).where(Task.id == task_id))
        task = result.scalars().first()
        if not task:
            raise HTTPException(status_code=404, detail="Task not found")
        
        # Update only fields that were explicitly sent in the request
        update_data = task_update.dict(exclude_unset=True)
        
        for key, value in update_data.items():
            if key == 'status' and value == 'done':
                task.completed_at = datetime.now()
            setattr(task, key, value)
            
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
                "status": t.status,
                "energy_type": t.energy_type,
                "small_bet_id": t.small_bet_id,
                "parent_id": t.parent_id,
                "created_at": t.created_at.isoformat(),
                "completed_at": t.completed_at.isoformat() if t.completed_at else None,
                "due_date": t.due_date.isoformat() if t.due_date else None
            }
            for t in tasks
        ]}

@app.get("/api/small-bets")
async def get_small_bets():
    async with AsyncSessionLocal() as session:
        result = await session.execute(select(SmallBet).order_by(SmallBet.created_at.desc()))
        bets = result.scalars().all()
        # Fallback if no bets exist
        return {"small_bets": bets}

@app.post("/api/small-bets")
async def create_small_bet(bet_in: SmallBetCreate):
    async with AsyncSessionLocal() as session:
        db_bet = SmallBet(
            title=bet_in.title,
            description=bet_in.description,
            status="evaluating"
        )
        session.add(db_bet)
        await session.commit()
        await session.refresh(db_bet)
        return {"status": "success", "small_bet": db_bet}

@app.patch("/api/small-bets/{bet_id}")
async def update_small_bet(bet_id: int, bet_update: SmallBetUpdate):
    async with AsyncSessionLocal() as session:
        result = await session.execute(select(SmallBet).where(SmallBet.id == bet_id))
        bet = result.scalars().first()
        if not bet:
            raise HTTPException(status_code=404, detail="Small Bet not found")
        
        if bet_update.status:
            bet.status = bet_update.status
        if bet_update.revenue_generated is not None:
            bet.revenue_generated = bet_update.revenue_generated
        if bet_update.title:
            bet.title = bet_update.title
        if bet_update.description:
            bet.description = bet_update.description
            
        await session.commit()
        await session.refresh(bet)
        return {"status": "success", "small_bet": bet}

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


# --- Static File Serving (SPA Support) ---
# Check if static directory exists (it will be created by Docker build)
STATIC_DIR = "static"
if os.path.exists(STATIC_DIR):
    app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

    @app.get("/{full_path:path}")
    async def serve_spa(request: Request, full_path: str):
        # API requests should not be caught by this
        if full_path.startswith("api/"):
            raise HTTPException(status_code=404, detail="API route not found")
        
        # If file exists in static, serve it (e.g. logo, assets)
        file_path = os.path.join(STATIC_DIR, full_path)
        if os.path.isfile(file_path):
            return FileResponse(file_path)
            
        # Default to index.html for SPA routing
        return FileResponse(os.path.join(STATIC_DIR, "index.html"))


# --- Skills Management Endpoints ---
from server.skills_service import SkillsService

class AliasUpdate(BaseModel):
    alias: str

@app.get("/api/skills")
async def list_skills():
    """
    Returns list of installed skills with current aliases.
    """
    try:
        skills = SkillsService.get_all_skills()
        return {"skills": skills}
    except Exception as e:
        logger.error(f"Failed to list skills: {e}")
        return {"skills": []}

@app.post("/api/skills/{skill_id}/alias")
async def update_skill_alias(skill_id: str, body: AliasUpdate):
    """
    Updates the slash command alias for a skill.
    """
    try:
        success = SkillsService.update_alias(skill_id, body.alias)
        if success:
             return {"status": "success", "skill_id": skill_id, "new_alias": body.alias}
        else:
             raise HTTPException(status_code=500, detail="Failed to update alias")
    except Exception as e:
        logger.error(f"Failed to update alias: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/skills/refresh")
async def refresh_skills_defaults():
    """
    Regenerates missing aliases using defaults.
    """
    try:
        count = SkillsService.regenerate_defaults()
        return {"status": "success", "generated_count": count}
    except Exception as e:
         logger.error(f"Failed to refresh skills: {e}")
         raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run("server.main:app", host="0.0.0.0", port=8000, reload=True)
