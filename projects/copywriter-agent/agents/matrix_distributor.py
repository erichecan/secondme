# 2026-03-06 创建
# Node 4: 多平台矩阵分发员 (Matrix Distributor)
# 2026-03-07 实现三个子 Agent，使用 LLM 生成各平台内容

"""
将 master_script.md 适配为视频分镜、小红书、博客三种格式。
可对接 baoyu-xhs-images 生成小红书配图。
"""

import json
from pathlib import Path
from typing import Dict, Any, List, Optional

MEMORY_ROOT = Path(__file__).resolve().parent.parent / "memory"


def _load_master_script(path: Path) -> str:
    if not path.exists():
        return ""
    return path.read_text(encoding="utf-8")


def _generate_video_storyboard(master_content: str) -> str:
    """生成视频分镜脚本：画面/旁白/BGM/字幕"""
    from agents.llm_client import generate_with_fallback
    prompt = f"""将以下母版脚本拆解为视频分镜脚本。

【母版脚本】
{master_content[:3000]}

输出格式（Markdown）：
## 分镜 1
- **画面**：...
- **旁白**：...
- **BGM**：...
- **字幕**：...
- **备注**：远景/特写/录屏时机

按 5-8 个分镜拆解，每镜 30-60 秒。"""
    return generate_with_fallback(prompt, max_tokens=2048)


def _generate_xhs_post(master_content: str, selected_title: str = "") -> str:
    """生成小红书图文：500字内，Emoji，金句。selected_title 作为首选封面标题"""
    from agents.llm_client import generate_with_fallback
    title_hint = f"\n【首选封面标题】{selected_title}\n" if selected_title else ""
    prompt = f"""将以下母版脚本改写为小红书图文，要求：
1. 500字以内
2. 适当使用 Emoji 结构化排版
3. 开头金句做钩子
4. 封面标题：优先使用「首选封面标题」，再补充 2 个备选{title_hint}

【母版脚本】
{master_content[:2500]}
"""
    return generate_with_fallback(prompt, max_tokens=1024)


def _generate_blog_post(master_content: str) -> str:
    """生成博客长文：扩充论据，小标题"""
    from agents.llm_client import generate_with_fallback
    prompt = f"""将以下母版脚本扩充为博客长文，要求：
1. 增加小标题（## ###）
2. 扩充论据和案例
3. 适合沉浸式阅读，1500-2500字
4. 保持原有逻辑和风格

【母版脚本】
{master_content[:3000]}
"""
    return generate_with_fallback(prompt, max_tokens=4096)


def run(
    master_script_path: Path,
    output_dir: Path,
    platforms: List[str] = None,
    style_id: str = "elite-cognitive",
    use_llm: bool = True,
    selected_title: str = "",
) -> Dict[str, Any]:
    """
    执行多平台分发。

    Args:
        master_script_path: 母版脚本路径
        output_dir: 输出目录（通常为 L1_creations/YYYY-MM-DD_topic/outputs/）
        platforms: 目标平台 ["video", "xhs", "blog"]，默认全部
        style_id: 风格 ID
        use_llm: 是否使用 LLM 生成，False 时仅创建占位文件
        selected_title: Node 3.5 用户选中的爆款标题，用于小红书封面

    Returns:
        {
            "video_storyboard_path": Path | None,
            "xhs_post_path": Path | None,
            "blog_post_path": Path | None,
        }
    """
    platforms = platforms or ["video", "xhs", "blog"]
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    master_content = _load_master_script(master_script_path)
    result = {}

    if "video" in platforms:
        out_path = output_dir / "video_storyboard.md"
        if use_llm and master_content:
            content = _generate_video_storyboard(master_content)
        else:
            content = "# 视频分镜\n\n（请配置 LLM 以生成）"
        out_path.write_text(content, encoding="utf-8")
        result["video_storyboard_path"] = out_path

    if "xhs" in platforms:
        out_path = output_dir / "xhs_post.md"
        if use_llm and master_content:
            content = _generate_xhs_post(master_content, selected_title=selected_title)
        else:
            content = "# 小红书图文\n\n（请配置 LLM 以生成）"
        out_path.write_text(content, encoding="utf-8")
        result["xhs_post_path"] = out_path

    if "blog" in platforms:
        out_path = output_dir / "blog_post.md"
        if use_llm and master_content:
            content = _generate_blog_post(master_content)
        else:
            content = "# 博客长文\n\n（请配置 LLM 以生成）"
        out_path.write_text(content, encoding="utf-8")
        result["blog_post_path"] = out_path

    return result
