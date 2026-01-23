import os
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy import Column, Integer, String, DateTime, Text, func

from dotenv import load_dotenv

load_dotenv()

# Database URL from environment variable
# Example: postgresql+asyncpg://user:pass@host/dbname
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    # Fallback for local dev if not set (though we really want Postgres now)
    # Using sqlite for absolute fallback if needed, but intended for Neon
    DATABASE_URL = "sqlite+aiosqlite:///./local_backup.db"

engine = create_async_engine(DATABASE_URL, echo=False)

AsyncSessionLocal = sessionmaker(
    engine, class_=AsyncSession, expire_on_commit=False
)

Base = declarative_base()

class InboxItem(Base):
    __tablename__ = "inbox_items"

    id = Column(Integer, primary_key=True, index=True)
    content = Column(Text, nullable=False)
    type = Column(String, index=True) # idea, task, bookmark
    source = Column(String, nullable=True)
    
    # Knowledge Fields
    status = Column(String, default="unread") # unread, processing, archived
    summary = Column(Text, nullable=True)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class WorkSession(Base):
    __tablename__ = "work_sessions"
    
    id = Column(Integer, primary_key=True, index=True)
    task_id = Column(Integer, nullable=True) # Can be null if "freestyle" flow, but we enforce task usually
    start_time = Column(DateTime(timezone=True), nullable=False)
    end_time = Column(DateTime(timezone=True), nullable=True)
    duration_minutes = Column(Integer, nullable=True)
    notes = Column(Text, nullable=True)

class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    status = Column(String, default="pending") # pending, active, done
    
    # Intelligent Fields
    priority = Column(String, index=True) # P0, P1, P2, P3
    quadrant = Column(String, index=True) # Q1, Q2, Q3, Q4
    
    # 5-D Evaluation
    impact = Column(String, nullable=True) # High, Medium, Low
    urgency = Column(String, nullable=True) # High, Medium, Low
    energy_type = Column(String, nullable=True) # Deep, Shallow
    small_bet_id = Column(Integer, nullable=True, index=True) # Link to SmallBet
    parent_id = Column(Integer, nullable=True, index=True) # Parent Task ID
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    completed_at = Column(DateTime(timezone=True), nullable=True)
    due_date = Column(DateTime(timezone=True), nullable=True)

class SmallBet(Base):
    """
    A 'Small Bet' is a micro-project or experiment.
    """
    __tablename__ = "small_bets"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    status = Column(String, default="evaluating") # evaluating, validated, building, scaling, killed
    revenue_generated = Column(Integer, default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class MemoryItem(Base):
    """
    Stores L0-L4 memory components in DB for cloud access.
    """
    __tablename__ = "memory_items"
    
    id = Column(Integer, primary_key=True, index=True)
    key = Column(String, unique=True, index=True) # e.g. "L2_Habits", "L4_CoreValues"
    category = Column(String) # L1, L2, L3, L4
    content = Column(Text) # YAML or JSON content
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

async def get_db():
    async with AsyncSessionLocal() as session:
        yield session
