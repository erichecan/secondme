# 2026-03-06 创建
# Node 2: 痛点与反转分析师 (Conflict Engine)

"""
从爆款数据库检索对标内容，生成「常规认知 vs 底层逻辑反转」逻辑链。
Human-in-the-loop: 用户确认反转逻辑后再进入 Node 3。
"""

import json
from pathlib import Path
from typing import Dict, Any, List, Optional

# 记忆系统路径（项目内独立）
MEMORY_ROOT = Path(__file__).resolve().parent.parent / "memory"
DATA_ROOT = Path(__file__).resolve().parent.parent / "data"
VIRAL_JSON = DATA_ROOT / "viral_content" / "viral_content.json"


def _load_viral_content() -> List[Dict]:
    """加载爆款数据库"""
    if not VIRAL_JSON.exists():
        return []
    try:
        return json.loads(VIRAL_JSON.read_text(encoding="utf-8"))
    except Exception:
        return []


def _retrieve_viral(sub_topic: str, limit: int = 5) -> List[Dict]:
    """按关键词检索爆款内容（简单匹配）"""
    items = _load_viral_content()
    if not items:
        return []
    # 关键词匹配：sub_topic 包含 topic/sub_topic 或反之
    keywords = set()
    for part in sub_topic.replace("-", " ").split():
        if len(part) > 1:
            keywords.add(part)
    scored = []
    for item in items:
        score = 0
        text = f"{item.get('topic','')} {item.get('sub_topic','')} {item.get('title','')} {item.get('content','')}"
        for kw in keywords:
            if kw in text:
                score += 1
        if score > 0:
            scored.append((score, item))
    scored.sort(key=lambda x: -x[0])
    return [item for _, item in scored[:limit]]


def run(
    sub_topic: str,
    theory_name: str,
    theory_summary: str,
    viral_db_path: Optional[Path] = None,
) -> Dict[str, Any]:
    """
    执行痛点与反转分析。
    从爆款库检索 + LLM 生成反转逻辑。
    """
    viral_items = _retrieve_viral(sub_topic)
    viral_refs = "\n".join(
        f"- {i.get('title','')}: {i.get('content','')[:200]}..."
        for i in viral_items[:3]
    ) if viral_items else "（暂无对标内容）"

    # 调用 LLM 生成反转逻辑
    from agents.llm_client import generate_with_fallback

    sys_prompt = """你是爆款内容分析师。根据主题、理论和爆款对标，输出「常规认知」与「底层逻辑反转」。
输出格式为 JSON，仅包含 conventional_belief、reversal_logic、supporting_points 三个字段。
conventional_belief: 大众的常规做法/误区（1-2句）
reversal_logic: 基于理论的底层逻辑反转（1-2句）
supporting_points: 支撑论点的列表，每项1句"""

    user_prompt = f"""
主题: {sub_topic}
理论: {theory_name}
理论摘要: {theory_summary}

爆款对标:
{viral_refs}

请生成 JSON，不要其他文字。"""

    raw = generate_with_fallback(user_prompt, sys_prompt, max_tokens=800)
    # 解析 JSON（可能被 markdown 包裹或 ```json ... ```）
    import re
    code_match = re.search(r"```(?:json)?\s*(\{[\s\S]*?\})\s*```", raw)
    if code_match:
        raw = code_match.group(1)
    match = re.search(r"\{[\s\S]*\}", raw)
    if match:
        try:
            data = json.loads(match.group())
            return {
                "conventional_belief": data.get("conventional_belief", ""),
                "reversal_logic": data.get("reversal_logic", ""),
                "supporting_points": data.get("supporting_points", []),
                "needs_hitl_confirmation": True,
            }
        except json.JSONDecodeError:
            pass

    # 解析失败时返回占位
    return {
        "conventional_belief": f"大众在「{sub_topic}」上的常规做法",
        "reversal_logic": f"基于「{theory_name}」的底层逻辑反转",
        "supporting_points": [],
        "needs_hitl_confirmation": True,
    }
