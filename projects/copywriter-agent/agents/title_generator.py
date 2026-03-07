# 2026-03-07 创建
# 标题撰写 Agent - 基于三个「毒辣」爆款公式

"""
在母版脚本生成后、多平台分发前，生成爆款标题供用户选择。
公式：1.极致的反常识 2.极其笃定的断言式 3.状态与搞钱挂钩
"""

from pathlib import Path
from typing import Dict, Any, List

MEMORY_ROOT = Path(__file__).resolve().parent.parent / "memory"
FORMULAS_PATH = MEMORY_ROOT / "L3_knowledge" / "viral_templates" / "title-formulas.md"


def _load_formulas() -> str:
    if FORMULAS_PATH.exists():
        return FORMULAS_PATH.read_text(encoding="utf-8")
    return ""


def generate_titles(
    sub_topic: str,
    theory: Dict[str, str],
    reversal: Dict[str, str],
    master_script: str = "",
    use_llm: bool = True,
    count_per_formula: int = 2,
) -> Dict[str, Any]:
    """
    按三个毒辣公式生成标题，每类 2 个，共 6 个。

    Returns:
        {
            "titles": [{"formula": "反常识", "title": "..."}, ...],
        }
    """
    formulas = _load_formulas()
    theory_name = theory.get("theory_name", "")
    theory_summary = theory.get("theory_summary", "")

    if use_llm:
        from agents.llm_client import generate_with_fallback
        import json
        import re

        sys_prompt = f"""你是爆款标题专家。根据以下三个公式生成标题，每类 {count_per_formula} 个，共 {count_per_formula * 3} 个。

【公式说明】
{formulas}

要求：
1. 反常识：颠覆大众深信不疑的「正确道理」，制造认知失调
2. 断言式：斩钉截铁，不用「可能」「也许」「大概」
3. 状态搞钱：把情绪/精力/心力问题直接等同于赚不到钱

输出格式为 JSON：
{{"反常识": ["标题1", "标题2"], "断言式": ["标题1", "标题2"], "状态搞钱": ["标题1", "标题2"]}}
不要其他文字，只要 JSON。"""

        user_prompt = f"""
主题: {sub_topic}
理论: {theory_name} - {theory_summary}
常规认知: {reversal.get('conventional_belief', '')}
底层逻辑: {reversal.get('reversal_logic', '')}

母版摘要（前500字）:
{master_script[:500] if master_script else "无"}
"""

        raw = generate_with_fallback(user_prompt, sys_prompt, max_tokens=800)
        match = re.search(r"\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}", raw, re.DOTALL)
        if match:
            try:
                data = json.loads(match.group())
                flat = []
                for formula_name, titles in [
                    ("反常识", data.get("反常识", [])[:count_per_formula]),
                    ("断言式", data.get("断言式", [])[:count_per_formula]),
                    ("状态搞钱", data.get("状态搞钱", [])[:count_per_formula]),
                ]:
                    for t in titles:
                        flat.append({"formula": formula_name, "title": t})
                return {"titles": flat}
            except (json.JSONDecodeError, TypeError):
                pass

    # 占位 / 解析失败
    fallback = [
        {"formula": "反常识", "title": f"绝对不要基于自身优势去{sub_topic}"},
        {"formula": "反常识", "title": f"越{sub_topic}越赚不到钱"},
        {"formula": "断言式", "title": f"为什么我不花钱做{sub_topic}"},
        {"formula": "断言式", "title": f"{sub_topic}真的耽误赚钱"},
        {"formula": "状态搞钱", "title": f"心力不足搞不了{sub_topic}"},
        {"formula": "状态搞钱", "title": f"精力跟不上就别想靠{sub_topic}发财"},
    ]
    return {"titles": fallback}


def save_titles(creation_dir: Path, titles_result: Dict[str, Any]) -> Path:
    """保存标题到创作目录"""
    import yaml
    creation_dir = Path(creation_dir)
    creation_dir.mkdir(parents=True, exist_ok=True)
    out = creation_dir / "titles.yaml"
    data = {
        "titles": titles_result.get("titles", []),
        "selected_title": titles_result.get("selected_title", ""),
    }
    out.write_text(yaml.dump(data, allow_unicode=True, default_flow_style=False), encoding="utf-8")
    # 同时生成可读的 titles.md
    md_path = creation_dir / "titles.md"
    lines = ["# 爆款标题候选\n", "## 已选\n", titles_result.get("selected_title", "（未选）") or "（未选）", "\n\n## 全部候选\n"]
    for t in titles_result.get("titles", []):
        lines.append(f"- [{t.get('formula','')}] {t.get('title','')}\n")
    md_path.write_text("".join(lines), encoding="utf-8")
    return out
