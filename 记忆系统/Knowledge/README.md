# 个人知识库 (Personal Knowledge Base)

这是你的可访问知识库。AI Agent 可以读取此目录下的所有文件来获取上下文。

## 目录结构

```
Knowledge/
├── README.md           # 本文件
├── frameworks/         # 决策框架与思维模型
│   ├── 4-quadrant.md   # 四象限精力分配框架
│   └── 5d-evaluation.md # 五维评估模型
├── standards/          # 评估标准与清单
│   └── purchase-checklist.md  # 购买决策清单
└── research/           # 研究与学习笔记
```

## 如何使用

1. **添加知识**: 在对应目录下创建 `.md` 文件
2. **Agent 访问**: 所有 Agent 会在需要时读取这些文件
3. **链接到 Todo**: 每个 Todo 可以关联知识库中的文件

## 与记忆系统的关系

| 层级 | 用途 |
|---|---|
| L0 状态层 | 当前会话上下文 |
| L1 情境层 | 近期事件与项目 |
| **Knowledge/** | **可复用的知识与框架** |
| L2 行为层 | 习惯与模式 |
| L3 认知层 | 思维模型 |
| L4 核心层 | 价值观与身份 |
