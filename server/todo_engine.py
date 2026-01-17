from server.database import Task
from sqlalchemy.orm import Session

class TodoEngine:
    @staticmethod
    def calculate_priority(impact: str, urgency: str) -> str:
        """
        Calculate priority based on impact and urgency.
        """
        impact_score = {"High": 3, "Medium": 2, "Low": 1, "高": 3, "中": 2, "低": 1}.get(impact, 1)
        urgency_score = {"High": 4, "Medium": 3, "Low": 2, "极高": 4, "高": 3, "中": 2, "低": 1}.get(urgency, 1)
        
        combined = impact_score * urgency_score
        
        if combined >= 9:
            return "P0"
        elif impact_score >= 2 and combined >= 4:
            return "P1"
        elif urgency_score >= 2:
            return "P2"
        else:
            return "P3"

    @staticmethod
    def determine_quadrant(title: str, description: str) -> str:
        """
        Heuristically determine quadrant based on keywords.
        Real implementation would use LLM for better accuracy.
        """
        text = (title + " " + (description or "")).lower()
        
        # Q1: Cash Cow - client, revenue, project, payment
        if any(kw in text for kw in ["client", "客户", "外包", "收入", "invoice", "项目交付", "money"]):
            return "Q1"
        
        # Q2: Core Venture - startup, product, IP, brand
        if any(kw in text for kw in ["创业", "产品", "ip", "品牌", "ai", "saas", "核心", "secondme"]):
            return "Q2"
        
        # Q3: Survival - urgent, tax, crisis, debt
        if any(kw in text for kw in ["紧急", "税", "cra", "危机", "债务", "deadline", "urgent"]):
            return "Q3"
        
        # Q4: Growth - learn, study, tool, health
        if any(kw in text for kw in ["学习", "研究", "工具", "健康", "修行", "read", "learn"]):
            return "Q4"
        
        # Default fallback
        return "Q2" # Default to Core Venture as optimistic bias

    @staticmethod
    def evaluate_task(task: Task):
        """
        Applies logic to fill in missing fields for a task object.
        Does not commit to DB.
        """
        if not task.quadrant:
            task.quadrant = TodoEngine.determine_quadrant(task.title, task.description)
        
        if not task.priority:
            # Default impact/urgency if not provided
            impact = task.impact or "Medium"
            urgency = task.urgency or "Medium"
            task.priority = TodoEngine.calculate_priority(impact, urgency)
            
        return task
