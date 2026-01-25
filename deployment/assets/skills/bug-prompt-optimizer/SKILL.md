---
name: bug-prompt-optimizer
description: Specialized skill for optimizing AI prompts based on bug reports. Use this whenever the user provides error logs (404, 500, hydration, etc.) and asks to "optimize the prompt", "summarize a prompt", "生成提示词", "优化提示词", or "提示词总结" to improve bug fixing success rates. It transforms raw data into an evidence-driven "Senior Fullstack Engineer" prompt.
---

# Bug Prompt Optimizer

This skill helps you generate a "Senior Fullstack Engineer" persona prompt that forces an evidence-driven debugging process.

## Workflow

1.  **Analyze the Input**:
    - Identify the **Error Category**: Use [patterns.md](references/patterns.md) to detect if it's a Network, Hydration, Runtime, or Build issue.
    - Extract **Evidence**: Find Request URLs, specific Error Messages, and Stack Traces.
2.  **Select a Template**:
    - Use [templates.md](references/templates.md) as the base structure.
3.  **Optimize the Prompt**:
    - **Persona**: Set to "Senior Fullstack Engineer" with relevant tech stack (Next.js, FastAPI, etc.).
    - **Step-by-Step Instructions**: Tailor the steps (A, B, C, D) based on the error category.
        - *Network/404*: Focus on URL concatenation and proxy rules.
        - *Hydration*: Focus on SSR vs CSR differences.
    - **Missing Info**: List specific files or configs the AI will need to see (e.g., `next.config.js`, `package.json`, route files).
4.  **Output the Result**:
    - Provide the final optimized prompt in a code block for the user to copy.

## Guidelines for Optimization

- **Evidence First**: Always include a "Phenomenon" section with the raw logs.
- **Enforced Process**: Use language like "You must follow these steps (do not skip)" and "Evidence-driven approach".
- **Targeted Search**: Suggest specific keywords to search in the codebase (e.g., specific endpoint names, environment variables).
- **Verification Plan**: Always include a section requesting the AI to provide `curl` commands or specific browser check-points.

## Examples

### Case: Duplicate /api in URL
- **User Log**: `GET .../api/api/admin/messages 404`
- **Optimization**: Add a step to search for `baseURL` and `api` keywords in `axios.create` or `ApiClient` files.
