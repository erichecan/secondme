import logging
from server.database import AsyncSessionLocal, InboxItem

logger = logging.getLogger("MemoSkills")

async def save_to_inbox(content: str, type: str = "idea", source: str = None):
    """
    Saves content to the Postgres database.
    """
    try:
        async with AsyncSessionLocal() as session:
            new_item = InboxItem(
                content=content,
                type=type,
                source=source
            )
            session.add(new_item)
            await session.commit()
            await session.refresh(new_item)
            return f"Saved to Cloud Database (ID: {new_item.id})"
    except Exception as e:
        logger.error(f"DB Save Error: {e}")
        return f"Error saving to DB: {e}"

