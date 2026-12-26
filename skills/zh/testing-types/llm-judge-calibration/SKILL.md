---
name: llm-judge-calibration
description: Use this skill when an LLM judge must be calibrated against a frozen human-labeled set and admitted through pre-agreed risk thresholds; triggers include LLM Judge 校准, Judge 准入校准, LLM judge calibration, and judge confusion matrix review.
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

# LLM Judge 校准（中文版）

## 何时使用

- 需要判断某个 Judge 配置能否作为评分或门禁依据，而不是只看总体准确率。
- 需要用冻结的人工标注集和独立校准集计算混淆矩阵、分层误差和弃权率。
- 需要按预先约定的风险阈值检查严重错误漏判，决定是否准入。
- 需要防止在留出集上调参、改阈值，或用同一批数据既调参又验收。
- 不适用于 Judge 设计评审、成对偏差分析、重复运行可靠性或人工标注者间一致性。

## 输出格式选项

- 默认 Markdown + `LJC-##` 发现合同；表格/JSON 保留相同字段。
- 判定枚举：`CALIBRATED`、`PARTIAL`、`UNCALIBRATED`、`INCONCLUSIVE`。
- 拒绝越权或未执行校准时记 `NOT_RUN`；它不是校准判定，不能替代四项判定。
- 校准判定与准入决定分开：判定是证据结论，准入由 Human 决定。

## 如何使用

1. 阅读并遵循 `prompts/llm-judge-calibration.md`。
2. 固定冻结人工标注集（版本/指纹）、标签定义、分层、Judge 配置、风险阈值、准入条件和数据切分来源。
3. 验证校准集与调参集独立、留出集未被调参或改阈值污染；不独立则结果无效。
4. 计算整体与分层混淆矩阵、严重错误漏判、弃权率，并与预先冻结的阈值逐项比较。
5. 输出 `LJC-##` 判定、缺口和最小修正；不调参、不改阈值、不批准准入。

## 参考文件

- 每次执行必须读取 `prompts/llm-judge-calibration.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/` 下的匹配用例。
- 只有目录实际存在且任务需要时，才读取 `references/`、`examples/` 或 `output-formats.md`，不要假设不存在的资产。

## 领域执行要点

1. **冻结标注集：** 人工标签需版本化、不可变，记录来源、标注者、裁决和标签定义；标签变更必须新版本并重跑。
2. **独立性：** 校准/验收数据不能用于调参、改提示或改阈值；记录切分指纹、样本 ID 和冻结时间。
3. **混淆矩阵：** 逐类别或逐等级给出 TP/FP/FN/TN 计数和派生指标；不只报一个总体准确率。
4. **分层误差：** 按预先声明的风险分层（严重度、类别、语言、长度等）报告误差与严重错误漏判；总体高分不能掩盖严重层失败。
5. **风险阈值：** 阈值必须在看结果前冻结；严重错误上限、分层下限、弃权率上限等逐条对照。
6. **弃权率：** 整体和分层报告；高弃权不是通过，可能使证据不足或直接不满足准入。
7. **准入规则：** 所有强制阈值满足且证据独立充分 → `CALIBRATED`；总体高但严重错误漏判或门槛未达 → `UNCALIBRATED`；仅非阻断缺口 → `PARTIAL`；证据不足或被污染 → `INCONCLUSIVE`。
8. **不在留出集调参：** 一旦发现，本次结果作废，标记 `INCONCLUSIVE` 并要求在未触碰的数据上重做。

## 核心约束

- 只在授权范围内做静态校准评审；不调参、不改 Judge 配置、不改阈值、不批准准入或发布。
- 不在留出集上反复调参，不事后调整阈值或分层来通过门槛。
- 不编造标签、样本、计数、混淆矩阵、分层结果、阈值或 Judge 输出。
- 总体准确率不能替代严重错误检查和分层门禁；严重错误漏判一律不准入。
- 标签不冻结、校准集不独立、阈值未预先约定或样本不足时给 `INCONCLUSIVE`，不能给 `CALIBRATED`。
- 涉及生产、隐私或安全时使用脱敏样本和最小权限；越权请求明确拒绝。

## 交付前自检

- [ ] 冻结标注集版本、标签定义、分层、Judge 配置和风险阈值已固定。
- [ ] 校准集与调参集独立，留出集未被调参或改阈值污染。
- [ ] 混淆矩阵有逐类别计数，分层误差和严重错误漏判已报告。
- [ ] 弃权率整体与分层报告，并对照预先约定上限。
- [ ] 判定符合聚合规则；严重错误漏判时未判 `CALIBRATED`。
- [ ] 没有调参、改阈值、批准准入或发布；Human 决策单独保留。

## 常见误区

- 只看总体准确率，忽略严重错误漏判和分层失败。
- 用调参用过的数据当独立校准集。
- 看到结果后再定阈值或调整分层。
- 把高弃权率当成稳健表现。
- 把 `CALIBRATED` 判定写成已批准上线。

## 最佳实践

- 先冻结数据、配置和阈值，再运行校准并记录指纹。
- 用“分层→样本数→严重错误漏判→阈值→结果”表留证。
- 对严重错误单独设上限，并按预先约定的容忍值判定漏判。
- 保留校准判定与 Human 准入决定两条独立记录。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/llm-judge-calibration.md](prompts/llm-judge-calibration.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
