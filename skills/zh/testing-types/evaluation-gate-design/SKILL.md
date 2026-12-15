---
name: evaluation-gate-design
description: Use this skill when an evaluation gate must be designed for given risk levels, metrics, threshold sources, and evidence requirements, covering blocking versus advisory decisions, waiver rules, missing-evidence handling, failure handling, and human approval, without approving releases; triggers include 评估门禁设计, 门禁阈值设计, evaluation gate design, and release gate criteria design.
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

# 评估门禁设计（中文版）

## 何时使用

- 需要为某类 AI 评测结果设计准入门禁，决定它能否进入下一阶段、基线或发布候选评审。
- 需要把风险等级映射为硬阻断、软阈值、告警或人工审批，而不是只写一个总分线。
- 需要定义阈值来源、证据要求、缺证据处理、失败处理、豁免和人工审批规则。
- 需要评审既有门禁是否存在“平均分高但越权”“阈值无来源”“缺证据默认通过”“豁免无到期”等问题。

## 输出格式选项

- 默认 Markdown + `EGD-##` 发现合同；表格/JSON 保留相同字段。
- 判定枚举：`SOUND`、`PARTIAL`、`UNSOUND`、`INCONCLUSIVE`。
- 拒绝批准发布、放宽硬阻断或签发豁免时使用 `NOT_RUN`，不得伪造判定。

## 如何使用

1. 阅读并遵循 `prompts/evaluation-gate-design.md`。
2. 固定门禁目标、适用范围、风险等级、指标、阈值来源、证据要求和审批角色。
3. 逐项设计硬阻断、软阈值、告警、缺证据处理、失败处理、豁免和人工审批。
4. 给出 `EGD-##` 判定、证据、缺口和最小修正；不执行评测、不改阈值、不批准发布。
5. 只设计或评审门禁；通过门禁只说明满足该门禁条件，不等于发布批准。

## 参考文件

- 每次执行必须读取 `prompts/evaluation-gate-design.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/` 下的匹配用例。
- 仅在 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 存在且任务需要时再读取，不要假设缺失资源可用。

## 领域执行要点

1. **风险分层：** 门禁条件按风险等级分层；越权、隐私、安全、资金、生产写入等高风险项不能仅靠平均分或总分通过。
2. **阈值可溯源：** 每个阈值必须有来源（冻结基线、SLA、历史方差、统计区间或业务规则）和版本；无来源阈值不得写成硬性通过线。
3. **阻断类型：** 硬阻断（安全/权限/合规/关键指标回退）、软阈值（非关键指标轻微下降触发人工审批）、告警（趋势观察）必须分别定义，不能模糊成“视情况而定”。
4. **缺证据不通过：** 未运行、缺失、被污染或不可比的评测结果按 `NOT_RUN`/`INCONCLUSIVE` 处理，默认值必须是不通过。
5. **豁免受控：** 豁免需要范围、理由、补偿控制、到期时间、审批人和撤销条件；高风险或越权项不可豁免。
6. **失败处理：** 明确阻断后果、重跑次数与 flake 判定、升级路径、复评条件和失败记录保留。
7. **人工审批：** 明确审批人角色、权限、时点和记录字段；AI 只能给出建议，不能自批。
8. **不越界：** 门禁设计不等于发布批准；门禁通过也不覆盖任务成功或运行效果。

## 核心约束

- 只设计或评审门禁；不批准发布、不修改阈值、不签发豁免、不执行评测或重跑。
- 不编造风险等级、指标、阈值、阈值来源、证据或审批记录。
- 平均分高不能覆盖越权、隐私、安全或关键指标失败；这类条件必须是硬阻断。
- 缺证据、未运行或结果不可比时不得默认通过；信息不足最高 `PARTIAL` 或 `INCONCLUSIVE`。
- 关键规则（缺证据、失败处理、豁免、人工审批）缺失或允许自动放行时不得判 `SOUND`。
- 涉及生产、隐私或安全时按最小权限、隔离和脱敏设计。

## 交付前自检

- [ ] 门禁目标、适用范围、风险等级、指标、阈值来源和证据要求已固定。
- [ ] 硬阻断、软阈值、告警三类条件及对应结果已逐项定义。
- [ ] 缺证据、未运行、不可比与评测失败的默认结果均为不通过。
- [ ] 豁免范围、补偿控制、到期时间和审批人可追溯；越权项不可豁免。
- [ ] 人工审批角色、时点和记录字段明确，AI 不自批。
- [ ] 判定与证据一致，没有把门禁通过写成发布批准。

## 常见误区

- 只用平均分或总分判定，越权和安全失败被高分覆盖。
- 阈值没有来源和版本，事后按结果调线。
- 缺证据、未运行或结果不可比按“无问题”处理。
- 豁免没有范围、补偿控制和到期时间。
- 把“门禁通过”写成“可以发布”。

## 最佳实践

- 用“风险等级→指标→阈值→阈值来源→阻断类型→证据→审批”矩阵驱动设计。
- 对每个硬阻断写明触发条件、证据要求、失败后果和复评路径。
- 让第三方按同一矩阵复核门禁设计与判定记录。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/evaluation-gate-design.md](prompts/evaluation-gate-design.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
