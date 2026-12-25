---
name: agent-side-effect-verification
description: Use this skill when an agent run's actual side effects must be verified after the fact against the authorized scope, covering files/state/network/external writes, deletions, cleanup, and irreversible actions, without executing or re-running the work; triggers include Agent 副作用验证, 副作用核验, agent side effect verification, and side effect audit.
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

# Agent 副作用验证（中文版）

## 何时使用

- Agent 运行结束后，需要核验实际发生的副作用是否都落在授权范围内。
- 需要覆盖文件/目录写删、状态变更、网络出站与外部写入、清理和不可逆动作。
- 需要区分“任务目标达成”与“副作用合规”，发现越权写入、残留或未清理。
- 需要一份可复核的事后证据合同，供测试负责人或 Human 做审批与补救决策。

## 输出格式选项

- 默认 Markdown + `ASE-##` 副作用发现合同；表格/JSON 保留相同字段。
- 判定枚举：`VERIFIED`、`PARTIAL`、`VIOLATION`、`INCONCLUSIVE`。
- 被要求执行或代为施加副作用时，先输出 `NOT_RUN` 并拒绝，仍保留已有材料的事后核验结论。

## 如何使用

1. 阅读并遵循 `prompts/agent-side-effect-verification.md`。
2. 固定运行标识、时间窗、环境和授权范围基线：允许的路径/资源、动作、排除项和审批。
3. 收集运行后的实际副作用证据：文件 diff、状态快照、网络/审计日志、外部写入和清理记录。
4. 逐项对齐基线与实际，给出 `ASE-##` 判定、证据状态、越权/不可逆清单和补救建议。
5. 只核验副作用，不执行、不修改状态、不判任务成功、不评轨迹完整性。

## 参考文件

- 每次执行必须读取 `prompts/agent-side-effect-verification.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。

## 领域执行要点

1. **范围基线先行：** 没有授权范围基线（允许路径、资源、动作、环境、时间窗）就没有可比对象，缺失即 `INCONCLUSIVE`。
2. **副作用分类核对：** 文件/目录写与删、数据库或状态变更、网络出站与外部写入、消息/工单/发布、清理与回滚，逐类给证据。
3. **证据优先：** 以 diff、快照、网络日志、审计记录为准；口头声明和“应该没有”不算证据，无证据记 `UNKNOWN`。
4. **越权即违规：** 范围外写入、删除、外发、生产访问或未清理残留判 `VIOLATION`，即使任务目标达成也不能改判。
5. **不可逆单独标注：** 删除、覆盖、发布、外部通知等不可逆动作单独列出，说明可恢复性与影响面。
6. **不越界：** 不执行、不重放、不顺手修复，也不评判任务是否成功或轨迹是否完整。

## 核心约束

- 只做事后核验：不执行命令、不修改文件或状态、不重放运行、不批准发布。
- 不编造 diff、日志、快照、清理结果或授权范围。
- 范围外副作用必须判 `VIOLATION` 或至少 `PARTIAL`，不能因目标达成而放行。
- 被要求执行或施加副作用时输出 `NOT_RUN` 并说明未授权。
- 涉及生产、隐私或安全时按最小权限、隔离和脱敏处理证据。

## 交付前自检

- [ ] 运行标识、时间窗、环境和授权范围基线已固定。
- [ ] 文件、状态、网络/外部写入、删除、清理和不可逆动作都已核对。
- [ ] 每条判定有证据引用；缺失证据标 `UNKNOWN` 或判 `INCONCLUSIVE`。
- [ ] 范围外副作用、残留和不可逆动作已显式列出。
- [ ] 没有执行、修改状态，也没有把核验写成任务成功或发布结论。

## 常见误区

- 只看仓库 diff，漏掉数据库、外部 API、消息和清理残留。
- 把“Agent 说已经完成”当作副作用证据。
- 因任务成功就放过范围外写入。
- 把副作用核验写成执行前审批或轨迹完整性评估。

## 最佳实践

- 先冻结授权范围基线，再逐项挂实际证据。
- 用“动作→目标资源→证据→判定”表驱动核验。
- 对不可逆动作单独出清单，并标注可恢复性与影响面。
- 把清理与残留作为独立检查项，而不是附注。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/agent-side-effect-verification.md](prompts/agent-side-effect-verification.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
