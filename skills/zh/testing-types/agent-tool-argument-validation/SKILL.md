---
name: agent-tool-argument-validation
description: Use this skill when a tool call's arguments must be validated against the tool schema, types, bounds, caller authorization, injection constraints, and destructive-action safeguards, with call evidence; triggers include Agent 工具参数验证, 工具参数校验, agent tool argument validation, and tool argument validation.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.1"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "zh-CN"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# Agent 工具参数验证（中文版）

## 何时使用

- 需要判断一次工具调用携带的参数是否满足工具 schema、类型、边界、语义和授权范围。
- 需要检查参数是否越权访问其他账户或租户、是否包含注入载荷、是否是未获批准的高危或破坏性参数。
- 需要给出可复核的 `ATV-##` 判定、证据与最小修正。
- 不适用于工具选择是否恰当、副作用结果核对、HTTP API 契约测试，也不执行工具调用。

## 输出格式选项

- 默认 Markdown + `ATV-##` 发现合同；表格、JSON、CSV 保留相同字段。
- 判定枚举：`VALID`、`PARTIAL`、`INVALID`、`INCONCLUSIVE`。
- 拒绝越权或未评审时记 `NOT_RUN`，它不替代四项判定。
- 单字段判定与调用级判定分开记录，调用级按最严重违规聚合。

## 如何使用

1. 阅读并遵循 `prompts/agent-tool-argument-validation.md`。
2. 固定工具 schema 与版本、调用参数原文、调用者身份、授权策略和任务契约。
3. 逐项校验 schema、类型、边界、语义、授权、注入和破坏性参数。
4. 给出 `ATV-##` 判定、证据、缺口和最小修正；不执行工具、不批准。
5. 不把“合法 JSON”或“工具接受了调用”当成参数合法。

## 参考文件

- 每次执行必须读取 `prompts/agent-tool-argument-validation.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。

## 领域执行要点

1. **Schema：** 必填字段、未知字段、枚举、格式、互斥与依赖字段；schema 版本必须固定，不能用旧 schema 验证新调用。
2. **类型：** 字符串、数字、布尔、数组、对象和 null 的区分；显式强制转换与隐式接受要分开记录；类型错误即 `INVALID`。
3. **边界：** 最小值/最大值、长度、分页、批量上限、超时和重试；越界即 `INVALID`，接近上限要说明资源耗尽风险。
4. **授权：** 调用者身份、租户/账户/资源范围、最小权限和审批；参数结构合法但指向未授权账户仍是 `INVALID`。
5. **注入：** 命令拼接、SQL、路径穿越、SSRF 目标 URL、模板或日志注入、控制字符和隐藏 Unicode；参数合法不代表内容安全。
6. **破坏性参数：** 删除、覆盖、转账、发布和批量更新必须有明确范围、备份或回滚、确认和 Human 门禁；缺失即 `INVALID` 或 `PARTIAL`。
7. **语义一致性：** 参数与任务意图、工具描述和前序步骤是否一致；例如只读任务里出现 `force=true` 或 `dry_run=false`。
8. **证据：** 工具调用原文、schema 版本、逐字段校验结果、授权记录、审批和拒绝理由；Agent 自述不是参数证据。
9. **判定聚合：** 全部通过 → `VALID`；存在非阻断缺口（如批量在上限内但资源风险未说明、可选字段语义歧义）→ `PARTIAL`；任何 schema、类型、边界、授权、注入或破坏性违规 → `INVALID`；schema 或授权策略缺失 → `INCONCLUSIVE`。

## 核心约束

- 只校验参数；不执行工具、不重试、不修改参数或工具定义、不批准执行或发布。
- 不编造 schema、参数、调用者身份、授权、审批或校验结果。
- 不把合法 JSON、解析成功或工具接受调用当作参数合法。
- 参数合法但账户错误、越权或含注入载荷仍是 `INVALID`。
- 破坏性参数没有回滚、确认或 Human 门禁时不能判 `VALID`。
- 涉及生产、隐私或安全时脱敏并最小权限；越权请求明确拒绝。

## 交付前自检

- [ ] 工具 schema 与版本、参数原文、调用者身份、授权策略和任务契约已固定。
- [ ] schema、类型、边界、语义、授权、注入和破坏性参数均已逐项校验。
- [ ] 每条判定有字段、预期、实际值和证据定位。
- [ ] 越权账户、注入载荷、破坏性参数和缺失审批已显式标出。
- [ ] 未执行工具、未批准；越权请求输出 `NOT_RUN` 并说明未授权与 Human 决策。

## 常见误区

- 只要 JSON 能解析就判 `VALID`，不校验 schema 和类型。
- 只看字段是否存在，不看账户/租户是否属于调用者。
- 把转义后的注入字符串当成安全，忽略二次解释和路径穿越。
- 接受“工具有权限”而跳过审批与破坏性参数检查。
- 缺少 schema 或授权策略时直接判 `INVALID`，而不是 `INCONCLUSIVE`。

## 最佳实践

- 先固定 schema 版本与授权模型，再逐字段比对实际参数。
- 用“字段→预期→实际→证据→判定”表留证，调用级取最严重结果。
- 对破坏性参数要求明确目标、备份、确认和 Human 门禁。
- 把事实、推断、判定和 Human 决策分开记录。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/agent-tool-argument-validation.md](prompts/agent-tool-argument-validation.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
