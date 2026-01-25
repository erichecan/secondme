---
description: VettLab Publish Command (调用 Webmaster 发布文章)
---

# `/vettlab-publish`

此命令调用 `Publisher` Skill 将通过 QA 的文章正式部署上线。

## 步骤
1.  **创建目录**:
    ```bash
    python3 skills/vettlab-core/publisher.py --file "{{file}}" --slug "{{slug}}"
    ```

## 参数
*   `file`: 草稿文件路径
*   `slug`: URL 路径名 (如 "standing-desk")
