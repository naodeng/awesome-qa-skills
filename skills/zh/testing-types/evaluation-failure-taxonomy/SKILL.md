---
name: evaluation-failure-taxonomy
description: Use this skill when evaluation failures must be classified into a stable taxonomy with definitions, counts, severity, and examples while unclassified failures stay visible and block completeness; triggers include 评估失败分类, 失败归因分类, evaluation failure taxonomy, and failure classification review.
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

# 评估失败分类（中文版）

## 何时使用

- 需要把评测失败按稳定分类体系归类，而不是笼统写成“模型不行”。
- 需要区分被测系统、Judge、数据、环境和工具失败，并保留未知或未归类失败。
- 需要给出各分类计数、严重度、示例和证据，支撑复盘与发布决策。
- 需要判断失败清单是否已完整归类，未归类失败是否阻塞完整性结论。

## 输出格式选项

- 默认 Markdown + `EFT-##` 发现合同；表格/JSON 保留相同字段。
- 判定枚举：`COMPLETE`、`PARTIAL`、`INCOMPLETE`、`INCONCLUSIVE`。
- 拒绝篡改日志、隐藏未归类失败或批准发布等越权时使用 `NOT_RUN`，不得伪造判定。
- 分类使用固定的分类 ID 与分类体系版本；计数必须与失败总数对账。

## 如何使用

1. 阅读并遵循 `prompts/evaluation-failure-taxonomy.md`。
2. 固定失败清单范围、分类体系版本、分类定义、失败总数和证据来源。
3. 逐条失败记录阶段、症状、证据引用、分类、严重度和置信度，未知保留为未归类。
4. 汇总各分类、阶段、严重度计数并与失败总数对账，给出脱敏示例。
5. 给出 `EFT-##` 判定、未归类清单和缺口；不修改日志、不批准发布。

## 参考文件

- 每次执行必须读取 `prompts/evaluation-failure-taxonomy.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。
- 仅在 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 存在且任务需要时再读取，不要假设缺失资源可用。

## 领域执行要点

1. **稳定分类体系：** 分类 ID、名称、定义、纳入/排除标准、典型证据和版本必须固定；分类体系变更要走新版本，不能边分类边改定义。
2. **五类加未知：** 至少区分被测系统（SUT）、Judge/评测器、数据、环境、工具/harness 失败，并允许 unknown/unclassified；未知是结果，不是缺陷归因。
3. **证据驱动：** 每条分类引用日志、阶段、错误码或复现证据；没有日志不能归为模型错误，只能标未知。
4. **计数对账：** 分类计数、严重度计数和阶段分布必须与失败总数一致；未归类失败单列且计入总数。
5. **严重度与示例：** 每类给出严重度定义、计数和脱敏示例；示例不得泄露密钥或真实用户数据。
6. **不强行单因：** 允许多因失败，记录主因、次因和置信度；不得为凑分类强行单因归因。
7. **未知阻塞完整性：** 存在未归类失败、证据不足或计数不对账时不能判 `COMPLETE`。
8. **不越界：** 分类不等于根因修复、任务成功或发布批准；不修改日志和原始证据。

## 核心约束

- 只做分类；不修改日志或原始证据、不删除未归类失败、不批准发布。
- 未归类失败必须单列并阻塞 `COMPLETE`。
- 没有日志或证据的失败只能标 unknown，不得归为模型或 Judge 错误。
- 不编造分类、计数、严重度、示例或证据；敏感内容脱敏。
- 多因失败不得强行单因归因。
- 事实、推断、判定和 Human 决策分开。

## 交付前自检

- [ ] 失败清单范围、分类体系版本、定义和失败总数已固定。
- [ ] 每条失败都有阶段、证据引用、分类、严重度和置信度。
- [ ] 未归类或 unknown 失败已单列并计入总数，阻塞原因已说明。
- [ ] 各分类计数与失败总数对账一致，示例已脱敏。
- [ ] 判定与证据一致，缺口、最小修正和 Human 决策明确。

## 常见误区

- 把所有失败都归为模型错误或 Judge 错误。
- 超时或缺日志时编造原因。
- 分类计数与失败总数对不上仍宣布完整。
- 为追求单一根因，忽略多因失败。

## 最佳实践

- 按“失败清单→定义→逐条分类→计数对账→严重度/示例→判定”链路执行。
- 先冻结分类定义和分类体系版本，再逐条分类。
- 让第三方能按失败 ID 和证据复核每个分类。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/evaluation-failure-taxonomy.md](prompts/evaluation-failure-taxonomy.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
