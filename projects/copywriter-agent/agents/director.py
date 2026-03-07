"""
Node 3: 血肉注入与脚本生成 (The Director)
2026-03-06 创建
强制提问演示工具 -> 融合理论+反转+工具生成母版脚本
2026-03-07 接入 LLM 生成正文
"""
from pathlib import Path
from datetime import datetime

MEMORY_ROOT = Path(__file__).resolve().parent.parent / "memory"
L1_CREATIONS = MEMORY_ROOT / "L1_creations"
TEMPLATE_PATH = MEMORY_ROOT / "L3_knowledge" / "viral_templates" / "formula.md"


def generate_master_script(
    sub_topic: str,
    theory: dict,
    reversal: dict,
    demo_tool: str,
    style_prompt: str = "",
    use_llm: bool = True,
) -> str:
    """
    按爆款公式生成母版脚本
    结构：抛出理论 -> 否定大众 -> 解释黑盒 -> 工具演示 -> 降维催促
    """
    formula = ""
    if TEMPLATE_PATH.exists():
        formula = TEMPLATE_PATH.read_text(encoding="utf-8")

    body = ""
    if use_llm and style_prompt:
        from agents.llm_client import generate_with_fallback
        prompt = f"""请按以下爆款公式撰写一篇完整的视频/博客脚本，主题：{sub_topic}

【理论】{theory.get('theory_name', '')}：{theory.get('theory_summary', '')}
【常规认知】{reversal.get('conventional_belief', '')}
【底层逻辑反转】{reversal.get('reversal_logic', '')}
【演示工具/动作】{demo_tool}

【公式】五段式：1.抛出理论 2.指出大众误区 3.拆解底层逻辑 4.工具演示 5.降维催促
要求：口语化、有力量感、适当使用「对吧」「你想想」等拉入感表达，800-1200字。"""
        body = generate_with_fallback(prompt, system_prompt=style_prompt, max_tokens=2048)
    else:
        body = "（请配置 GEMINI_API_KEY 或 OPENAI_API_KEY 以生成正文）"

    script = f"""# {sub_topic} - 母版脚本
生成时间: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

## 结构标记（供 Node 4 解析）
- [theory] {theory.get('theory_name', '')}
- [reversal] {reversal.get('conventional_belief', '')} -> {reversal.get('reversal_logic', '')}
- [demo_tool] {demo_tool}

---

## 正文

{body}
"""
    return script


def save_creation(topic_slug: str, context: dict, master_script: str) -> Path:
    """保存创作到 L1_creations"""
    date_str = datetime.now().strftime("%Y-%m-%d")
    dir_name = f"{date_str}_{topic_slug}"
    creation_dir = L1_CREATIONS / dir_name
    creation_dir.mkdir(parents=True, exist_ok=True)

    import yaml
    (creation_dir / "context.yaml").write_text(
        yaml.dump(context, allow_unicode=True, default_flow_style=False),
        encoding="utf-8",
    )
    (creation_dir / "master_script.md").write_text(master_script, encoding="utf-8")
    (creation_dir / "outputs").mkdir(exist_ok=True)
    return creation_dir
