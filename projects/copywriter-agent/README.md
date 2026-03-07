# Copywriter Agent - 爆款内容创作 Agent

将顶级创作者（如 AI 学习博主）的爆款公式逆向工程为一条标准化、Human-in-the-loop 的内容创作流水线。

## 特性

- **理论盲盒 + 人类选择**：Human-in-the-loop，防止 AI 选错理论
- **五节点流水线**：风格校准 → 理论锚定 → 痛点反转 → 脚本生成 → 多平台分发
- **独立记忆系统**：自包含的 L0-L3 分层存储，不依赖 SecondMe 记忆系统
- **爆款数据库**：私有知识库检索，替代实时搜索

## 环境配置

```bash
cp .env.example .env
# 编辑 .env，设置 GEMINI_API_KEY 或 OPENAI_API_KEY
pip install -r requirements.txt
```

## 使用方式

```bash
# 交互式完整流程（推荐）
python3 run.py "普通人如何做个人IP"

# 非交互模式（使用默认选择，适合自动化）
python3 run.py "概念" --non-interactive

# 跳过 LLM（输出占位，用于测试）
python3 run.py "概念" --no-llm

# 不生成多平台输出
python3 run.py "概念" --skip-platforms
```

## Cursor / Claude Code

在 Cursor 中可通过 `/viral-content 普通人如何做个人IP` 触发（需配置 `.cursor/skills/viral-content/`）。

## 目录结构

```
copywriter-agent/
├── run.py            # 主入口
├── memory/           # 独立记忆系统 (L0-L3, styles)
├── data/             # 爆款数据库 (viral_content.json, theory_sources)
├── workflows/        # 工作流 YAML
├── agents/           # Node 0-4 实现
└── docs/             # 设计文档
```

## 参考

- 设计文档：`docs/design.md`
- 记忆系统说明：`memory/README.yaml`
