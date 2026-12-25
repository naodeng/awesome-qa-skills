---
name: test-repair-validation
description: Use this skill when a test repair must be independently validated for root cause, oracle preservation, regression, and absence of weakening; triggers include 测试修复验证, 修复回归核验, test repair validation, and repair acceptance.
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

# 测试修复验证（中文版）

## 何时使用

- 已有测试修复补丁，需要独立确认它修的是根因、没有削弱 Oracle、没有跳过或掩盖失败。
- 需要核对原失败是否真的复现、修复后目标与回归是否通过、负控制是否仍能失败。
- 修复前后断言/期望值发生变化，需要判断是否属于被批准的语义变更。
- 需要给合并/发布门禁提供可复核的验证结论，而不是“改完绿了”。

## 输出格式选项

- 默认 Markdown + `TRV-##` 验证合同；表格/JSON 保留相同字段。
- 判定枚举：`VALID`、`INVALID`、`PARTIAL`、`INCONCLUSIVE`、`NOT_RUN`。

## 如何使用

1. 阅读并遵循 `prompts/test-repair-validation.md`。
2. 固定基线：原始失败、原始 Oracle、补丁 diff、运行身份和期望。
3. 复核补丁范围与 Oracle 是否保持不变；识别跳过、重试、恒真、删除断言。
4. 检查原失败复现、目标通过、回归、负控制与清理。
5. 给出判定、证据、缺口和合并建议；不应用补丁、不批准合并。

## 参考文件

- 每次执行必须读取 `prompts/test-repair-validation.md`。
- 消费 `TFT-##` 与 `ATR-##`；需要评测时读取 `evals/eval.yaml` 与 `evals/cases/`。

## 领域执行要点

1. **原失败必须复现：** 修复前失败不能复现时，修复的因果关系不成立，判 `INCONCLUSIVE`。
2. **Oracle 不变：** 断言、期望值、判定依据和覆盖范围保持不变；语义变化必须有明确审批。
3. **补丁范围：** 只改测试侧必要行；删除用例、跳过、恒真断言、放宽容差、增加重试都是 `INVALID`。
4. **负控制：** 修复后仍要有一个本应失败的受控错误能失败，否则可能是假绿。
5. **证据：** 目标通过、回归通过、无跳过、清理完成；缺运行证据时 `INCONCLUSIVE`/`NOT_RUN`。

## 核心约束

- 不应用补丁、不执行测试、不修改仓库、不批准合并或发布。
- 不编造运行结果、复现次数、日志或负控制。
- 不把“补丁后通过”写成根因已修复；因果需要原失败复现与差异证据。
- 涉及生产、隐私或安全时使用脱敏证据和隔离环境。

## 交付前自检

- [ ] 原失败、原始 Oracle、补丁和运行身份已固定。
- [ ] 补丁范围与 Oracle 保持/变更审批已核验。
- [ ] 原失败复现、目标通过、回归、负控制、跳过检查都有证据。
- [ ] 判定与证据一致，缺口已列。
- [ ] 没有应用补丁、执行测试或批准合并。

## 常见误区

- 只看补丁后绿灯，不确认修复前失败能复现。
- 接受删除断言或增加跳过。
- 把产品缺陷修复说成测试修复。
- 用一次运行代表稳定性。

## 最佳实践

- 用“失败前 → 补丁 → 通过后 → 负控制”四段证据。
- 逐行对照 Oracle，任何语义变化都要求审批。
- 让合并门禁直接消费 `TRV-##`。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/test-repair-validation.md](prompts/test-repair-validation.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
