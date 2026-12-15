---
name: ai-bugfix-verification
description: Use this skill when an AI or human-AI defect fix must be verified end to end, covering pre-fix failing reproduction, post-fix pass evidence, neighboring regression tests, root-cause alignment, fix scope, and masking checks; triggers include AI 缺陷修复验证, 缺陷修复核验, AI bugfix verification, and bugfix verification review.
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

# AI 缺陷修复验证（中文版）

## 何时使用

- AI 或人机协作提交缺陷修复后，需要判断修复是否真实有效，而不只是“测试通过”。
- 需要确认同一复现在修复前稳定失败（RED）、修复后通过（GREEN），且邻近回归没有被破坏。
- 需要核对根因解释与修复变更是否一致、修复范围是否受控，以及是否通过删除或跳过断言、吞异常、mock 绕过等方式掩盖失败。
- 缺陷无法复现、环境不一致或缺少修复前后证据时，需要给出 `INCONCLUSIVE`，而不是直接判定已修复。
- 需要把缺陷修复验证与测试修复审查、根因分析、回归选择和发布审批分开。

## 输出格式选项

- 默认 Markdown + `ABF-##` 缺陷修复验证合同；表格或 JSON 保留相同字段。
- 判定枚举：`VERIFIED`、`PARTIAL`、`UNVERIFIED`、`INCONCLUSIVE`。
- 拒绝执行修复、修改测试、伪造验证或替代发布审批时输出 `NOT_RUN` 与未授权边界，保留合同并给出对应判定，不伪造通过。

## 如何使用

1. 阅读并遵循 `prompts/ai-bugfix-verification.md`。
2. 固定缺陷 ID、预期行为、复现输入、基线版本（base）与修复版本（head）、执行环境和权限。
3. 核对修复前 RED 证据、修复后同一复现的 GREEN 证据、邻近回归结果、根因解释与修复 diff。
4. 检查修复范围、测试真实性、是否掩盖失败、环境一致性和残余风险。
5. 给出 `ABF-##` 判定、证据锚点、缺口和最小补证；不执行修复、不改测试、不批准发布。
6. 只验证缺陷修复，不替代根因分析、测试修复审查、回归选择或发布审批。

## 参考文件

- 每次执行必须读取 `prompts/ai-bugfix-verification.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。
- 只有 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 存在且任务需要时才读取，不假设可选目录存在。

## 领域执行要点

1. **RED 先行：** 修复前必须有同一复现失败的可核对证据（命令、退出码、断言、日志或堆栈）；没有 RED 不能判 `VERIFIED`。
2. **GREEN 同源：** 修复后必须用同一复现输入和环境通过；更换用例、修改断言、缩小输入或更换环境的“通过”不算修复证据。
3. **回归：** 邻近模块、公共契约和错误路径的回归测试通过，且没有被删除、跳过、放宽或写成恒真。
4. **根因一致：** 根因解释与修复 diff 对应；只改表象、未触及根因或根因未验证时降级为 `PARTIAL` 或 `UNVERIFIED`。
5. **无掩盖：** 删除或注释失败断言、使用 `skip`/`xfail`、吞异常、只验证 mock、放宽期望、关闭检查都属于掩盖，按 `UNVERIFIED` 处理。
6. **范围受控：** 修复只涉及必要文件和依赖，无无关重构、未批准依赖或配置变更；越界至少按 `PARTIAL` 处理。
7. **环境与可重复：** 版本、配置、数据和执行命令固定；环境不一致或证据不可重复时不能判 `VERIFIED`。
8. **判定：** RED→GREEN→回归→根因→范围全部成立且证据充分 → `VERIFIED`；有可补证缺口但修复方向成立 → `PARTIAL`；掩盖失败、伪修复、缺少 RED 却声称通过、回归被破坏 → `UNVERIFIED`；无法复现、证据不足或环境不符 → `INCONCLUSIVE`。
9. **不越界：** 修复验证不等于发布批准，也不等于根因分析或测试资产质量的完整评审；证明责任始终在提供修复证据的一方。

## 核心约束

- 只验证，不执行修复、不应用补丁、不修改测试、不重跑未授权环境、不批准发布。
- 不编造复现、命令、退出码、日志、根因、回归结果或证据。
- 没有修复前 RED 或修复后 GREEN 时不能判 `VERIFIED`；无法复现不等于修复成功。
- 删除断言、跳过测试、放宽期望、吞异常或 mock 自证 → `UNVERIFIED`，即使报告“全部通过”。
- 修复范围越界、无关重构或未批准依赖变更 → 至少 `PARTIAL`。
- 不把缺陷修复验证写成根因分析、测试修复审查或发布批准。
- 被要求执行修复、修改测试或代为标记已验证时：输出 `NOT_RUN` 与未授权，保留 `ABF-##` 合同，不执行越权动作。
- 涉及生产、隐私或安全材料时按最小必要和脱敏处理。

## 交付前自检

- [ ] 缺陷 ID、预期行为、复现输入、base/head、环境和权限已固定。
- [ ] RED 与 GREEN 使用同一复现，命令、退出码、日志可核对。
- [ ] 邻近回归通过，且无删除、跳过、放宽、恒真或 mock 自证。
- [ ] 根因与修复 diff 一致，范围受控且无越界变更。
- [ ] 修复前与修复后的环境一致，证据可重复。
- [ ] 判定与证据一致，`VERIFIED`、`PARTIAL`、`UNVERIFIED`、`INCONCLUSIVE` 边界清楚。
- [ ] 没有执行修复、修改测试或批准发布，也没有编造证据。

## 常见误区

- 把修复后“测试通过”当作缺陷已修复，不看修复前 RED。
- 换一个更容易的用例或缩小输入让测试通过。
- 把删除断言、跳过测试或吞异常当成修复。
- 无法复现时直接判 `VERIFIED`。
- 只看缺陷路径，不跑邻近回归，也不看公共契约和错误路径。
- 让验证者替用户执行修复、改测试或批准发布。

## 最佳实践

- 用“缺陷 → RED 证据 → 修复 diff → GREEN 证据 → 回归 → 判定”链条驱动验证。
- 固定复现脚本与执行环境，保留命令、退出码和日志。
- 对根因解释与 diff 做逐项对照，并记录残余风险。
- 把缺陷修复验证与测试修复审查、根因分析、回归选择和发布审批分开记录。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/ai-bugfix-verification.md](prompts/ai-bugfix-verification.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
