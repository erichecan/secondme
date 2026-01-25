---
description: VettLab QA Command (调用质量总监审核文章)
---

# `/vettlab-qa`

此命令调用 `ContentQA` Skill 对生成的 Draft 代码进行质量审查。

## 步骤
1.  **执行审查脚本**:
    ```bash
    python3 skills/vettlab-core/qa_officer.py --file "{{file}}"
    ```

## 参数
*   `file`: 草稿文件路径 (如 "draft_standing_desk.tsx")
