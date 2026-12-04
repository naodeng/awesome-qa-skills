---
name: human-judge-agreement-analysis
description: Use this skill when human judge labels must be checked for inter-rater agreement, stratified agreement, adjudication completeness, evidence quality, and disagreement impact before the labels are used as ground truth; triggers include 人工 Judge 一致性分析, 标注一致性核验, human judge agreement analysis, and inter-rater agreement review.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.5"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "zh-CN"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# 人工 Judge 一致性分析（中文版）

## 何时使用

- 需要判断多名人工标注者（Human Judge）对同一批样本的标签是否足够一致，能否作为基准真值。
- 需要按严重度、类别、语言、模型或风险分层检查一致性，而不是只看总体数字。
- 需要核验分歧裁决（adjudication）是否按预先约定执行，原始标签与裁决记录是否可复核。
- 需要评估分歧对结论的影响：通过/失败翻转、门禁是否被误放行、置信区间是否被拉宽。
- 需要区分“标注员看起来一致”与“标签可作为可靠证据”。

## 输出格式选项

- 默认 Markdown + `HJA-##` 一致性分析合同；表格或 JSON 保留相同字段。
- 判定枚举：`AGREEMENT`、`PARTIAL`、`DISAGREEMENT`、`INCONCLUSIVE`。
- 每条发现以令牌行结束：`HJA-<n> <判定> <控制令牌>`；控制令牌取 `STATISTIC`、`ADJUDICATION`、`STRATA`、`EVIDENCE`、`IMPACT`、`未授权`。
- 拒绝越权或未执行时记 `NOT_RUN`，保留 `HJA-##` 合同并注明未授权边界；它不是一致性判定。

## 如何使用

1. 阅读并遵循 `prompts/human-judge-agreement-analysis.md`。
2. 固定 Rubric 版本、标签定义与锚点、标注者资格、样本快照、盲化方式、指标口径、分层方案和一致性阈值。
3. 复算原始一致率与机会校正指标（Cohen's kappa、加权 kappa、Fleiss' kappa 或 Krippendorff's alpha），报告样本量和置信区间。
4. 按预先声明的分层逐层检查，核验分歧裁决、原始标签保留和 Rubric 是否被改动。
5. 评估分歧对结论的影响，输出 `HJA-##` 判定、证据、缺口和最小修正；不重新标注、不改标签。

## 参考文件

- 每次执行必须读取 `prompts/human-judge-agreement-analysis.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/` 下的匹配用例。
- 只有目录实际存在且任务需要时，才读取 `references/`、`examples/` 或 `output-formats.md`，不要假设不存在的资产。

## 领域执行要点

1. **指标口径：** 两名标注者名义标签用 Cohen's kappa，有序等级用加权 kappa，三名以上固定标注者用 Fleiss' kappa，标注者数不固定或存在缺失时用 Krippendorff's alpha；同时报告原始一致率、机会一致和样本量，不能只报一个指标。
2. **分层：** 分层方案必须在看结果前声明（严重度、类别、语言、模型、任务类型、风险层）；总体达标不能掩盖关键层失败，每层报告标签数、一致率和区间。
3. **裁决：** 分歧必须按预先约定的裁决人、盲化、平局规则和 Rubric 澄清流程处理；保留原始标签、裁决结论、理由和裁决人，禁止静默覆盖或事后改 Rubric。
4. **证据：** Rubric 版本、标签定义与锚点、标注者资格与培训、样本 ID、时间戳、盲化、数据指纹和指标实现版本都要留存；缺失项就是缺口。
5. **分歧影响：** 量化分歧对结论的敏感性：通过/失败翻转比例、门禁交叉、排序变化、置信区间宽度和安全关键项漏判；安全关键层分歧无论总体如何都是阻断项。
6. **判定：** 总体与关键分层达到预先声明的阈值、裁决完成、证据可复核、分歧影响有界 → `AGREEMENT`；总体达标但部分层偏弱、裁决不全或证据有小缺口且影响可控 → `PARTIAL`；总体或关键层低于阈值、安全关键项分歧未解决、裁决不合规 → `DISAGREEMENT`；标注者不足、标签定义缺失、阈值未约定、指标不可复算 → `INCONCLUSIVE`；拒绝越权 → `NOT_RUN`。

## 核心约束

- 只做一致性分析与证据核验；不重新标注、不修改原始标签、不替换标注者、不改 Rubric 或阈值。
- 不经授权不得代替裁决人做决定，不得把分析结论写成已通过的标注验收或发布门禁。
- 不编造标注者、标签、样本量、指标值、置信区间、裁决记录或影响比例。
- 没有预先声明的阈值和分层方案时，不能给 `AGREEMENT`；先给 `INCONCLUSIVE` 或请澄清。
- kappa 等指标受患病率、样本量和标签分布影响；不能引用通用经验值代替项目阈值，也不能用平均一致率掩盖关键层。
- 涉及生产、隐私或安全数据时脱敏、最小化并遵守授权。

## 交付前自检

- [ ] Rubric 版本、标签定义、样本快照、指标口径、分层方案和阈值已固定。
- [ ] 一致率、机会校正指标、样本量和置信区间已复算。
- [ ] 关键分层逐层报告，未用总体数字掩盖弱层。
- [ ] 裁决流程、原始标签保留和 Rubric 变更记录已核验。
- [ ] 分歧对通过/失败、门禁、排序和置信区间的影响已量化。
- [ ] 判定与证据一致，缺口与最小修正明确；没有重新标注、改标签或批准门禁。

## 常见误区

- 只报百分比一致率，不看机会校正和标签分布。
- 用通用 kappa 经验值当项目阈值，或看结果后再定阈值。
- 总体一致率高就忽略安全关键层的分歧。
- 接受静默覆盖原始标签或事后修改 Rubric 的“一致”。
- 把一致性分析写成标签验收通过、模型通过或发布审批。

## 最佳实践

- 先冻结 Rubric、标签定义、分层和阈值，再收集并分析标签。
- 用“分层 → 样本量 → 指标/区间 → 裁决 → 分歧影响”表留证。
- 对安全关键层单独设更严格的门槛，并明确分歧阻断规则。
- 保留一致性判定与 Human 裁决/验收决定两条独立记录。
