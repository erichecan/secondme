# 共享知识库 (Shared Knowledge Base)

跨 AI 工具的经验传承。让 Claude、Cursor、Manus、其他 AI 都能访问同一套知识。

---

## 设计理念

> **一次学习，处处可用**

当你在 Claude 中建立了某个知识点，其他 AI 工具也应该能访问到。

---

## 共享结构

```
SharedKnowledge/
├── context/           # 身份与上下文
│   ├── identity.md    # "我是谁" - 供所有 AI 加载
│   └── current_focus.md  # 当前焦点
├── preferences/       # 偏好设置
│   ├── communication.md  # 沟通风格
│   └── tools.md       # 工具偏好
├── insights/          # 跨工具洞察
│   └── from_manus/    # 从 Manus 学到的
└── exports/           # 可导出到其他 AI 的格式
```

---

## 身份文件 (给所有 AI 读取)

### identity.md

```markdown
# 我是谁

**核心身份**: Growth Partner (成长合伙人)
**核心价值观**: 财富生成 → 家庭优先 → 主权自由

## 核心目标 (2026)
- Wealth: 1000w/4年 (Phase 1: 产品+技术合伙人)
- Family: 修复夫妻关系，高质量陪伴
- Education: 大女儿通过高尔夫进入常青藤

## 思维模型
- 四象限精力分配 (Q1现金牛/Q2核心盘/Q3生存战/Q4成长区)
- 五维任务评估 (影响力/紧迫性/时间/精力/依赖)
- 优先级矩阵 (P0-P3)

## 如何与我合作
- 我偏好结构化输出
- 我希望 AI 主动思考，不只是被动执行
- 我在建设一个 Digital Twin 系统
```

---

## 从其他 AI 学到的

### 从 Manus 学到的 (2026-01-11)

1. **3阶段财富路线图**
   - Phase 1: 产品+技术合伙人 (诊断钩子模型)
   - Phase 2: AI 预约 SaaS
   - Phase 3: 内容引擎

2. **核心策略**
   - 认知套利
   - 90天循环
   - 复利效应

---

## 如何同步到其他 AI

### Cursor
在项目根目录放 `.cursorrules` 文件，内容引用 `SharedKnowledge/context/identity.md`

### Claude (Anthropic Console)
创建 Project Knowledge，导入 identity.md

### Manus / 其他
直接在对话开始时粘贴 identity.md 内容
