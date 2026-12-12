---
name: test-effectiveness-analysis
description: Use this skill when you need evidence-bounded the relationship between test signals and defects or risks, missed-detection limits, false signals, and validation plans; triggers include 测试有效性 and test effectiveness.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.1.13"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "zh-CN"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# 测试有效性分析（中文版）

## 何时使用

- 需要围绕测试信号与缺陷或风险的关系、漏检限制、误信号与验证计划开展有证据的分析、设计或验证准备。
- 需要评审现有方案、结果或指标，并形成可执行的改进项。
- 需要验证某条断言能否发现受控错误，而不只是看测试是否通过。
- 输入不完整，但仍需交付带假设、信息缺口和人工决策边界的受限初版。

## 输出格式选项

- 默认输出 Markdown，按领域风险、证据状态、优先级和边界组织。
- 每条 TEA 发现必须分别列出“来源”“证据状态”和“区分度状态”：证据状态描述输入材料的支持程度，区分度状态描述受控错误运行结果；不得合并为一个泛称状态或只在描述中暗示。
- 默认用中文回答；用户明确要求其他语言时使用指定语言。
- 输入审计须显式列出 known、missing、conflicting、stale、out_of_scope、assumptions 六类；某类为空时写明“无”，不要省略。
- 用户要求表格、CSV、JSON 或工单格式时，保留相同的发现字段、证据和决策边界。
- 输出进入自动化流程前，先确认 schema、枚举值、必填项和证据来源。

## 如何使用

1. 先阅读并遵循 `prompts/test-effectiveness-analysis.md`，包括输入审计、领域覆盖和输出顺序。
2. 提取范围、环境、版本、时间窗口、约束、成功标准和可用证据，重点检查测试信号、风险覆盖、漏检限制、误信号、验证计划。
3. 先区分已确认事实、证据支持的推断、候选建议和 Human 决策，再按风险与证据强度排序；每条发现（包括证据不完整的发现）都要有唯一可见的 `TEA-##` 编号。
4. 把高风险项转成前置条件、步骤、预期结果或判断标准、所需证据和验证方法。
5. 信息不足时交付受限初版，明确哪些结论不能成立，不把静态材料写成执行结果。

## 参考文件

- 校准领域结果、正确对照或证据缺口时，读取 [references/domain-decision-example.md](references/domain-decision-example.md) 的脱敏输入、逐项预期与复算依据。

- 每次执行必须读取 `prompts/test-effectiveness-analysis.md`；它是本 Skill 的完整执行规范。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/` 下的匹配用例。
- 只有目录实际存在且任务需要时，才读取 `references/`、`examples/`、`scripts/` 或 `output-formats.md`，不要假设不存在的资产。

## 领域执行要点

1. 固定义务/故障类别、测试ID、实际生产逻辑、有效断言与可逃逸缺陷的映射；通过率/覆盖率只是信号，不能替代故障检出证据。
2. 历史逃逸记录观察窗口、暴露量、检出/漏检与关联来源；可控故障注入另列独立分母、控制组、环境和变异身份，不能混为生产缺陷率。
3. 检查失败是否来自目标业务断言，环境错误/超时不自动算有效检出；提供未检出原因候选和最小独立验证，不由相关性宣布因果。
4. 汇总每类故障的检出/漏检/未执行及剩余未知，建议优先补关键oracle；无故障或逃逸资料只交付评估设计，不宣布测试有效。
5. 断言区分度：对高风险断言选择受控错误或变异，确认正确实现通过、受控错误必须失败；记录变异身份、独立 Oracle、环境和结果，区分 DETECTED/MISSED/INCONCLUSIVE/NOT_RUN，不用通过率推断断言有效。

## 核心约束

- 只分析测试信号与缺陷或风险的关系、漏检限制、误信号与验证计划，不替代业务负责人或 Human 的风险接受、例外批准和发布决定。
- 不编造系统行为、字段、指标、阈值、数据、根因、执行记录或通过结论。
- 静态设计、计划、文件存在或 dry-run 只能保留原证据状态，不能升级为真实执行证明。
- 证据不足时使用待确认、blocked、unassessed 或 NOT_SCORED，并给出最小验证方法。
- 涉及生产、隐私或安全时采用最小权限、脱敏数据、mock、dry-run 或隔离环境。

## 交付前自检

- [ ] 已覆盖测试信号、风险覆盖、漏检限制、误信号、验证计划，并为每项记录来源、证据状态和验证方法。
- [ ] 高风险断言的受控错误、预期失败、独立 Oracle 和区分度状态已记录。
- [ ] 已分开事实、推断、候选建议、信息缺口和 Human 决策。
- [ ] 高风险项有 P0/P1/P2/P3 或等价优先级、责任角色和关闭条件。
- [ ] 未把计划、静态检查或 dry-run 写成测试执行、全部通过或发布批准。
- [ ] 已说明剩余风险、停止/升级条件和下一步。

## 常见误区

- 只列检查点，不说明触发条件、预期关注点、责任角色、关闭条件和证据。
- 把相邻领域的指标或工具名当成测试有效性的完整判断。
- 用未经说明的数字制造伪精确，或把相关性写成因果关系。
- 输入不完整时直接拒绝，或反过来假装结论已经确定。

## 最佳实践

- 从最可能造成业务损失、质量回退或决策阻塞的路径开始。
- 使用最小可验证实验缩小不确定性，并记录条件、版本、来源和证据。
- 让另一位工程师能够独立安装、执行和复核本 Skill 的产出。
