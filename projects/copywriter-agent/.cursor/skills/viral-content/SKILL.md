---
name: viral-content
description: 爆款内容创作 Agent。从概念输入到多平台脚本输出，Human-in-the-loop。Use when user wants to create viral content, 爆款文案, 小红书/视频/博客脚本, or mentions 高认知精英风.
---

# 爆款内容创作 Agent

将顶级创作者的爆款公式逆向工程为标准化流水线。

## 快速开始

```
/viral-content 普通人如何做个人IP
```

或直接说：「帮我写一篇关于 XXX 的爆款文案」

## 工作流

1. **风格校准** - 加载 elite-cognitive 等风格
2. **理论锚定** - 概念扩展 → 用户选子方向 → 检索理论 → 用户选理论
3. **痛点反转** - 从爆款库检索 → 生成常规 vs 反转逻辑 → 用户确认
4. **脚本生成** - 强制问演示工具 → 生成母版脚本 → 用户审阅
5. **标题撰写** - 三个毒辣公式（反常识/断言式/状态搞钱）→ 用户选择
6. **多平台分发** - 视频分镜 / 小红书 / 博客

## 项目路径

`projects/copywriter-agent/`

## 记忆系统

- L0: 当前会话 `memory/L0_session/current.yaml`
- L1: 创作记录 `memory/L1_creations/YYYY-MM-DD_topic/`
- L2: 用户偏好 `memory/L2_preferences/`
- L3: 知识库 `memory/L3_knowledge/theories/`, `viral_templates/`
- 风格: `memory/styles/elite-cognitive/`
