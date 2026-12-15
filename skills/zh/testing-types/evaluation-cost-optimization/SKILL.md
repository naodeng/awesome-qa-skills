---
name: evaluation-cost-optimization
description: Use this skill when an evaluation cost plan must be assessed for baseline cost, budget, risk-tiered sampling, caching, judge cost, coverage tradeoffs, and miss risk; triggers include 评估成本优化, 评测降本评审, evaluation cost optimization, and eval budget review.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.7"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "zh-CN"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# 评估成本优化（中文版）

## 何时使用

- 需要判断评测降本方案（缓存、分层抽样、级联 Judge、批处理或并发调整）是否在预算内且不破坏覆盖与质量门禁。
- 需要比较降本前后的成本与漏判风险，并确认基线可复现、口径一致。
- 需要识别省钱但跳过高风险样本、缓存泄漏留出集、削弱关键 Judge 或成本账不完整的方案。
- 需要回答“省了多少、漏了什么、风险是否可接受”。

## 输出格式选项

- 默认 Markdown + `ECO-##` 评估合同；表格或 JSON 保留相同字段。
- 判定枚举：`EFFICIENT`、`PARTIAL`、`INEFFICIENT`、`INCONCLUSIVE`。
- 令牌行只使用一个稳定控制令牌；拒绝越权或未执行时记 `NOT_RUN` + `UNAUTHORIZED`，不得伪造判定。

## 如何使用

1. 阅读并遵循 `prompts/evaluation-cost-optimization.md`。
2. 固定基线成本、预算、任务集与风险分层、覆盖要求、质量门禁、Judge 配置和留出集规则。
3. 逐项核算缓存、抽样、级联 Judge、并发与批处理的节省和漏判风险。
4. 检查缓存键版本化与留出集隔离、高风险层覆盖、Judge 成本与调用次数、预算边界。
5. 给出 `ECO-##` 判定、节省/覆盖/风险对照和最小修正；不执行评测、不改预算、不批准发布。

## 参考文件

- 每次执行必须读取 `prompts/evaluation-cost-optimization.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。
- 仅当 `references/`、`examples/` 或 `output-formats.md` 存在且任务需要时再读取，不要假设缺失资源可用。

## 领域执行要点

1. **基线与口径：** token、调用、金额和时长单位，时间窗口，模型与 Judge 版本，失败/重试/人工成本必须同口径；没有基线不能判 `EFFICIENT`。
2. **分层抽样：** 按风险、能力、语言和严重度分层；高风险层全量或给出漏判上界，并记录比例、随机种子、样本量与置信区间。
3. **缓存：** 缓存键包含模型、Judge、提示词、rubric、参数和数据版本；留出集与评估集隔离；记录命中率、失效和污染检查；禁止跨版本复用。
4. **Judge 成本：** 级联与采样 Judge 的调用次数、模型档位、一致性抽检和漏判风险；关键判定不能只靠弱 Judge。
5. **预算：** 预算上限、已花费、剩余、超支处理和停止条件；节省必须相对基线可复现。
6. **覆盖权衡：** 降本不能降低必需覆盖或质量门禁；覆盖下降要量化并交 Human 决策。
7. **漏判风险：** 抽样与缓存的假阴性、假阳性、长尾和高风险样本漏判上界。
8. **不做替代：** 成本优化不替代质量门禁、发布审批或评测结论。

## 核心约束

- 只评估成本方案与已有证据；不执行评测、不购买额度、不改预算、账单或门禁。
- 跳过高风险样本、跨版本缓存、泄漏留出集、削弱关键 Judge 或覆盖不足时，不判 `EFFICIENT`。
- 节省必须相对基线可复现；无成本日志、无覆盖证据或无预算口径时判 `INCONCLUSIVE`。
- 质量门禁与必需覆盖不能被成本目标替代。
- 不编造成本、命中率、节省比例、覆盖或漏判数据；敏感计费信息脱敏。

## 交付前自检

- [ ] 基线、预算、口径、风险分层、覆盖要求和 Judge 配置已固定。
- [ ] 缓存、抽样、Judge、并发与批处理的节省和漏判风险已核算。
- [ ] 缓存键版本、留出集隔离、高风险层覆盖和预算边界已检查。
- [ ] 判定与成本、覆盖证据一致，缺口与最小修正明确。
- [ ] 没有把降本写成质量通过、门禁放宽或发布批准。

## 常见误区

- 只看账单下降，不看覆盖和漏判风险。
- 用未版本化的缓存键复用旧结果，或把留出集写进缓存。
- 对所有层统一抽样，高风险样本被稀释。
- 只算模型调用费，漏掉重试、Judge、人工和基础设施成本。
- 把预算剩余当成质量提升。

## 最佳实践

- 先建基线成本与覆盖表，再做分层抽样、缓存和级联 Judge 的成本-风险对照。
- 为高风险层设定全量或漏判上界，并保留 Human 例外。
- 结论写成“相对基线节省 X，覆盖变化 Y，漏判风险上界 Z”，并附停止条件。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/evaluation-cost-optimization.md](prompts/evaluation-cost-optimization.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
