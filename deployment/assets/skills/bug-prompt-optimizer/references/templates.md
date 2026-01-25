# Bug Prompt Templates

## Template: Senior Evidence-Driven Engineer

```markdown
你是一名资深全栈工程师（{{tech_stack}}）。我遇到{{issue_type}}的问题，需要你按“证据驱动”的方式找出根因并给出可落地的修复方案（含代码改动点、配置改动点、验证步骤），直到彻底解决。

## 现象
Request:
{{request_details}}

Errors:
{{error_logs}}

## 目标
1) 明确 {{error_source_suspects}} 来自哪里。
2) 找到根因（例如 {{likely_root_cause_hint}}）。
3) 输出最终修复：保证系统稳定，并给出回归验证清单。

## 你必须按以下步骤进行（不要跳步）
### Step A: 还原真实路径/状态逻辑
- 搜索关键字：{{search_keywords}}。
- 解释逻辑矛盾点。
- 给出代码片段。

### Step B: 确认后端/环境真实定义
- 查看 {{backend_files}}。
- 明确正确路径/类型。

### Step C: 检查中间层/配置
- 检查 {{config_files}}。

### Step D: 设计并落地修复
1) 统一规范。
2) 具体代码修复。
3) 验证步骤（curl, 浏览器截图等）。

## 你需要我补充的信息
- {{missing_info_list}}
```
