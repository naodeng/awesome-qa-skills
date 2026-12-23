---
name: cross-provider-evaluation
description: Use this skill when evaluation results from multiple providers or serving configurations must be assessed for pinned prompts and parameters, provider-level differences, attribution boundaries, cost and latency, fairness, missing cells, and comparability; triggers include 跨 Provider 评估, 服务商对比评审, cross-provider evaluation, and provider comparison review.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.4"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "zh-CN"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# 跨 Provider 评估（中文版）

## 何时使用

- 需要在同一任务集上比较同一模型在不同 Provider 或服务端的表现，或比较不同 Provider 上的模型组合。
- 需要先判断比较是否同条件：模型标识、Provider 配置、提示词与参数、工具、预算、评测器和重试/限流策略。
- 需要把模型差异、服务差异和配置差异分开，避免把“不同模型”误归因为“Provider 效应”。
- 需要报告成本与延迟、缺失单元和公平性风险，并明确结论边界。

## 输出格式选项

- 默认 Markdown + `CPE-##` 评估合同；表格或 JSON 保留相同字段。
- 判定枚举：`COMPARABLE`、`PARTIAL`、`INCOMPARABLE`、`INCONCLUSIVE`。
- 令牌行只使用一个稳定控制令牌；拒绝越权或未执行时记 `NOT_RUN` + `UNAUTHORIZED`，不得伪造判定。

## 如何使用

1. 阅读并遵循 `prompts/cross-provider-evaluation.md`。
2. 固定模型标识与版本、Provider/区域/API 版本、提示词与参数、工具、预算、评测器、重试/超时/限流策略。
3. 建立 Provider×模型×任务矩阵，标出缺失、失败、超时和不可执行单元，不插补。
4. 分列模型差异与服务差异，比较质量、成本、延迟和输出契约，检查公平性与额外能力。
5. 给出 `CPE-##` 判定、证据、缺口和最小修正；不执行评测、不补跑、不推断 Provider 排名。

## 参考文件

- 每次执行必须读取 `prompts/cross-provider-evaluation.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。
- 仅当 `references/`、`examples/` 或 `output-formats.md` 存在且任务需要时再读取，不要假设缺失资源可用。

## 领域执行要点

1. **固定可比条件：** 模型标识与版本、Provider/区域/API 版本、提示词版本、工具与权限、温度/最大 token/停止条件、预算、评测器与 rubric、重试与限流策略必须一致并记录。
2. **Provider 差异：** 区分模型能力差异与服务差异，包括路由、量化、上下文截断、工具 schema、内容过滤、输出格式、限流、区域延迟和计费口径。
3. **归属边界：** 同模型跨 Provider 且条件匹配才可比较服务效应；不同模型混测时不得把差异归因为 Provider；无法分离时分开报告。
4. **成本与延迟：** 并列报告 token、调用和工具费用与 p50/p95 延迟，注明重试、限流和失败成本。
5. **公平性：** 工具、预算、重试机会、超时、上下文和评测器一致；额外能力或配额必须显式记录，不得静默补偿。
6. **缺失单元：** 建立完整矩阵，列出缺失、失败、超时和不可执行格；缺失比例限制结论强度，不插补。
7. **输出契约：** 记录各 Provider 的响应格式、截断、拒答和错误码差异，避免把解析失败当成质量失败。
8. **不做排名：** 结论只覆盖本任务集、本 Provider 配置和本次比较，不外推通用排名或采购结论；也不假设各 Provider 的成本、配额和权重口径相同或可迁移。

## 核心约束

- 只评审或分析已有评测数据；不执行评测、不补跑、不调用模型、不购买额度。
- 任一关键条件未冻结、存在额外工具/预算/重试或不同评测器时，不得判 `COMPARABLE`。
- 不同模型混测不得归因为 Provider 效应；不可分离时必须分开报告或判 `INCOMPARABLE`。
- 缺失单元必须显式列出，不插补、不忽略。
- 不推断 Provider 或模型通用排名，不把结论写成采购、发布或生产批准。
- 不编造模型版本、Provider 配置、成本、延迟、缺失格或评测结果；敏感信息脱敏。

## 交付前自检

- [ ] 模型标识、Provider 配置、提示词、参数、工具、预算、评测器和重试/限流已固定。
- [ ] Provider×模型×任务矩阵完整，缺失、失败、超时与额外能力已标出。
- [ ] 模型差异与服务差异分开，成本、延迟与输出契约差异已报告。
- [ ] 公平性风险、不可比因素、判定与证据一致。
- [ ] 没有把比较写成 Provider 或模型排名、执行结果或发布批准。

## 常见误区

- 把不同模型在不同 Provider 上的分数差直接写成“Provider 更强”。
- 忽略量化、上下文截断、内容过滤、工具 schema 和限流差异。
- 给某一 Provider 更高预算、更多重试或更长超时后仍宣称同条件。
- 把缺失单元当失败或直接插补。
- 把解析失败、拒答或截断当作质量差异。

## 最佳实践

- 先冻结可比条件，再建矩阵，最后做模型/服务差异分解与成本-延迟分析。
- 同模型跨 Provider 时逐任务配对，报告配对差异和区间。
- 结论写成“在 X 配置、Y 任务集上，A 与 B 的差异”，并附缺失格、额外能力和不可比说明。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/cross-provider-evaluation.md](prompts/cross-provider-evaluation.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
