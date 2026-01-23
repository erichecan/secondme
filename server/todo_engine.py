from server.database import Task
from sqlalchemy.orm import Session

class TodoEngine:
    @staticmethod
    async def evaluate_task(task: Task):
        """
        Applies logic to fill in missing fields for a task object using AI.
        Does not commit to DB.
        """
        from server.brain_service import evaluate_task_category
        
        # Only evaluate if fields are missing
        if not task.quadrant or not task.priority:
            try:
                # Call AI
                result = await evaluate_task_category(task.title, task.description)
                
                # Apply result
                if not task.priority:
                    task.priority = result.get("priority", "P2")
                if not task.quadrant:
                    task.quadrant = result.get("quadrant", "Q2_PLAN")
                if not task.energy_type:
                    task.energy_type = result.get("energy_type", "Shallow")
                    
                # Store reason? Maybe in description or log. For now, just apply.
                # Only if description is empty, maybe prepend reason? No, keep it clean.
                
            except Exception as e:
                print(f"TodoEngine Error: {e}")
                # Fallback
                if not task.priority: task.priority = "P2"
                if not task.quadrant: task.quadrant = "Q2_PLAN"
            
        return task
