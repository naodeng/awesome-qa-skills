---
name: llm-judge-reliability-evaluation
description: Use this skill when an LLM judge's reliability must be evaluated from repeat runs, seed and temperature controls, intra- and inter-rater agreement, score variance, failure rate, and abstention stability; triggers include LLM Judge 可靠性评估, Judge 稳定性评估, llm judge reliability evaluation, and judge repeatability review.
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

# LLM Judge 可靠性评估（中文版）

## 何时使用

- 需要判断同一 LLM Judge 在固定样本与配置下重复运行是否给出稳定判定或分数。
- 需要区分“单次结果看起来合理”与“可重复、可用于门禁”。
- 需要报告同一 Judge 的重复一致性、不同 Judge 版本/种子/模型之间的一致性、分数方差、失败率和弃权稳定性。
- 需要判断某个 Judge 能否进入发布门禁，而不是只凭一次 PASS。

## 输出格式选项

- 默认 Markdown + `LJR-##` 可靠性发现合同；表格或 JSON 保留相同字段。
- 判定枚举：`RELIABLE`、`PARTIAL`、`UNRELIABLE`、`INCONCLUSIVE`。
- 未授权、未执行重复运行或未批准门禁时保留 `NOT_RUN`，不伪造稳定性结论。

## 如何使用

1. 阅读并遵循 `prompts/llm-judge-reliability-evaluation.md`。
2. 固定样本集、Judge 版本、Prompt、模型、temperature、seed、重复次数、评分尺度、一致性统计量和预先阈值。
3. 设计重复运行组：固定配置重复用于重测一致性；变更 seed、temperature 或 Judge 版本时单独成组并标注变量。
4. 逐次记录判定、分数、理由、弃权、解析失败和超时，保留原始输出。
5. 计算组内与组间一致性、分数方差或区间、判定翻转率、失败率和弃权稳定性。
6. 给出 `LJR-##` 判定、证据、方差、限制和 Human 决策；不修改 Judge，不批准发布门禁。

## 参考文件

- 每次执行必须读取 `prompts/llm-judge-reliability-evaluation.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/` 下的匹配用例。
- 只有目录实际存在且任务需要时，才读取 `references/`、`examples/` 或 `output-formats.md`，不要假设不存在的资产。

## 领域执行要点

1. **重复设计：** 固定配置重复至少 3 次或按预先约定；独立运行、记录 run ID；不同 seed/temperature 必须分组，不能混算一致性。
2. **重测一致性（intra-rater）：** 同一 Judge 同配置重复的判定/分数一致性；按尺度选择一致率、kappa、ICC 或等级内相关，并报告原始一致率与 chance-corrected 结果。
3. **组间一致性（inter-rater）：** 不同 Judge 版本、seed、模型或人工标注者之间的一致性；说明比较对象和独立性。
4. **方差与翻转：** 分数分布、标准差或区间、判定翻转率、边界样本；不用均值掩盖不稳定。
5. **失败与弃权：** 解析失败、超时、错误率、弃权率和弃权稳定性；弃权随运行漂移也是不可靠证据。
6. **判定规则：** 重复充分且一致性、方差、失败率、弃权均达预注册阈值 → `RELIABLE`；部分指标达标或覆盖不足 → `PARTIAL`；任一关键指标超阈值 → `UNRELIABLE`；单次运行、缺配置或结果冲突 → `INCONCLUSIVE`。
7. **不越界：** 可靠性不等于正确性；`RELIABLE` 不能外推到未测样本，也不能替代校准、人工复核或发布审批。

## 核心约束

- 单次运行不能证明可靠性；没有重复运行、seed/temperature 和 Judge 版本记录时不得判 `RELIABLE`。
- 不稳定的 Judge 不能作为发布门禁；只能把证据提交 Human 决策。
- 不编造重复结果、一致性系数、方差、失败率、弃权率或人工结论。
- 只做评估与证据汇总；不修改 Judge、Prompt、Rubric 或数据，不批准发布。
- 涉及生产、隐私或安全数据时脱敏、隔离并遵守授权。

## 交付前自检

- [ ] 样本集、Judge 版本、temperature、seed、重复次数、尺度、统计量和阈值已固定。
- [ ] 每个重复组有原始判定/分数，变更变量单独成组。
- [ ] 报告组内/组间一致性、方差或区间、翻转率、失败率和弃权稳定性。
- [ ] 判定与证据一致，`RELIABLE` 限定在受测样本与配置。
- [ ] 单次运行已按 `INCONCLUSIVE` 处理，没有写成稳定。
- [ ] 没有把可靠性写成正确性、门禁批准或发布结论。

## 常见误区

- 用一次运行或一次 PASS 证明 Judge 稳定。
- 把不同 temperature、seed 或版本的运行混在一起算一致性。
- 只报平均分，不报方差、翻转率、失败率和弃权漂移。
- 把可靠性当正确性，或用不稳定 Judge 作为发布门禁。

## 最佳实践

- 运行前预注册重复次数、seed、temperature、统计方法、阈值和停止条件。
- 保留每次运行的原始输出与 run ID，边界样本单独分析。
- 同时报告效应量、区间和样本量，让第三方能复算一致性判定。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/llm-judge-reliability-evaluation.md](prompts/llm-judge-reliability-evaluation.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
