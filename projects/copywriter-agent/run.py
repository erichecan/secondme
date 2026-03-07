#!/usr/bin/env python3
# 2026-03-06 Copywriter Agent 主入口
# 2026-03-07 完整五节点流水线 + HITL

"""
爆款内容创作 Agent 主入口

用法:
  python run.py "普通人如何做个人IP"           # 交互式完整流程
  python run.py "概念" --no-llm               # 跳过 LLM（占位输出）
  python run.py "概念" --skip-platforms        # 不生成多平台
"""

import re
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(PROJECT_ROOT))


def _slug(s: str, max_len: int = 30) -> str:
    """生成 topic_slug"""
    s = "".join(c if c.isalnum() or c in "-_" else "-" for c in s[:max_len]).strip("-")
    return s or "topic"


def main():
    import argparse
    parser = argparse.ArgumentParser(description="爆款内容创作 Agent")
    parser.add_argument("concept", nargs="?", help="输入概念/主题")
    parser.add_argument("--style", default="elite-cognitive", help="风格 ID")
    parser.add_argument("--no-llm", action="store_true", help="不使用 LLM，输出占位")
    parser.add_argument("--skip-platforms", action="store_true", help="不执行 Node 4 多平台分发")
    parser.add_argument("--non-interactive", action="store_true", help="非交互模式，使用默认选择")
    args = parser.parse_args()

    concept = args.concept or input("请输入概念/主题: ").strip()
    if not concept:
        print("错误: 请提供概念")
        sys.exit(1)

    use_llm = not args.no_llm
    interactive = not args.non_interactive

    # Node 0: 风格校准
    from agents.style_calibrator import load_style
    style = load_style(args.style)
    if not style:
        print(f"错误: 未找到风格 {args.style}")
        sys.exit(1)
    print(f"[Node 0] 已加载风格: {args.style}\n")

    # Node 1: 理论与认知锚定
    from agents.theory_anchor import expand_concept, retrieve_theories
    sub_topics = expand_concept(concept, use_llm=use_llm)
    print("[Node 1] 概念扩展 - 请选择子方向:")
    for i, st in enumerate(sub_topics, 1):
        print(f"  {i}. {st}")
    if interactive:
        choice = input("请输入序号 (1-{}): ".format(len(sub_topics))).strip() or "1"
    else:
        choice = "1"
    idx = int(choice) - 1 if choice.isdigit() else 0
    sub_topic = sub_topics[min(idx, len(sub_topics) - 1)]
    print(f"已选: {sub_topic}\n")

    theories = retrieve_theories(sub_topic, limit=5)
    print("[Node 1] 理论检索 - 请选择理论:")
    for i, t in enumerate(theories, 1):
        print(f"  {i}. {t.get('theory_name', '')} ({t.get('source', '')})")
    if interactive:
        choice = input("请输入序号 (1-{}): ".format(len(theories))).strip() or "1"
    else:
        choice = "1"
    idx = int(choice) - 1 if choice.isdigit() else 0
    theory = theories[min(idx, len(theories) - 1)]
    theory = {"theory_name": theory.get("theory_name", ""), "theory_summary": theory.get("theory_summary", "")}
    print(f"已选: {theory['theory_name']}\n")

    # Node 2: 痛点与反转
    from agents.conflict_engine import run as conflict_run
    reversal_result = conflict_run(sub_topic, theory["theory_name"], theory["theory_summary"])
    reversal = {
        "conventional_belief": reversal_result.get("conventional_belief", ""),
        "reversal_logic": reversal_result.get("reversal_logic", ""),
        "supporting_points": reversal_result.get("supporting_points", []),
    }
    print("[Node 2] 痛点与反转:")
    print(f"  常规认知: {reversal['conventional_belief']}")
    print(f"  底层逻辑: {reversal['reversal_logic']}")
    if interactive:
        confirm = input("确认? (y/n，直接回车=确认): ").strip().lower()
        if confirm == "n":
            reversal["conventional_belief"] = input("请修改常规认知: ").strip() or reversal["conventional_belief"]
            reversal["reversal_logic"] = input("请修改底层逻辑: ").strip() or reversal["reversal_logic"]
    print()

    # Node 3: 强制工具提问 + 脚本生成
    demo_tool = "请用户补充具体工具"
    if interactive:
        demo_tool = input("【必答】你打算用什么具体的工具/软件/动作来演示? 一句话: ").strip()
    if not demo_tool:
        demo_tool = "请用户补充具体工具"

    from agents.director import generate_master_script, save_creation
    master_script = generate_master_script(
        sub_topic=sub_topic,
        theory=theory,
        reversal=reversal,
        demo_tool=demo_tool,
        style_prompt=style.get("system_prompt", ""),
        use_llm=use_llm,
    )
    print("[Node 3] 母版脚本已生成\n")

    # 保存到 L1（先保存，以便 Node 3.5 写入 titles）
    topic_slug = _slug(sub_topic)
    context = {
        "concept": concept,
        "sub_topic": sub_topic,
        "theory": theory,
        "reversal": reversal,
        "demo_tool": demo_tool,
        "style": args.style,
    }
    creation_dir = save_creation(topic_slug, context, master_script)
    print(f"已保存至: {creation_dir}\n")

    # Node 3.5: 标题撰写（三个毒辣公式）
    from agents.title_generator import generate_titles, save_titles
    titles_result = generate_titles(
        sub_topic=sub_topic,
        theory=theory,
        reversal=reversal,
        master_script=master_script,
        use_llm=use_llm,
    )
    selected_title = None
    if titles_result.get("titles"):
        print("[Node 3.5] 爆款标题候选（三个毒辣公式）:")
        for i, t in enumerate(titles_result["titles"], 1):
            print(f"  {i}. [{t.get('formula', '')}] {t.get('title', '')}")
        if interactive:
            choice = input("请选择标题序号 (1-{}，回车=用第1个): ".format(len(titles_result["titles"]))).strip() or "1"
        else:
            choice = "1"
        idx = int(choice) - 1 if choice.isdigit() else 0
        selected = titles_result["titles"][min(idx, len(titles_result["titles"]) - 1)]
        selected_title = selected.get("title", "")
        print(f"已选: {selected_title}\n")
    titles_result["selected_title"] = selected_title
    save_titles(creation_dir, titles_result)

    # Node 4: 多平台分发
    if not args.skip_platforms:
        from agents.matrix_distributor import run as matrix_run
        outputs_dir = creation_dir / "outputs"
        master_path = creation_dir / "master_script.md"
        matrix_result = matrix_run(
            master_path, outputs_dir,
            platforms=["video", "xhs", "blog"],
            style_id=args.style,
            use_llm=use_llm,
            selected_title=selected_title or "",
        )
        print("[Node 4] 多平台输出:")
        for k, v in matrix_result.items():
            if v and hasattr(v, "exists") and v.exists():
                print(f"  {k}: {v}")
    else:
        print("[Node 4] 已跳过（--skip-platforms）")

    print("\n完成。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
