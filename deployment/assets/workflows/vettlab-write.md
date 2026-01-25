---
description: VettLab Write Command (调用 EditorialWriter 生成文章代码)
---

# `/vettlab-write`

此命令调用 `EditorialWriter` Skill 基于研究简报生成 TypeScript 代码。

## 前置条件
*   必须先运行 `/vettlab-research "{{topic}}"` 生成简报。

## 步骤
1.  **执行写作脚本**:
    ```bash
    python3 skills/vettlab-core/generator.py --brief_path "skills/trend-hunter/data/brief_{{topic | replace(' ', '_')}}.json" > "draft_{{topic | replace(' ', '_')}}.tsx"
    ```
2.  **移动文件 (可选)**:
    如果你想直接部署，可以运行:
    ```bash
    mkdir -p websites/furniture-mag/app/reviews/{{topic | replace(' ', '-') | lower}}
    mv "draft_{{topic | replace(' ', '_')}}.tsx" websites/furniture-mag/app/reviews/{{topic | replace(' ', '-') | lower}}/page.tsx
    ```

## 参数
*   `topic`: 写作主题 (必须与研究主题一致)
