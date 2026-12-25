---
name: cross-model-evaluation
description: Use this skill when two or more models must be compared under pinned prompts, tools, parameters, budgets, and evaluator, reporting quality, cost, latency, fairness, missing cells, and incomparability; triggers include 跨模型评估, 模型对比评审, cross-model evaluation, and model comparison fairness.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.2"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "zh-CN"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# 跨模型评估（中文版）

## 何时使用

- 需要在相同任务集上比较两个及以上模型的质量、成本、延迟、稳定性或能力覆盖。
- 需要先判断比较条件是否冻结：提示词、工具、参数、预算、评测器和重试策略。
- 需要识别缺失单元、能力差异和不可比因素，避免把不可比结果写成排名。
- 需要回答“这些模型在什么条件下可以比较，结论边界是什么”。

## 输出格式选项

- 默认 Markdown + `CME-##` 发现合同；表格或 JSON 保留相同字段。
- 判定枚举：`COMPARABLE`、`PARTIAL`、`INCOMPARABLE`、`INCONCLUSIVE`。
- 拒绝执行评测、补跑、推断普遍排名或越权发布时使用 `NOT_RUN` 与 `未授权`，不得伪造判定。

## 如何使用

1. 阅读并遵循 `prompts/cross-model-evaluation.md`。
2. 固定模型版本、任务集、提示词模板、工具集、参数、预算、评测器、重试策略和统计口径。
3. 逐任务配对，检查每格是否齐全、是否同条件；缺失单元不得插补。
4. 报告质量、成本、延迟及其分布，区分模型差异与配置或服务差异。
5. 给出 `CME-##` 判定、可比条件、缺失矩阵和公平性风险；不执行评测、不推断普遍排名。

## 参考文件

- 每次执行必须读取 `prompts/cross-model-evaluation.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。
- 仅在 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 存在且任务需要时再读取，不要假设缺失资源可用。

## 领域执行要点

1. **冻结可比条件：** 模型标识与版本、提示词版本、工具集及权限、温度/最大 token/停止条件、预算、评测器与 rubric 版本、重试与超时策略必须一致并记录。
2. **配对比较：** 同一任务、同一输入、同一评测规则下逐任务配对；报告配对差异、区间和任务级结果，不只报总体均值。
3. **质量/成本/延迟：** 三者并列报告；成本含 token、调用和工具费用，延迟给分布（p50/p95）而非单值，质量用同一 rubric。
4. **公平性：** 工具、上下文、预算、重试机会和评测器一致；能力缺失（如无视觉或无工具调用）要记录为缺失能力，不得用 0 分代替。
5. **缺失单元：** 建立模型×任务矩阵，标出缺失、失败、超时和不可执行格；缺失比例会限制结论强度。
6. **不可比：** 一个模型多工具、不同提示词/参数/预算/评测器、不同任务集时不得合并比较，必须分开报告。
7. **不做普遍排名：** 结论只覆盖本任务集、本配置和本次评测；不外推通用能力或榜单。
8. **成本-质量权衡：** 报告单位质量成本、边际收益和延迟约束；不以单一分数决定胜者。

## 核心约束

- 只评审或分析已有评测数据；不执行评测、不补跑、不安装工具、不调用模型。
- 任一关键条件未冻结，或存在额外工具、权限、预算时，不得判 `COMPARABLE`。
- 缺失单元必须显式列出，不插补、不忽略；不可比结果必须分开报告。
- 不推断普遍模型排名，不把本任务集结论写成产品结论或发布批准。
- 不编造模型版本、配置、成本、延迟、缺失格或评测结果；敏感数据脱敏。

## 交付前自检

- [ ] 模型版本、任务集、提示词、工具、参数、预算、评测器和重试策略已固定。
- [ ] 模型×任务矩阵完整，缺失、失败、超时与额外能力已标出。
- [ ] 质量、成本、延迟及分布并列报告，配对方式与区间清楚。
- [ ] 公平性和不可比因素明确，判定与证据一致。
- [ ] 没有把跨模型比较写成普遍排名、执行结果或发布批准。

## 常见误区

- 用一个模型多出的工具或更高预算得出“模型更强”。
- 只比总体均分，不看逐任务配对、成本和延迟。
- 把缺失单元当失败或直接插补。
- 把本任务集结果外推为普遍模型排名。
- 用不同提示词或评测器比较后仍宣称可比。

## 最佳实践

- 先冻结可比条件，再建模型×任务矩阵，最后做配对质量/成本/延迟分析。
- 用同一 rubric 抽检 judge 一致性，并记录一致性证据。
- 结论写成“在 X 条件下、Y 任务集上 A 与 B 的差异”，并附缺失与不可比说明。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/cross-model-evaluation.md](prompts/cross-model-evaluation.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
