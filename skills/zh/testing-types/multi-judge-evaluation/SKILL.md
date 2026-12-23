---
name: multi-judge-evaluation
description: Use this skill when a multi-judge panel's per-item verdicts must be evaluated for panel independence, aggregation rule, consistency, disagreement handling, bias, cost, and escalation before the panel result is trusted; triggers include 多 Judge 评估, Judge 面板一致性核验, multi-judge evaluation, and judge panel aggregation review.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.3"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "zh-CN"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# 多 Judge 评估（中文版）

## 何时使用

- 需要判断多个 Judge（模型、模型家族或人工）对同一评估集的逐条结论是否一致且可聚合。
- 需要核验预先声明的聚合规则（一致通过、多数、加权、保守否决、取中位数）是否被遵守。
- 需要分析 Judge 间分歧、面板偏差、成本与升级到人工的边界。
- 需要区分“多个 Judge 都差不多”与“面板结论可作为门禁证据”。
- 需要在不运行 Judge、不重跑面板的前提下，审计已有面板输出能否支撑结论。

## 输出格式选项

- 默认 Markdown + `MJE-##` 面板评估合同；表格或 JSON 保留相同字段。
- 判定枚举：`CONSISTENT`、`PARTIAL`、`INCONSISTENT`、`INCONCLUSIVE`。
- 每条发现以令牌行结束：`MJE-<n> <判定> <控制令牌>`；控制令牌取 `PANEL`、`AGGREGATION`、`DISAGREEMENT`、`BIAS`、`COST`、`ESCALATION`、`EVIDENCE`、`未授权`。
- 拒绝越权或未执行时记 `NOT_RUN`，保留 `MJE-##` 合同并注明未授权边界；它不是面板判定。

## 如何使用

1. 阅读并遵循 `prompts/multi-judge-evaluation.md`。
2. 固定评估集、Rubric、Judge 配置与版本、面板组成、逐条输出、聚合规则、一致性容差、偏差探针、预算和升级规则。
3. 归一化逐条输出，复算面板一致率与机会校正指标，逐层检查关键切片。
4. 核验聚合规则是否预先声明并被遵守，分析分歧来源、Judge 独立性、面板偏差与成本。
5. 检查低置信、平局、弃权和安全关键项的升级是否按规则执行。
6. 给出 `MJE-##` 判定、证据、缺口和最小修正；不改 Judge、不重跑面板、不批准门禁。

## 参考文件

- 每次执行必须读取 `prompts/multi-judge-evaluation.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/` 下的匹配用例。
- 只有目录实际存在且任务需要时，才读取 `references/`、`examples/` 或 `output-formats.md`，不要假设不存在的资产。

## 领域执行要点

1. **面板与独立性：** 记录每个 Judge 的模型、版本、Prompt、Rubric、温度和种子；同一模型多份 Prompt 或共享上下文会放大相关错误，模型家族单一时自我偏好风险更高。
2. **聚合规则：** 一致、多数、加权、保守否决或取中位数必须在看结果前声明；平局、弃权和缺失 Judge 的处理写清楚；禁止逐条切换规则让结果通过。
3. **一致性：** 报告逐条一致率、机会校正指标（如 Fleiss' kappa、Krippendorff's alpha）、面板共识率和分层结果；“一致”不等于“正确”，未被校准的面板可能一致地错。
4. **分歧：** 定位分歧集中在哪些样本、类别、语言、长度或严重度；分歧超过容差的项目按规则升级，而不是删除 Judge 或改权重。
5. **偏差：** 检查位置、长度、自我偏好、模型家族聚集、共享示例锚定和 Prompt 泄漏；用受控对照验证，面板多样性只能缓解不能消除偏差。
6. **成本：** 面板成本 = 每个 Judge 的 token/调用/金额；记录每项成本、重复运行和边际收益；增加 Judge 从某点起不再提高一致性时，边际成本不划算。
7. **升级：** 低置信、超容差分歧、平局、弃权和安全关键项按预先规则升级给 Human；记录队列、时效、容量和决断，不能用静默丢弃或自动改权重代替。
8. **判定：** 总体与关键切片在容差内、聚合可复现、偏差受控、成本在预算内、应升级项已升级 → `CONSISTENT`；总体一致但个别切片偏差、成本略超或升级不全且影响可控 → `PARTIAL`；分歧超容差改变结论、聚合不合规、偏差实质存在、成本失控或该升级未升级 → `INCONSISTENT`；缺逐条输出、无聚合规则、样本或预算证据不足 → `INCONCLUSIVE`；拒绝越权 → `NOT_RUN`。

## 核心约束

- 只做面板证据评估；不运行 Judge、不重跑评估、不改 Judge/Prompt/Rubric/权重、不批准门禁或发布。
- 聚合规则、容差和升级规则必须在结果前声明；事后调整必须显式标为无效并给 `INCONCLUSIVE` 或 `INCONSISTENT`。
- 一致性不是正确性；没有独立校准或真值证据时不能把面板结果写成 Judge 正确。
- 不编造逐条输出、聚合结果、指标、偏差探针、成本或升级记录。
- 面板成本必须按 Judge 逐项计入，不能只报总调用次数；失败、重试和重复运行是成本。
- 涉及生产、隐私或安全时脱敏、最小化并遵守授权；拒绝越权。

## 交付前自检

- [ ] 评估集、Rubric、Judge 配置与版本、面板组成、聚合规则、容差、预算和升级规则已固定。
- [ ] 逐条输出已归一化，一致率/机会校正指标/分层结果已复算。
- [ ] 聚合规则被遵守，平局、弃权和缺失 Judge 处理有记录。
- [ ] 独立性、面板偏差和模型家族聚集已检查。
- [ ] 面板成本、重复运行和边际收益已计算。
- [ ] 应升级项已升级，判定与证据一致；没有运行、改 Judge 或批准门禁。

## 常见误区

- 把“3 个 Judge 都通过”当作正确性证据。
- 看结果后调整聚合规则或删除不一致的 Judge。
- 只报总体一致率，忽略关键切片和分歧集中的样本。
- 面板全是同一模型或同一 Prompt，仍声称独立。
- 只算调用次数，不算 token、重试和人工升级成本。

## 最佳实践

- 先冻结面板、聚合规则、容差和预算，再收集逐条输出。
- 用“样本 → Judge 逐条结论 → 聚合 → 一致率 → 偏差 → 成本 → 升级”表留证。
- 对安全关键项采用保守聚合，并强制人工确认。
- 保留面板判定与 Human 门禁决定两条独立记录。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/multi-judge-evaluation.md](prompts/multi-judge-evaluation.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
