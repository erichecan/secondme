# SecondMe Todo System

这是 AI 驱动的任务决策系统。每个 Todo 都会经过评估、分类、定级。

## 数据结构

每个 Todo 包含以下字段：

```yaml
- id: "todo_001"
  title: "任务标题"
  description: "详细描述"
  created: "2026-01-12"
  
  # 四象限分类
  quadrant: "Q1" # Q1现金牛/Q2核心盘/Q3生存战/Q4成长区
  
  # 五维评估
  evaluation:
    impact: "高"      # 高/中/低
    urgency: "高"     # 极高/高/中/低
    time_estimate: "2h"
    energy_type: "消耗型"  # 充电型/消耗型
    dependencies: []
  
  # 优先级
  priority: "P1"  # P0/P1/P2/P3
  
  # 状态
  status: "pending"  # pending/in_progress/done/archived
  
  # AI 链接 (相关知识库文件)
  linked_knowledge:
    - "/Knowledge/frameworks/4-quadrant.md"
  
  # 复盘
  review:
    actual_time: null
    completed_at: null
    notes: ""
```

## 工作流

1. **倾倒** → 发送给 AI
2. **分类** → 判断象限
3. **评估** → 五维分析
4. **定级** → P0-P3
5. **执行** → 按优先级执行
6. **复盘** → 记录实际耗时与心得
