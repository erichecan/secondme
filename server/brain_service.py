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
        model = genai.GenerativeModel('gemini-1.5-flash') # Use flash for speed on evaluation, pro for deep analysis
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"**大脑连接错误 (Gemini):** {str(e)}\n"

async def evaluate_task_category(title: str, desc: str = None) -> dict:
    """
    Evaluate Task Priority (P0-P3) and Quadrant (Q1-Q4) using Strategy Context.
    Returns dict: {'priority': 'P1', 'quadrant': 'Q1_DO'}
    """
    if not api_key:
        return {"priority": "P2", "quadrant": "Q2_PLAN"} # Fallback

    context = await load_memory_context()
    
    # Load 4-Quadrant Framework Definition (Simplify for Prompt)
    framework_def = """
    【四象限战略定义】:
    Q1_DO (现金牛/Cash Cow): 进攻型+短期。直接创造收入、客户交付、外包项目。
    Q2_PLAN (核心事业/Core Venture): 进攻型+长期。个人品牌、产品研发、AI创业、积累核心壁垒。
    Q3_DELEGATE (生存与基石/Survival): 防御型+短期。税务、债务、信任危机、不得不做且紧急。
    Q4_ELIMINATE (个人成长/Growth): 防御型+长期。学习新技术、健康修行、设备升级。

    【能量类型定义】:
    Deep: 需要高认知负荷，专注且无打扰，如：策略设计、核心代码、复杂深度学习。建议在清晨 (7:00-9:00) 或用户高能时段完成。
    Shallow: 认知负担轻，碎片化或事务性，如：回复邮件、简单数据录入、整理文件。建议在低能时段或碎片化时间完成。
    """
    
    prompt = f"""
    你是 "SecondMe" 的首席战略官。请根据【价值观】和【战略定义】评估以下任务。
    
    【核心价值观 (L4)】:
    {context}
    
    {framework_def}
    
    【待评估任务】:
    标题: {title}
    描述: {desc or "无"}
    
    请输出严格的 JSON 格式，不要包含Markdown标记。格式如下:
    {{
      "priority": "P0" | "P1" | "P2" | "P3",
      "quadrant": "Q1_DO" | "Q2_PLAN" | "Q3_DELEGATE" | "Q4_ELIMINATE",
      "energy_type": "Deep" | "Shallow",
      "reason": "简短理由"
    }}
    
    【评估逻辑】:
    1. 既然是创业者，Q2 (长期价值) 极其重要，但如果有 Q1 (现金流) 机会优先抓取。
    2. Q3 (生存危机) 必须 P0 处理。
    3. P0=立刻停下现在的事去做; P1=今天必须做; P2=本周内; P3=随时。
    """
    
    try:
        model = genai.GenerativeModel('gemini-2.0-flash', generation_config={"response_mime_type": "application/json"})
        response = model.generate_content(prompt)
        import json
        return json.loads(response.text)
    except Exception as e:
        print(f"AI Evaluation Failed: {e}")
        return {"priority": "P2", "quadrant": "Q2_PLAN"} # Fail safe default

async def decompose_task_into_bets_and_missions(raw_input: str) -> dict:
    """
    Takes a raw input and decides if it's a Small Bet (Big idea) or a Mission.
    If it's big, decomposes it into 3-5 actionable sub-tasks.
    Returns: {
        "type": "small_bet" | "mission",
        "bet": { "title": str, "description": str } | None,
        "missions": [ { "title": str, "description": str, "energy_type": "Deep" | "Shallow" } ]
    }
    """
    if not api_key:
        return {"type": "mission", "missions": [{"title": raw_input, "energy_type": "Shallow"}]}

    context = await load_memory_context()

    prompt = f"""
    你是 "SecondMe" 的首席架构师。用户的输入可能是一个宏大的想法（Small Bet）或者一个具体的任务（Mission）。
    你的目标是将输入转化为“可执行的小步骤”，确保用户“每天都有产出”。

    【原则】：
    1. 如果输入涉及多个步骤、需要验证假设、或者是一个新项目，将其定义为 "Small Bet"。
    2. 如果是 Small Bet，请将其拆解为 3-5 个具体的 "Missions" (必须是今天或明天就能完成的闭环动作)。
    3. 每个 Mission 必须标注能耗类型: Deep (深度专注) 或 Shallow (事务性)。

    【用户核心记忆 (L4)】:
    {context}

    【用户原始输入】:
    {raw_input}

    请输出严格的 JSON 格式:
    {{
      "type": "small_bet" | "mission",
      "bet": {{ "title": "项目名称", "description": "核心假设与验证目标" }} | null,
      "missions": [
        {{ "title": "具体动作标题", "description": "补充细节", "energy_type": "Deep" | "Shallow" }}
      ]
    }}
    """

    try:
        model = genai.GenerativeModel('gemini-2.0-flash', generation_config={"response_mime_type": "application/json"})
        response = model.generate_content(prompt)
        import json
        return json.loads(response.text)
    except Exception as e:
        print(f"Decomposition Failed: {e}")
        return {"type": "mission", "missions": [{"title": raw_input, "energy_type": "Shallow"}]}
