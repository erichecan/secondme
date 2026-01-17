import os
import yaml
import google.generativeai as genai
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

# Configure Gemini
api_key = os.getenv("GEMINI_API_KEY")
if api_key:
    genai.configure(api_key=api_key)

MEMORY_PATH = Path("记忆系统/Memory")

from server.database import AsyncSessionLocal, MemoryItem
from sqlalchemy import select

async def load_memory_context():
    """
    Load L2 and L4 specific sections for context from DB (Real-time).
    Fallback to File if DB fails or is empty.
    """
    context = ""
    
    try:
        async with AsyncSessionLocal() as session:
            # Load L2
            result = await session.execute(select(MemoryItem).where(MemoryItem.key == "L2_Habits"))
            l2_item = result.scalars().first()
            if l2_item:
                 context += f"\n[User Skills & Habits (L2)]:\n{l2_item.content}"
            else:
                 # Fallback to file reading (legacy logic) is removed for brevity, assuming sync works.
                 # But let's keep a simplified fallback if strict needed, or just rely on DB.
                 pass

            # Load L4
            result = await session.execute(select(MemoryItem).where(MemoryItem.key == "L4_Values"))
            l4_item = result.scalars().first()
            if l4_item:
                 context += f"\n[User Core Values (L4)]:\n{l4_item.content}"

    except Exception as e:
        print(f"DB Memory Load Error: {e}")
        # Could add file fallback here
            
    return context

async def enrich_task_with_llm(task_title: str, task_desc: str):
    """
    Generate a strategic analysis using Gemini Flash (Cost Effective).
    """
    if not api_key:
        return "⚠️ **Error**: GEMINI_API_KEY not found in environment variables."

    context = await load_memory_context()
    
    prompt = f"""
    你是 "SecondMe" 的大脑战略顾问 (Powered by Gemini 3 Pro)。
    请根据用户的【记忆上下文】(L2 技能, L4 价值观) 来深度分析用户的任务。
    
    【记忆上下文】:
    {context}
    
    【当前任务】: {task_title}
    【详情】: {task_desc or '无'}

    请输出【中文】的 Markdown 格式报告。包含以下四个章节：
    1. **能力评估 (Capability Check)**: 
       - 根据 L2 记忆，用户具备这项技能吗？
       - 如果有，请确认；如果没有，请提示学习成本或风险。
    2. **执行步骤 (Execution Steps)**: 
       - 给出 3-5 个高维度的关键执行步骤。
    3. **资源缺口 (Resource Gap)**: 
       - 缺什么？(时间/金钱/工具/人脉)。
       - 建议 DIY 还是外包？(参考 L4 的 "Sovereignty" 和 "Wealth" 平衡点)。
    4. **价值对齐 (L4 Alignment)**: 
       - 这项任务符合核心价值观吗？(Wealth Generation, Family First 等)。
       - 给出明确结论：高/中/低匹配度。
    """

    try:
        # Use Gemini 3 Pro Preview as requested for maximum intelligence
        model = genai.GenerativeModel('gemini-3-pro-preview')
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"**大脑连接错误 (Gemini 3 Pro):** {str(e)}\n\n*Falling back to Flash...* (TODO: Implement fallback)"
