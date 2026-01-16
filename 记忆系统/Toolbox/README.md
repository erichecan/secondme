# 工具箱 (Toolbox)

脚本、快捷指令、软件项目。目标：20+ 工具。

---

## 工具分类

### 1. Python 脚本 (Scripts)
自动化任务和数据处理。

### 2. 快捷指令 (Shortcuts)
macOS 快捷指令和 Shell 别名。

### 3. 软件项目 (Projects)
独立的软件产品和工具。

---

## 当前工具清单

### Python 脚本

| ID | 工具名称 | 路径 | 功能 |
|---|---|---|---|
| T001 | daily_briefing.py | personal-assistant-agent/scripts/ | 生成早间日报 |
| T002 | evening_reflection.py | personal-assistant-agent/scripts/ | 生成晚间反思 |
| T003 | gap_detector.py | knowledge-manager-agent/scripts/ | 知识缺口检测 |
| T004 | task_prioritizer.py | project-manager-agent/scripts/ | 任务优先级排序 |
| T005 | evaluate_task.py | todo-manager-agent/scripts/ | 任务评估 |
| T006 | orchestrator.py | orchestrator-agent/scripts/ | Agent 协调器 |

### macOS 自动化

| ID | 工具名称 | 路径 | 触发条件 |
|---|---|---|---|
| M001 | com.secondme.orchestrator.plist | LaunchAgents/ | 每天 7:00 AM |
| M002 | com.secondme.evening-reflection.plist | LaunchAgents/ | 每天 10:00 PM |

### Shell 别名 (推荐添加到 ~/.zshrc)

```bash
# SecondMe 快捷命令
alias sm-briefing='python3 ~/Desktop/secondme/skills/personal-assistant-agent/scripts/daily_briefing.py --memory-path ~/Desktop/secondme/记忆系统'
alias sm-reflect='python3 ~/Desktop/secondme/skills/personal-assistant-agent/scripts/evening_reflection.py'
alias sm-todo='python3 ~/Desktop/secondme/skills/todo-manager-agent/scripts/evaluate_task.py'
alias sm-gaps='python3 ~/Desktop/secondme/skills/knowledge-manager-agent/scripts/gap_detector.py --memory-path ~/Desktop/secondme/记忆系统'
```

### 外部工具集成

| ID | 工具名称 | 用途 | 状态 |
|---|---|---|---|
| E001 | Apify | 数据采集 | 待集成 |
| E002 | ComfyUI | AI 视频生成 | 学习中 |
| E003 | Cursor | AI 编程 | 活跃使用 |
| E004 | Google Calendar API | 日历读写 | 已集成 |
| E005 | Gmail API | 邮件读写 | 已集成 |

---

## 如何添加新工具

1. 确定工具类型
2. 创建脚本或配置
3. 添加到此清单
4. 在 Skills 中创建对应引用
