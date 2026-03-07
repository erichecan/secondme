"""
Node 0: 风格校准器
2026-03-06 创建
加载目标博主风格，编码为 system prompt + 句式库
"""
import json
from pathlib import Path

MEMORY_ROOT = Path(__file__).resolve().parent.parent / "memory"
STYLES_DIR = MEMORY_ROOT / "styles"


def load_style(style_id: str = "elite-cognitive") -> dict:
    """加载指定风格的 system_prompt 和 phrase_bank"""
    style_dir = STYLES_DIR / style_id
    if not style_dir.exists():
        raise FileNotFoundError(f"风格不存在: {style_id}")

    system_prompt = ""
    prompt_path = style_dir / "system_prompt.md"
    if prompt_path.exists():
        system_prompt = prompt_path.read_text(encoding="utf-8")

    phrase_bank = {}
    phrase_path = style_dir / "phrase_bank.json"
    if phrase_path.exists():
        phrase_bank = json.loads(phrase_path.read_text(encoding="utf-8"))

    return {
        "style_id": style_id,
        "system_prompt": system_prompt,
        "phrase_bank": phrase_bank,
    }
