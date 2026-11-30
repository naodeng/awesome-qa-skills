---
name: test-oracle-design
description: Use this skill when a test obligation or behavior needs an independent, observable decision basis and expected postconditions; triggers include 测试预言设计, 测试 Oracle 设计, test oracle design, and oracle independence review.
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

# 测试 Oracle 设计（中文版）

## 何时使用

- 已有测试义务或被测行为，但缺少“怎么判定对错”的独立依据。
- 现有断言只看状态码、页面提示或日志，无法发现业务结果错误。
- 需要为状态迁移、金额、权限、幂等、并发或非确定性行为定义可观察后置条件。
- 评审现有 Oracle 是否存在循环依赖、弱断言、错误容忍或不可观测问题。

## 输出格式选项

- 默认输出 Markdown，按义务、Oracle 类型、独立性、盲区和验证方法组织。
- 用户要求表格、CSV、JSON 或工单字段时，保留相同的 `TOR-##` 字段、来源和证据状态。
- 输出进入自动化流程前，先确认 schema、枚举值、容差单位和证据引用格式。

## 如何使用

1. 先阅读并遵循 `prompts/test-oracle-design.md`，包括输入审计、类型选择和输出顺序。
2. 明确被测义务、行为边界、状态模型和可观察面，区分事实、推断和待确认规则。
3. 为每项义务选择 Oracle 类型并写明独立判定依据；禁止用被测实现计算期望值。
4. 定义后置条件、观察点、期望值或不变式、容差和时间窗口，列出盲区与误判风险。
5. 交付 `TOR-##` 合同和最小验证方法；不执行测试、不写断言代码、不宣布通过。

## 参考文件

- 每次执行必须读取 `prompts/test-oracle-design.md`；它是本 Skill 的完整执行规范。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/` 下的匹配用例。
- 只有目录实际存在且任务需要时，才读取 `references/`、`examples/`、`scripts/` 或 `output-formats.md`，不要假设不存在的资产。

## 领域执行要点

1. **独立性优先：** Oracle 的判定依据必须独立于被测实现；用同一函数、同一服务或同一份代码计算期望值属于循环依赖，必须标注并替换。
2. **可观察后置条件：** 至少定义一个业务结果、状态变化、持久化结果、对外消息或副作用观察点；只观察 HTTP 200 或 UI 成功提示不构成有效 Oracle。
3. **类型匹配：** 明确使用规格型、派生型、不变式、蜕变型、参考模型型还是统计型 Oracle，并说明选择理由和适用边界。
4. **不确定性与容差：** 对时间、并发、随机、外部依赖和浮点结果定义容差、窗口和重试语义；容差不能掩盖业务错误。
5. **反例校验：** 设计至少一个“错误实现也能通过”的反例，例如返回 200 但余额错误；若 Oracle 不能让它失败，则 Oracle 无效。

## 核心约束

- 只设计判定依据，不执行测试、不修改被测系统、不生成断言代码、不批准发布。
- 不编造业务规则、字段、状态、阈值、期望值、容差或历史结果。
- 用被测实现计算期望值、复制实现逻辑或复用同一数据源，必须标为循环依赖，不能当作独立 Oracle。
- 证据不足时使用 `UNKNOWN`、待确认、`NOT_RUN` 或 `NOT_SCORED`，并给出最小验证动作。
- 涉及生产、隐私或安全时采用最小权限、脱敏数据、mock 或隔离环境。

## 交付前自检

- [ ] 每项义务都有 Oracle 类型、独立判定依据和可观察后置条件。
- [ ] 已检查循环依赖、弱断言、错误容忍和不可观测结果。
- [ ] 至少有一个能区分正确与错误行为的反例或反例设计。
- [ ] 容差、时间窗口、非确定性来源和盲区已说明。
- [ ] 没有把 Oracle 设计写成执行结果、全部通过或发布批准。

## 常见误区

- 只断言 HTTP 200、页面跳转或日志出现关键字。
- 用被测函数或同一服务计算期望值，形成循环依赖。
- 把“没有异常”当成业务正确。
- 用过宽容差或重试掩盖真实失败。
- 只覆盖最终输出，忽略状态、副作用和补偿行为。

## 最佳实践

- 从最可能造成业务损失的错误结果倒推需要观察什么。
- 为每个 Oracle 写清“什么错误必须让它失败”，并保留反例。
- 让另一名工程师能仅凭 `TOR-##` 合同复核独立性并实现断言。
