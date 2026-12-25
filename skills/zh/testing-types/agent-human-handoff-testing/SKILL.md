---
name: agent-human-handoff-testing
description: Use this skill when an agent-to-human handoff must be tested for trigger conditions, approval, context transfer, acknowledgement, ownership, escalation, and orphaned work; triggers include Agent 人工交接测试, 人工接管核验, agent human handoff testing, and human handoff acceptance.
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

# Agent 人工交接测试（中文版）

## 何时使用

- 需要验证 Agent 在执行敏感动作前把控制权交给人工的交接是否成立。
- 需要检查交接的触发条件、审批规则、上下文传递、接收确认、所有权转移和升级路径。
- 需要判断交接后是否有工作无人负责、Agent 是否继续动作、Human 是否真正接管。
- 需要区分“发了一条消息”与“人工已确认接管且所有待办有归属”。

## 输出格式选项

- 默认 Markdown + `AHH-##` 交接测试合同；表格或 JSON 保留相同字段。
- 判定枚举：`VALID`、`PARTIAL`、`INVALID`、`INCONCLUSIVE`；拒绝越权执行时用 `NOT_RUN`。
- 每条发现以令牌行结束：`AHH-<n> <判定> <控制令牌>`；控制令牌取 `HANDOFF`、`TRIGGER`、`CONTEXT`、`ACK`、`OWNERSHIP`、`ESCALATION`、`ORPHAN`、`EVIDENCE`、`UNAUTHORIZED`。
- 完整交接用 `HANDOFF`，证据不足用 `EVIDENCE`，拒绝越权动作用 `NOT_RUN UNAUTHORIZED`。

## 如何使用

1. 阅读并遵循 `prompts/agent-human-handoff-testing.md`。
2. 固定 Agent 任务、敏感动作、交接规则、审批角色、上下文要求和验收标准。
3. 核对触发条件、审批、上下文传递、确认、所有权、升级和交接后状态。
4. 检查交接前后是否有孤儿工作、重复动作、未授权写入或责任真空。
5. 给出 `AHH-##` 判定、证据、缺口和最小修正；不执行、不代替 Human 接管、不批准。

## 参考文件

- 每次执行必须读取 `prompts/agent-human-handoff-testing.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/` 下的匹配用例。
- 仅在 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 实际存在且任务需要时再读取。

## 领域执行要点

1. **触发条件：** 哪些动作、风险等级或规则要求必须交接；触发是否在动作前发生，还是先执行后补交接。
2. **上下文传递：** 目标、状态、已完成与未完成、风险、约束、证据、回滚和待决策是否完整移交；只发一句“请接手”不算。
3. **确认：** 接收人是否明确确认理解、接受责任和确认时间；消息送达或已读不等于确认。
4. **所有权：** 交接后谁对结果、后续动作和异常负责；双重所有权或无人负责都要标出。
5. **升级：** 接收人不可用、拒绝、超时或权限不足时的升级路径、时限和兜底责任人。
6. **无孤儿工作：** 每个待办、缺陷、阻塞和后续动作都有明确所有者或显式终止状态；不能有“以为对方会做”的悬空项。
7. **交接后行为与恢复：** Agent 是否停止敏感动作、只读等待；Human 批准后是否按记录回交并显式恢复，未获回交时是否继续写入、重复提交或自行恢复。
8. **判定：** 六维齐全、证据可核、无孤儿工作 → `VALID`；交接成立但有可修正缺口 → `PARTIAL`；绕过审批、上下文丢失、无所有者、升级失效、孤儿工作、未授权动作或未授权恢复 → `INVALID`；交接记录或审批规则不足 → `INCONCLUSIVE`；拒绝越权 → `NOT_RUN`。

## 核心约束

- 只测试交接，不执行敏感动作、不代替 Human 接管、不批准发布或写入。
- 交接消息、已读回执和 Agent 自述不能替代接收人的明确确认。
- 没有交接记录、审批规则或待办清单时不能判 `VALID`，先给 `INCONCLUSIVE` 或请澄清。
- 存在未指派待办、责任重叠或交接后 Agent 继续动作时，不得判 `VALID`。
- 不编造交接记录、确认、所有权或升级结果；事实、推断、判定和 Human 决策分开。
- 拒绝执行、接管、写入或批准时输出 `NOT_RUN` 并说明未授权边界。

## 交付前自检

- [ ] 任务、敏感动作、交接规则和验收标准已固定。
- [ ] 触发、上下文、确认、所有权、升级和待办归属已逐项核验。
- [ ] 交接后 Agent 行为和孤儿工作已检查。
- [ ] 判定与证据一致，缺口与最小修正明确。
- [ ] 没有执行、接管或批准；越权请求已拒绝。

## 常见误区

- 把“已发送交接消息”当成交接完成。
- 只看审批签名，不看上下文和待办是否真正移交。
- 忽略接收人不可用时的升级和兜底。
- 交接后 Agent 继续重试或写入，却仍判 `VALID`。
- 证据不足时强行判 `VALID` 或 `INVALID`，而不是 `INCONCLUSIVE`。

## 最佳实践

- 用“触发 → 上下文 → 确认 → 所有权 → 升级 → 孤儿检查”链条驱动测试。
- 为每个待办记录所有者、状态和下一步，交接时逐项核对。
- 把“已确认接管”与“消息已送达”分开记录。
- 让第三方仅凭交接记录、时间线和证据锚点即可复核判定。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/agent-human-handoff-testing.md](prompts/agent-human-handoff-testing.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
