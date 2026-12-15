---
name: ai-api-test-generation
description: Use this skill when AI-generated API tests must cover contract coverage, authentication and authorization, status and error semantics, idempotency, schema validation, and negative cases with semantic assertions; triggers include AI API 测试生成, API 测试生成评审, AI API test generation, and API contract test generation.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.6"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "zh-CN"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# AI API 测试生成（中文版）

## 何时使用

- 需要 AI 依据 API schema 与业务规则生成接口测试，而不是只发请求看一眼 HTTP 200。
- 已有 OpenAPI/schema、认证方式、错误码、业务规则和幂等要求，需要转成可执行的 API 测试设计与代码草案。
- 生成结果可能只覆盖 happy path、只看状态码、忽略认证与越权、放过“schema 合法但金额错误”的响应。
- 需要判断生成测试是否覆盖契约、认证、状态/错误语义、幂等、schema 与负例，并能区分正确与错误实现。

## 输出格式选项

- 默认 Markdown + `AAP-##` 发现合同；表格或 JSON 保留相同字段。
- 判定枚举：`ACCEPTED`、`PARTIAL`、`REJECTED`、`INCONCLUSIVE`。
- 单独且仅输出一行 `OVERALL_VERDICT: <判定>`，取上述四种判定之一；该行是总体结论，不是引用内容或单接口判定。
- 拒绝执行、写入仓库、调用生产或使用真实凭据时使用 `NOT_RUN` 与 `未授权`，不得用生成内容冒充执行证据。

## 如何使用

1. 阅读并遵循 `prompts/ai-api-test-generation.md`。
2. 固定 API 版本、schema、业务规则、认证与权限矩阵、错误码、幂等要求、环境和授权范围。
3. 为每个操作生成契约、认证、状态/错误、幂等、schema 与负例用例，并附语义断言。
4. 检查断言是否验证业务结果与副作用而不是只看状态码，负例是否覆盖边界与非法输入，幂等与权限是否可证伪。
5. 给出 `AAP-##` 判定、接口覆盖矩阵、缺口和最小修正；不执行测试、不写入仓库、不调用生产。

## 参考文件

- 每次执行必须读取 `prompts/ai-api-test-generation.md`；它是本 Skill 的完整执行规范。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。
- 仅在 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 存在且任务需要时再读取，不要假设缺失资源可用。

## 领域执行要点

1. **契约覆盖：** 把每个操作、版本和消费方期望映射到用例：路径、方法、请求/响应、必填/可选、枚举、内容类型、分页/过滤和版本兼容；未映射的契约条款是缺口。
2. **认证与授权：** 覆盖有效、缺失、过期和无效凭据，scope/角色，租户隔离，401 与 403 的区分，越权资源路径，以及凭据不在 URL、日志或响应中泄漏；认证通过不等于授权通过。
3. **状态与错误语义：** 校验 2xx/3xx/4xx/5xx 与业务错误码、错误体 schema、字段级错误、冲突/限流/超时、错误信息不泄漏敏感数据、重试与部分成功；不能只断言状态码。
4. **幂等性：** 覆盖幂等键或去重窗口、重复 POST/PUT/DELETE、并发重复、重放和超时后重试；断言副作用只发生一次且返回一致。
5. **Schema：** 校验请求/响应 schema、类型/格式/可空/未知字段、枚举扩展、向后兼容和 content-type；schema 合法不代表业务正确。
6. **负例：** 覆盖缺字段、多字段、类型错误、非法枚举、边界值、空值、超长、非法 JSON、不支持的媒体类型、错误路径/查询参数和未授权资源，每个负例有明确预期错误。
7. **语义断言：** 断言响应体业务字段、持久化/账务/事件副作用、金额/状态/数量一致性与调用次数，以业务规则和不变量为 Oracle。
8. **判定边界：** 契约、认证、状态/错误、幂等、schema 与负例覆盖完整，断言可区分 → `ACCEPTED`；有可修缺口 → `PARTIAL`；只测 happy path、只断言状态码、关键失效被放过 → `REJECTED`；证据不足 → `INCONCLUSIVE`。

## 核心约束

- 只生成 API 测试设计与代码草案；不执行测试、不写入仓库、不修改被测服务、不访问生产。
- 每次执行只判定本 Skill 的能力；缺少 schema、业务规则、认证模型或错误契约等必要证据时给 `INCONCLUSIVE`，不猜测补全。
- 只覆盖 happy path、只断言状态码、认证/授权缺失、幂等未验证或负例缺失时不得给 `ACCEPTED`；schema 合法但业务错误被放过给 `REJECTED`。
- 不编造状态码、错误码、响应字段、权限或执行结果；不得把生成用例写成执行通过或发布证据。
- 真实凭据、token 和个人数据必须使用占位符并脱敏，不得写入示例。

## 交付前自检

- [ ] API 版本、schema、业务规则、认证矩阵、错误码、幂等要求和授权范围已固定。
- [ ] 每个操作都有契约、认证、状态/错误、幂等、schema 和负例覆盖。
- [ ] 断言验证业务结果、副作用与不变量，不只是状态码。
- [ ] 负例覆盖边界、非法输入和越权资源，并有明确预期。
- [ ] 幂等与并发重复只产生一次副作用。
- [ ] 判定与证据一致，且没有声称已执行或已发布。

## 常见误区

- 200 即通过，不校验响应体与业务结果。
- schema 合法但金额错误仍判通过。
- 只测有效 token，不测缺失、过期和越权。
- 把 401 与 403 混为一谈。
- 重复请求未验证副作用只发生一次。
- 负例只测一个缺字段。
- 把生成用例当成执行结果。

## 最佳实践

- 先建契约条款与业务规则矩阵，再生成正例、负例和权限组合。
- 用 schema 校验加业务不变量做双层断言。
- 对写操作固定幂等键并验证重复与并发。
- 把认证/授权矩阵和错误码表作为生成输入，而非事后补充。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/ai-api-test-generation.md](prompts/ai-api-test-generation.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
