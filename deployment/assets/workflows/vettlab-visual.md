---
description: VettLab Visual Command (调用视觉总监搜寻图片)
---

# `/vettlab-visual`

此命令调用 `VisualDirector` Skill 为文章搜寻高质量配图。

## 步骤
1.  **执行搜图脚本**:
    ```bash
    python3 skills/vettlab-core/visual_director.py --topic "{{topic}}"
    ```

## 参数
*   `topic`: 产品关键词
