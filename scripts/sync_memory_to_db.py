import asyncio
import os
import yaml
from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy.future import select

# Add parent directory to path to import server modules
import sys
sys.path.append(str(Path(__file__).parent.parent))

from server.database import AsyncSessionLocal, init_db, MemoryItem

load_dotenv()

MEMORY_PATH = Path("记忆系统/Memory")

FILES_TO_SYNC = {
    "L2_行为层.yaml": {"key": "L2_Habits", "category": "L2"},
    "L4_核心层.yaml": {"key": "L4_Values", "category": "L4"}
}

async def sync_memory():
    print("🧠 Starting Memory Sync to Neon DB...")
    
    # Ensure tables exist
    await init_db()
    
    async with AsyncSessionLocal() as session:
        for filename, meta in FILES_TO_SYNC.items():
            file_path = MEMORY_PATH / filename
            if not file_path.exists():
                print(f"⚠️ File not found: {filename}")
                continue
                
            print(f"📄 Processing {filename}...")
            
            try:
                with open(file_path, "r") as f:
                    content_dict = yaml.safe_load(f)
                    # Convert back to YAML string for storage, or store as JSON. 
                    # Keeping as YAML string is fine for LLM context injection.
                    content_str = yaml.dump(content_dict, allow_unicode=True)
                    
                # Check if exists
                stmt = select(MemoryItem).where(MemoryItem.key == meta["key"])
                result = await session.execute(stmt)
                existing_item = result.scalars().first()
                
                if existing_item:
                    existing_item.content = content_str
                    print(f"   🔄 Updated {meta['key']}")
                else:
                    new_item = MemoryItem(
                        key=meta["key"], 
                        category=meta["category"], 
                        content=content_str
                    )
                    session.add(new_item)
                    print(f"   ✅ Created {meta['key']}")
                    
            except Exception as e:
                print(f"   ❌ Error processing {filename}: {e}")
                
        await session.commit()
    
    print("✨ Memory Sync Complete!")

if __name__ == "__main__":
    asyncio.run(sync_memory())
