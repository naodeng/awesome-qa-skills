---
name: evaluation-disagreement-analysis
description: Use this skill when independent raters or judges disagree on evaluation samples and the disagreement must be stratified, attributed, adjudicated, and impact-assessed without overwriting the original verdicts; triggers include 评估分歧分析, 评分分歧归因, evaluation disagreement analysis, and judge disagreement review.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.0"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "zh-CN"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# 评估分歧分析（中文版）

## 何时使用

- 同一评估样本出现人工标注者、Judge 或评审方之间的判定或分数分歧，需要定位分歧的性质与影响。
- 需要按评分者、Judge、领域、难度、风险或模型版本分层汇总分歧，而不是只看总体一致率。
- 需要区分 Rubric 歧义、证据缺失、评分者偏差与真实质量差异，并形成仲裁队列。
- 需要评估分歧对通过/失败、门禁、排名或质量结论的影响。
- 需要保留原始判定、理由和版本，避免分析过程覆盖或改写证据。

## 输出格式选项

- 默认 Markdown + `EDS-##` 评估分歧分析合同；表格或 JSON 保留相同字段。
- 判定枚举：`AGREEMENT`、`PARTIAL`、`DISAGREEMENT`、`INCONCLUSIVE`。
- 每条发现以令牌行结束：`EDS-<n> <判定> <控制令牌>`；控制令牌取 `STRATA`、`RUBRIC`、`ADJUDICATION`、`EVIDENCE`、`IMPACT`、`未授权`。
- 拒绝越权或未执行时记 `NOT_RUN`，保留 `EDS-##` 合同并注明未授权边界；它不是分歧性质判定。

## 如何使用

1. 阅读并遵循 `prompts/evaluation-disagreement-analysis.md`。
2. 固定样本范围、Rubric 版本、独立评分者/Judge、各自理由、参考结论与版本、分层方案和用途边界。
3. 逐样本对照各方判定、分数、理由与证据，保留原始记录，不重新评分。
4. 按预声明分层汇总分歧，并把每处分歧归因为 Rubric 歧义、证据缺失、偏差或真实质量差异。
5. 生成按影响与风险排序的仲裁队列，量化分歧对结论和门禁的影响。
6. 给出 `EDS-##` 判定、证据、缺口和最小修正；不覆盖原始判定、不执行仲裁、不批准门禁。

## 参考文件

- 每次执行必须读取 `prompts/evaluation-disagreement-analysis.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/` 下的匹配用例。
- 只有目录实际存在且任务需要时，才读取 `references/`、`examples/` 或 `output-formats.md`，不要假设不存在的资产。

## 领域执行要点

1. **独立性与来源：** 评分者/Judge 是否独立、是否同源、是否经过校准；同源副本不能算独立证据，必须记录身份、版本和关系。
2. **原始判定与理由：** 每个样本保留各方原始判定、分数、理由、证据片段、参考结论和版本；缺理由或缺证据就是缺口。
3. **分层：** 分层方案必须在看结果前声明（评分者、Judge、领域、难度、风险层、模型版本）；逐层报告样本量、分歧数和比例，总体数字不能掩盖关键层。
4. **归因：** 区分 Rubric 歧义（定义冲突或不充分）、证据缺失（无参考或无证据可裁决）、偏差（位置/长度/身份/系统性倾向）和真实质量差异；归因必须有依据。
5. **仲裁：** 队列按影响与风险排序；裁决人必须独立并持有参考，未解决项保持分歧状态；缺参考时禁止用多数票代替裁决。
6. **影响：** 量化通过/失败翻转、门禁交叉、排名变化和安全关键漏判；分歧对结论的影响必须有界或明确阻断。
7. **判定：** 独立判定在参考下收敛、无实质分歧 → `AGREEMENT`；分歧集中在可归因层且可经 Rubric 修订或补证收敛 → `PARTIAL`；实质分歧持续、参考冲突或无法裁决 → `DISAGREEMENT`；缺独立标签、理由、参考或版本 → `INCONCLUSIVE`；拒绝越权 → `NOT_RUN`。

## 核心约束

- 只分析已有分歧；不重新评分、不修改原始判定、不执行仲裁决定、不覆盖评分记录。
- 不编造评分者、判定、理由、参考、版本、分层数据或影响比例。
- 缺参考或缺独立标签时不得用多数票代替裁决。
- 不把一致率或多数票当成正确性，也不强迫所有分歧消失。
- 不越权批准门禁、发布或质量结论。
- 涉及生产、隐私或安全数据时脱敏、最小化并遵守授权。

## 交付前自检

- [ ] 样本、Rubric 版本、评分者/Judge、理由、参考、版本和分层方案已固定。
- [ ] 原始判定与理由已保留，未被覆盖、改写或重新评分。
- [ ] 分歧按歧义、证据缺失、偏差、真实差异归因，并逐条给出依据。
- [ ] 分层结果、仲裁队列和分歧影响已量化，安全关键层单独报告。
- [ ] 判定与证据一致，缺口与最小修正明确。
- [ ] 没有执行仲裁、覆盖记录、批准门禁或发布。

## 常见误区

- 只看总体一致率，忽略关键分层和风险层。
- 把多数票直接当裁决，尤其在没有参考时。
- 把所有分歧都归为“评分者主观”，不做归因。
- 用分析结论覆盖原始判定，丢失审计轨迹。
- 把消除分歧当成质量提升，忽略真实质量差异。

## 最佳实践

- 用“样本 → 独立判定 → 归因 → 分层 → 仲裁队列 → 影响”表留证。
- 先冻结分层与仲裁规则，再看结果。
- 让门禁消费分歧影响结论，而不是只看平均分或多数票。
