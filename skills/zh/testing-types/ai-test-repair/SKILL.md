---
name: ai-test-repair
description: Use this skill when a triaged test failure needs a minimal, test-side repair proposal that preserves the original oracle; triggers include 测试修复, 断言修复建议, AI test repair, and test patch proposal.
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

# AI 测试修复（中文版）

## 何时使用

- 失败已分诊为测试侧问题（夹具、选择器、等待、隔离、数据准备、测试代码），需要提出最小修复方案。
- 需要明确“改什么、为什么、如何证明没有削弱 Oracle”。
- 有人想直接改断言/删用例/跳过用例来变绿，需要先给出合规替代方案。
- 分诊为产品缺陷时，需要把修复退回产品，而不是改测试迁就错误行为。

## 输出格式选项

- 默认 Markdown + `ATR-##` 修复建议合同；表格/JSON 保留相同字段。
- 修复类型枚举：`FIXTURE`、`SELECTOR`、`WAIT`、`ISOLATION`、`DATA_SETUP`、`TEST_CODE`、`NO_TEST_REPAIR`。

## 如何使用

1. 阅读并遵循 `prompts/ai-test-repair.md`。
2. 消费 `TFT-##` 分诊结论；产品缺陷不得用测试修改“修复”。
3. 定位最小测试侧改动，说明根因证据与替代方案。
4. 证明原始义务/Oracle/期望值保持不变，给出验证计划与风险。
5. 交付 `ATR-##` 建议；不应用补丁、不执行、不批准合并。

## 参考文件

- 每次执行必须读取 `prompts/ai-test-repair.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。

## 领域执行要点

1. **只修测试侧：** 产品缺陷、规格冲突或未知归因不得通过改测试解决，必须回退到产品/评审。
2. **Oracle 不变：** 原始业务断言、期望值和判定依据必须保留；放宽、删除、跳过、改成恒真都是禁止项。
3. **最小改动：** 优先夹具、选择器、等待、隔离、数据准备；不要重写整个测试或更换框架。
4. **可验证：** 修复建议必须包含“原失败仍能复现、修复后目标通过、回归与负控制通过、无跳过/无削弱”的验证计划。
5. **审批：** 所有补丁建议都是候选，应用前需 Human 或代码所有者批准。

## 核心约束

- 不应用补丁、不执行测试、不修改仓库、不批准合并或发布。
- 不把产品缺陷写成测试问题，不编造根因、日志或运行结果。
- 不通过放宽断言、删除用例、增加无条件跳过、改变 Oracle 或重试掩盖失败。
- 证据不足时给 `NO_TEST_REPAIR` 或 `UNKNOWN`，并说明需要的材料。

## 交付前自检

- [ ] 已引用分诊结论，并确认失败属于测试侧。
- [ ] 修复最小、根因有证据、替代方案已比较。
- [ ] 原始义务/Oracle/期望值保持不变或明确标为需审批变更。
- [ ] 验证计划覆盖原失败复现、目标通过、回归、负控制和跳过检查。
- [ ] 没有应用补丁、执行测试或批准合并。

## 常见误区

- 直接改期望值让测试通过。
- 增加重试或跳过掩盖不稳定。
- 把产品缺陷归因为夹具问题。
- 重写测试却说不清 Oracle 是否改变。

## 最佳实践

- 先写“不允许改什么”，再写最小改动。
- 用 diff 草案和验证计划让评审者能判断风险。
- 让 `test-repair-validation` 直接消费 `ATR-##` 做独立验证。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/ai-test-repair.md](prompts/ai-test-repair.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
