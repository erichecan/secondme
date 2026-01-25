---
description: VettLab Auto Command (一键自动化生产全流程)
---

# `/vettlab-auto`

此命令启动 `TopicOrchestrator`，全自动执行从选题到发布的完整流程。

## 步骤
1.  **启动流水线**:
    ```bash
    echo "正在启动全自动流水线 (VettLab Orchestrator)..."
    python3 skills/vettlab-core/orchestrator.py --topic "{{topic}}"
    ```

## 参数
*   `topic`: 目标关键词
