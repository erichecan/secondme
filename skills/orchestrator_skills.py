import logging
from datetime import datetime

logger = logging.getLogger("OrchestratorSkills")

def morning_briefing(user_name: str = "Eric"):
    """
    Simulates generating a morning briefing.
    In real life, this would call LLM to summarize calendar/tasks.
    """
    logger.info(f"Generating morning briefing for {user_name}...")
    
    briefing = f"""
    Good morning {user_name}! 
    Time: {datetime.now().strftime('%H:%M')}
    
    Priorities today:
    1. Check 2nd brain.
    2. Deploy server.
    """
    
    # Normally we would send this via email or save to a file
    print(briefing) 
    return briefing
