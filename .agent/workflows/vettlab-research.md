---
description: VettLab Research Command (调用 TrendHunter 进行深度研究)
---

# `/vettlab-research`

此命令调用 `TrendHunter` Skill 对指定话题进行深度研究。

## 步骤
1.  **执行研究脚本**:
    ```bash
    python3 skills/vettlab-core/researcher.py --topic "{{topic}}"
    ```
2.  **确认输出**:
    检查 `skills/trend-hunter/data/brief_{{topic}}.json` 是否生成。

## 参数
*   `topic`: 研究主题 (例如 "standing desk")
