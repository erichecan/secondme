"""
Node 1: 理论与认知锚定器
2026-03-06 创建
概念扩展 -> 用户选子方向 -> 理论检索 -> 用户选理论
"""
from pathlib import Path

MEMORY_ROOT = Path(__file__).resolve().parent.parent / "memory"
THEORIES_DIR = MEMORY_ROOT / "L3_knowledge" / "theories"


def expand_concept(concept: str, use_llm: bool = True) -> list[str]:
    """概念扩展：生成 3-5 个子方向。use_llm=True 时调用 LLM，否则用模板"""
    if use_llm:
        try:
            from agents.llm_client import generate_with_fallback
            prompt = f"""针对主题「{concept}」，生成 4 个可深入探讨的子方向。
每行一个，格式如：{concept} - 子方向名
例如：普通人如何做个人IP - 冷启动
只输出 4 行，不要编号和多余文字。"""
            raw = generate_with_fallback(prompt, max_tokens=300)
            if raw and "[LLM" not in raw:
                lines = [l.strip() for l in raw.strip().split("\n") if l.strip()][:5]
                if lines:
                    return lines
        except Exception:
            pass
    return [
        f"{concept} - 冷启动",
        f"{concept} - 变现路径",
        f"{concept} - 内容定位",
        f"{concept} - 时间分配",
    ]


def retrieve_theories(sub_topic: str, limit: int = 5) -> list[dict]:
    """从知识库检索相关理论（占位，后续接入向量检索）"""
    # MVP: 从 theories 目录读取 markdown 文件
    theories = []
    if THEORIES_DIR.exists():
        for f in THEORIES_DIR.glob("*.md"):
            content = f.read_text(encoding="utf-8")
            # 简单解析：第一行作为 theory_name
            lines = content.strip().split("\n")
            theory_name = lines[0].replace("#", "").strip() if lines else f.stem
            theory_summary = "\n".join(lines[1:51]) if len(lines) > 1 else content[:500]
            theories.append({
                "theory_name": theory_name,
                "theory_summary": theory_summary[:500],
                "source": f.stem,
            })
    if not theories:
        theories = [
            {"theory_name": "杠杆效应", "theory_summary": "用一次投入撬动持续产出", "source": "穷查理宝典"},
            {"theory_name": "极值理论", "theory_summary": "极端事件决定长期结果", "source": "黑天鹅"},
            {"theory_name": "均值回归", "theory_summary": "偏离终将回归", "source": "随机漫步的傻瓜"},
        ]
    return theories[:limit]
