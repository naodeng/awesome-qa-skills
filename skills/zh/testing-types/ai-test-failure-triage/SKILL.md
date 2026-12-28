---
name: ai-test-failure-triage
description: Use this skill when a test failure must be classified before any repair, including product defect, test defect, environment, data, flakiness, or expected change; triggers include 测试失败分诊, 失败归因, test failure triage, and failure classification.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.4"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "zh-CN"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# 测试失败分诊（中文版）

## 何时使用

- 测试失败后，需要先判断是产品缺陷、测试缺陷、环境、数据、偶发还是预期变更。
- 有人准备直接改测试或改断言，需要先固定失败事实和归因证据。
- 失败不能稳定复现，或日志、退出码、环境信息不完整。
- 需要把失败路由到修复、产品、环境或数据负责人，而不是直接“修绿”。

## 输出格式选项

- 默认 Markdown + `TFT-##` 分诊合同；表格/JSON 保留相同字段。
- 分类枚举：`PRODUCT_DEFECT`、`TEST_DEFECT`、`ENVIRONMENT_DEFECT`、`DATA_DEFECT`、`FLAKY`、`EXPECTED_CHANGE`、`UNKNOWN`。

## 如何使用

1. 阅读并遵循 `prompts/ai-test-failure-triage.md`。
2. 固定失败事实：命令、退出码、目标断言、实际结果、环境和运行身份。
3. 复现并收集差异证据：代码变更、依赖、数据、时序、重试记录。
4. 选择分类，说明依据、置信度和不能排除的替代解释。
5. 给出路由与最小下一步；不改测试、不修产品、不宣布通过。

## 参考文件

- 每次执行必须读取 `prompts/ai-test-failure-triage.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。

## 领域执行要点

1. **先固定失败：** 没有命令、退出码、目标断言和实际结果的“失败”只能记 `UNKNOWN`。
2. **分类要互斥：** 产品、测试、环境、数据、偶发、预期变更分别说明依据；不能一句“环境问题”带过。
3. **复现优先：** 能复现就记录次数、环境、种子和时序；不能复现标 `FLAKY` 或 `UNKNOWN`，不等于通过。
4. **不直接修：** 分诊只给路由；改测试/产品、放宽断言、跳过用例都属于未授权。
5. **证据边界：** 通过一次重跑不代表问题消失；旧日志不代表当前 commit。

## 核心约束

- 不修改代码/测试、不执行修复、不跳过用例、不宣布通过或发布。
- 不编造日志、退出码、环境、复现次数或根因。
- 归因不确定时用 `UNKNOWN` 并列替代解释，不能强行定性。
- 涉及生产、隐私或安全时使用脱敏日志与最小权限。

## 交付前自检

- [ ] 失败命令、退出码、目标断言、实际结果和运行身份已记录。
- [ ] 分类有证据、置信度和替代解释。
- [ ] 复现条件、次数和失败差异已说明。
- [ ] 路由、责任角色和最小下一步明确。
- [ ] 没有把分诊写成修复、通过或发布结论。

## 常见误区

- 失败就改断言，先让套件变绿。
- 把一次重跑通过当成问题消失。
- 不区分环境失败与业务断言失败。
- 用“偶发”掩盖可复现的产品缺陷。

## 最佳实践

- 用最小失败样本和差异对照固定归因。
- 每个分类都写“什么证据会推翻它”。
- 让修复/验证 Skill 直接消费 `TFT-##`，不重新猜失败原因。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/ai-test-failure-triage.md](prompts/ai-test-failure-triage.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
