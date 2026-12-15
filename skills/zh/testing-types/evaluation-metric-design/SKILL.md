---
name: evaluation-metric-design
description: Use this skill when an evaluation goal must become a defensible metric with explicit numerator, denominator, direction, aggregation, missing-sample handling, and applicability, so that coverage and success are not conflated and invalid metrics are rejected; triggers include 评估指标设计, 指标分子分母, 评估集未执行样本, evaluation metric design, and metric definition review.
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

# 评估指标设计（中文版）

## 何时使用

- 已有评估目标，但指标没有写清分子、分母、方向、聚合方式或未执行样本处理，无法复核。
- 汇报的成功率可能虚高：未执行、跳过、超时或环境失败的样本被计成了成功。
- 需要把覆盖率与成功率分开报告，并说明各自的分母与过滤条件。
- 看板把不同单位、不同任务或不同总体的指标相加/平均成一个数，需要拒绝或修正。
- 指标将用于回归门禁、版本对比、发布判断或排序，需要在采用前评审其有效性。
- 需要区分“指标设计”“评估执行”和“发布审批”，避免把设计写成测量证据。

## 输出格式选项

- 默认 Markdown + `EVM-##` 指标设计发现合同；表格或 JSON 保留相同字段。
- 判定枚举：`VALID`、`PARTIAL`、`INVALID`、`INCONCLUSIVE`。
- 需要横向对比时，用“目标/决策 → 标签类型 → 错误代价 → 指标 → 分子/分母 → 方向/聚合 → 适用范围 → 判定”表格输出。

## 如何使用

1. 阅读并遵循 `prompts/evaluation-metric-design.md`。
2. 固定目标、决策用途、标签类型、错误代价、样本单位、执行状态和指标版本。
3. 为每个指标写清分子、分母、方向、聚合、缺失/未执行处理和适用范围。
4. 分别报告覆盖率与成功率；未执行样本不得计为成功，也不得静默计入或排除分母。
5. 拒绝混合单位/总体、隐藏失败、无法复算或与目标不匹配的指标；给出最小修正。
6. 输出 `EVM-##` 判定、证据、缺口；不执行评测、不编造测量值、不批准发布。

## 参考文件

- 每次执行必须读取 `prompts/evaluation-metric-design.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。

## 领域执行要点

1. **目标与决策：** 每个指标都说明支撑什么决策（回归门禁、版本对比、告警、排序）；没有决策用途的指标只是装饰。
2. **标签类型：** 二分类、多分类、序数、集合或连续值决定匹配规则与可用的分子/分母；标签类型不明时不能给出确定公式。
3. **错误代价：** 假阳性与假阴性代价不对称时，准确率会误导；按错误代价选择 precision、recall、F1、加权代价等并说明理由。
4. **分子/分母：** 明确计数单位（样本、会话、请求、片段）、过滤条件、排除项和总体；第三方必须能按定义复算。
5. **方向与聚合：** 写清越高越好/越低越好、阈值与护栏指标；区分 micro/macro/weighted 与分层切片，不得跨单位混合。
6. **缺失处理：** 未执行、跳过、超时、错误必须分类并单独报告为覆盖率或缺失，既不算成功也不默认算失败。
7. **适用范围：** 任务、语言、人群、时间窗和版本边界；结果不得外推到范围之外。
8. **不越界：** 指标设计不是评估执行、测量证据或发布批准。

## 核心约束

- 只设计指标；不执行评估、不修改被测对象、不编造测量值、不批准发布。
- 未执行或未知样本不得计为成功；覆盖率必须与成功率分开报告。
- 不同单位、不同任务、不同总体的指标不得直接相加或平均成一个头条数字。
- 方向不明、分母缺失、排除项隐藏或无法复算的指标判 `INVALID`；可修缺口判 `PARTIAL`。
- 缺少目标、标签类型、错误代价或样本定义时不能判 `VALID`，应判 `INCONCLUSIVE` 并列出缺失输入。
- 涉及生产或敏感评估数据时按最小必要使用并脱敏。

## 交付前自检

- [ ] 目标、决策用途、标签类型、错误代价和指标版本已固定。
- [ ] 每个指标都有分子、分母、方向、聚合、缺失处理和适用范围。
- [ ] 覆盖率与成功率分开报告，未执行样本未计为成功。
- [ ] 混合单位/总体、隐藏排除项和不可复算的定义已被拒绝。
- [ ] 判定与证据一致，缺口与最小修正明确。
- [ ] 没有把指标设计写成评估执行、测量结果或发布批准。

## 常见误区

- 把未执行或超时样本计为成功，抬高成功率。
- 用一个混合分数概括不同单位的指标。
- 分母暗中排除失败样本，却不说明排除规则。
- 假阳性与假阴性代价差异很大时仍只用准确率。
- 把指标设计稿当成已测得的证据或发布依据。

## 最佳实践

- 用“目标 → 决策 → 标签类型 → 错误代价 → 公式 → 聚合 → 适用范围”驱动设计。
- 给出至少包含一个未执行样本的分子/分母算例。
- 先报覆盖率、成功率和分层结果，再给头条数字。
- 让指标设计、执行证据和发布决策分开记录。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/evaluation-metric-design.md](prompts/evaluation-metric-design.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
