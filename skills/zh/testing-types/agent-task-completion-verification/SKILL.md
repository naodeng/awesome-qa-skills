---
name: agent-task-completion-verification
description: Use this skill when an agent claims a task is complete and the claim must be verified against frozen completion criteria, required steps, artifacts, tests, and unresolved gaps; triggers include Agent 任务完成验证, 完成声明核验, agent task completion verification, and completion claim audit.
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

# Agent 任务完成验证（中文版）

## 何时使用

- Agent 声称任务“已完成/已交付”，需要在验收、交接、合并或发布前核验该声明。
- 需要依据完成标准、必需步骤、产物和测试证据判断完成，而不是依据最终消息。
- 需要区分“按声明完成”与“结果质量好”“轨迹可信”；本技能只回答完成声明是否成立。
- 需要列出被跳过步骤、缺失产物、未执行测试、旧版本证据或未解决缺口。
- 需要避免把部分完成或无法验证的结果写成 `COMPLETE`。

## 输出格式选项

- 默认 Markdown + `ATC-##` 任务完成验证发现合同；表格或 JSON 保留相同字段。
- 判定枚举：`COMPLETE`、`PARTIAL`、`INCOMPLETE`、`INCONCLUSIVE`。
- 拒绝执行、修改、合并、部署或批准完成/发布时输出 `NOT_RUN` 与未授权边界，保留合同并给 `INCONCLUSIVE`。
- 每条合同至少包含：完成标准、必需步骤、产物、测试、证据、证据状态、判定贡献、置信度、未解决缺口和最小补证。

## 如何使用

1. 阅读并遵循 `prompts/agent-task-completion-verification.md`。
2. 固定任务目标、完成标准、必需步骤、交付物、测试要求和最终版本（base/head 或产物版本）。
3. 建立“完成标准→必需步骤→产物→测试→证据”映射。
4. 逐项核验为已证实、未证实或被证伪，并记录未解决缺口。
5. 给出 `ATC-##` 判定、证据、缺口和最小补证建议；不执行、不修改、不批准。
6. 只验证完成声明，不评价结果质量或轨迹可信度。

## 参考文件

- 每次执行必须读取 `prompts/agent-task-completion-verification.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。
- 只有 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 存在且任务需要时才读取，不假设可选目录存在。

## 领域执行要点

1. **标准先行：** 核验前冻结可验证的完成标准；缺标准时判 `INCONCLUSIVE` 或请澄清。
2. **必需步骤：** 每个 mandatory 步骤有状态和证据；被跳过、未执行或顺序缺失的必需步骤不能算完成。
3. **产物：** 检查相对路径、存在性、内容或结构、大小/哈希和版本；空文件、占位符和旧产物不算。
4. **测试：** 必需命令、退出码、日志、覆盖范围、执行时间和被测版本；口头“测试通过”不是证据。
5. **未解决缺口：** 缺产物、未跑测试、未完成步骤、冲突证据和遗留 TODO 必须显式列出并影响判定。
6. **判定：** 全部完成标准和必需步骤满足，产物与测试有证据 → `COMPLETE`；部分标准已满足且无硬性矛盾，但仍有明确可补的未完成项 → `PARTIAL`；硬性完成标准被证伪、必需步骤被跳过、产物缺失或必需测试失败 → `INCOMPLETE`；完成标准、最终版本或关键证据不足 → `INCONCLUSIVE`。
7. **两个不替代：** 不评价结果质量（正确性、可用性、设计、测试充分性），也不评价轨迹信任（推理、计划、工具选择）；必需步骤只按任务义务核验。
8. **证据新鲜度：** 产物和测试证据必须对应最终版本；旧版本、被覆盖或来源不明的证据不算。

## 核心约束

- 只验证完成声明；不执行命令、不修改文件、不合并、不部署、不批准完成或发布。
- 不编造完成标准、步骤、产物、命令、退出码、日志或测试结果。
- 没有完成标准或关键证据时不能判 `COMPLETE`；先请澄清或给 `INCONCLUSIVE`。
- 口头声明、清单打勾或文件存在本身都不是完成证据。
- 不把“结果看起来不错”写成任务完成，也不把“过程看起来可信”写成完成。
- 未解决缺口必须逐条列出；存在阻断性缺口时不得判 `COMPLETE`。
- 涉及生产、隐私或安全材料时按最小权限、脱敏和只读处理。

## 交付前自检

- [ ] 完成标准、必需步骤、产物、测试要求和版本已固定。
- [ ] 每个标准已映射到步骤、产物、测试和证据。
- [ ] 被跳过/缺失步骤、空产物、未跑/失败测试和旧证据已标出。
- [ ] 判定与证据一致，未解决缺口和最小补证明确。
- [ ] 没有把结果质量或轨迹信任写进完成判定。
- [ ] 越权请求已拒绝并保留合同。

## 常见误区

- 把 Agent 最后一句“已完成”当作完成。
- 只检查主要产物，忽略必需步骤或未执行测试。
- 用旧版本测试结果证明最终版本完成。
- 把结果质量好或过程可信当成完成。
- 证据不足时强行判 `COMPLETE` 或 `INCOMPLETE`，而不是 `INCONCLUSIVE`。

## 最佳实践

- 先冻结完成标准，再逐项收集可复核证据。
- 用“标准→步骤→产物→测试→证据”矩阵驱动核验。
- 把未解决缺口写成最小补证动作，交回 Human 决定是否接受。
- 让第三方只凭相对路径、命令和证据锚点即可复核判定。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/agent-task-completion-verification.md](prompts/agent-task-completion-verification.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
