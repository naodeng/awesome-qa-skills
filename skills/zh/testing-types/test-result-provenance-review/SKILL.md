---
name: test-result-provenance-review
description: Use this skill when test results, logs, or artifacts must be checked against the claimed commit, run, environment, time, and hash; triggers include 测试结果来源核验, 执行证据溯源, test result provenance review, and artifact provenance check.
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

# 测试结果来源核验（中文版）

## 何时使用

- 测试报告、日志或产物被用来证明某个 commit、版本或环境的结果，需要确认它们真的属于那次运行。
- 怀疑旧 commit 日志冒充新版本、run_id 不匹配、产物被替换或时间/环境不一致。
- 需要验证哈希、签名、CI job、runner 版本和触发来源是否互相绑定。
- 需要在报告或发布评审前，把“来源可信”与“结果是否通过”分开判断。

## 输出格式选项

- 默认输出 Markdown 与 `TPR-##` 合同；用户要求表格/JSON 时保留相同字段和判定枚举。
- 判定枚举：`PROVEN`、`STALE`、`UNBOUND`、`MISMATCH`、`INCONCLUSIVE`。

## 如何使用

1. 阅读并遵循 `prompts/test-result-provenance-review.md`。
2. 固定“主张”：哪个结果要证明哪个 commit/tree、run、环境和时间窗口。
3. 核对产物哈希、run_id、commit/tree、CI job、runner 版本、时间和环境。
4. 给出 `PROVEN` / `STALE` / `UNBOUND` / `MISMATCH` / `INCONCLUSIVE`，并说明证据与限制。
5. 只核验来源，不判断测试通过、不执行测试、不做完整性总评。

## 参考文件

- 每次执行必须读取 `prompts/test-result-provenance-review.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。

## 领域执行要点

1. **先固定主张：** 没有明确“证明哪个 commit/环境的什么结果”，就无法判断来源是否匹配。
2. **哈希优先：** 能重算就重算，记录算法与结果；不能重算时标 `UNBOUND` 或 `INCONCLUSIVE`。
3. **旧 commit 是 STALE：** 日志属于旧 commit/tree，即使内容“通过”也不能证明当前版本。
4. **身份一致性：** run_id、CI job、runner 版本、环境、时间窗口任一不匹配都要说明影响。
5. **只核验归属：** 来源可信不等于结果有效，也不等于断言有效或发布就绪。

## 核心约束

- 不执行测试、不修改产物、不判断 PASS/FAIL、不做证据链完整性和发布审批。
- 不编造哈希、commit、run_id、时间或环境。
- 无法读取或重算时使用 `UNBOUND`/`INCONCLUSIVE`，不能默认 `PROVEN`。
- 涉及生产、隐私或安全时使用脱敏产物与最小权限。

## 交付前自检

- [ ] 主张、目标 commit/tree、run、环境和时间窗口已明确。
- [ ] 哈希、run_id、CI job、runner、时间和环境逐项核对。
- [ ] 旧 commit、哈希不一致、身份缺失分别给出 STALE/MISMATCH/UNBOUND。
- [ ] 没有把来源 `PROVEN` 写成测试通过或发布批准。
- [ ] 剩余不确定性与最小补证动作已说明。

## 常见误区

- 看到报告标题或截图就认为属于当前版本。
- 不核对哈希，只看文件存在。
- 把旧 commit 的绿色日志当成新版本证据。
- 把来源核验结论外推到测试有效性或发布结论。

## 最佳实践

- 用 commit + run_id + 哈希 + 时间窗口四元组绑定证据。
- 对每条主张单独给出判定，不合并成“整体可信”。
- 让完整性评审直接消费 `TPR-##`，不再重复核验来源。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/test-result-provenance-review.md](prompts/test-result-provenance-review.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
