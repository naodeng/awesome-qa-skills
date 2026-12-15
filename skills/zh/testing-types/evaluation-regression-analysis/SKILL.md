---
name: evaluation-regression-analysis
description: Use this skill when a candidate evaluation run must be compared with an approved baseline on matched samples to report metric deltas, stratified regressions, noise, significance, and release impact; triggers include 评估回归分析, 基线回归对比, evaluation regression analysis, and baseline regression comparison.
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

# 评估回归分析（中文版）

## 何时使用

- 需要判断候选评测结果相对已批准基线是否发生回归，而不是只看总体分数。
- 需要配对比较逐样本结果，报告退化、改善、缺失样本与分层风险。
- 数据、模型、配置或评测器版本可能变化，需要先判定可比性再比较。
- 需要把回归证据、噪声与显著性、发布影响分开呈现并交给 Human 决策。

## 输出格式选项

- 默认 Markdown + `EGA-##` 发现合同；表格/JSON 保留相同字段。
- 判定枚举：`NO_REGRESSION`、`PARTIAL`、`REGRESSION`、`INCONCLUSIVE`。
- 拒绝重跑评测、覆盖基线或批准发布等越权时使用 `NOT_RUN`，不得伪造判定。
- 每个指标增量写明指标名、方向、基线值、候选值、绝对/相对增量、分层、样本量与输入版本。

## 如何使用

1. 阅读并遵循 `prompts/evaluation-regression-analysis.md`。
2. 固定已批准基线 ID、候选运行 ID、数据/模型/配置/评测器/harness 版本和指标定义。
3. 先做可比性判定，再按样本 ID 配对，统计匹配、新增与缺失样本。
4. 逐指标、逐分层计算增量，结合重复运行、噪声和显著性阈值判断退化。
5. 给出 `EGA-##` 判定、分层回归、发布影响和缺口；不重跑评测、不改基线、不批准发布。

## 参考文件

- 每次执行必须读取 `prompts/evaluation-regression-analysis.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。
- 仅在 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 存在且任务需要时再读取，不要假设缺失资源可用。

## 领域执行要点

1. **已批准基线：** 基线必须来自已批准并冻结的运行，带基线 ID 和批准记录；最新运行未经批准不能当基线。
2. **先可比后比较：** 数据集与版本、切分、模型、提示词、工具、harness、评测器、指标定义和样本 ID 必须一致或可对齐；数据版本不同直接比较属于不可比，只能给 `INCONCLUSIVE`。
3. **配对逐样本：** 按样本 ID 配对，单列 matched、added、removed、missing；总体均值不能替代逐样本与分层结果。
4. **指标增量：** 每个指标写明方向、单位、分母和聚合方式，报告绝对值与相对值；方向写反会导致错误判定。
5. **分层回归：** 按风险等级、功能域、任务族和用户群分层；高风险层新增严重失败或显著退化即算回归，总体均值改善也不能掩盖。
6. **噪声与显著性：** 使用预设的重复次数、seed、配对差置信区间或检验和等价阈值；噪声内波动不判回归，方差信息不足时最高 `PARTIAL`。
7. **发布影响：** 每个确认回归映射到受影响范围、发布影响（阻塞、豁免、监控）和复验要求；发布影响是 Human 决策，不等于判定。
8. **不越界：** 不重跑评测、不修改基线或数据集、不编造样本结果；回归分析不等于发布审批或任务成功。

## 核心约束

- 只做回归分析；不执行评测、不修改基线、不批准发布、不修改历史结果。
- 数据版本、样本集或评测器不可比时给 `INCONCLUSIVE`，不得给出 `REGRESSION` 或 `NO_REGRESSION`。
- 不只看总体均值；每个结论必须能落到逐样本或分层证据。
- 噪声内或缺乏显著性证据的差异不得判 `REGRESSION`。
- 不编造指标、增量、样本、分层或显著性数字；敏感数据脱敏。
- 事实、推断、判定和 Human 决策分开。

## 交付前自检

- [ ] 基线 ID、批准记录、候选运行 ID 和全部版本已固定。
- [ ] 可比性已判定，无法对齐的样本和指标已标出。
- [ ] 逐样本配对和分层增量已给出，未只看总体均值。
- [ ] 噪声、显著性和等价阈值已处理，结论与证据一致。
- [ ] 发布影响与判定分开，越权和缺口已显式标出。

## 常见误区

- 拿最新运行和基线直接比，不核对数据版本。
- 只报总体平均分，掩盖高风险层退化。
- 把一次运行的轻微波动当回归，或把显著退化当噪声。
- 把回归分析和发布批准混为一谈。

## 最佳实践

- 按“基线审批→可比性→样本配对→指标增量→分层与噪声→发布影响”链路分析。
- 先冻结指标定义、方向、分层规则和显著性阈值，再读取结果。
- 让第三方可以按样本 ID、指标定义和分层规则复算每个增量。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/evaluation-regression-analysis.md](prompts/evaluation-regression-analysis.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
