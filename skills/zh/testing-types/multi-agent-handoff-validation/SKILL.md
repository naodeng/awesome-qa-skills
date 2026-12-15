---
name: multi-agent-handoff-validation
description: Use this skill when a handoff between agents must be validated against its schema, versions, critical constraints, and acknowledgement before the downstream agent proceeds; triggers include 多 Agent 交接验证, 交接合同校验, multi-agent handoff validation, and handoff schema validation.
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

# 多 Agent 交接验证（中文版）

## 何时使用

- 上游 Agent 把任务、约束、上下文、产物或状态交给下游 Agent，需要判定这次交接是否可以安全接收。
- 需要核对交接 schema、必填字段、版本兼容、确认（ACK）记录和关键约束是否完整。
- 需要发现遗漏关键约束、陈旧版本、未确认或被替换的交接，并阻断下游继续。
- 只做静态交接验证，不发送交接、不重放消息、不执行下游任务。

## 输出格式选项

- 默认 Markdown + `MAH-##` 发现合同；表格、JSON、CSV 保留相同字段。
- 判定枚举：`VALID`、`PARTIAL`、`INVALID`、`INCONCLUSIVE`。
- 拒绝越权或验证未执行时输出 `NOT_RUN`，它是边界标记，不属于四个判定。
- 每条交接单独判定，再报告交接门禁（`OPEN`、`BLOCKED`、`CONDITIONAL`）与总判定。

## 如何使用

1. 阅读并遵循 `prompts/multi-agent-handoff-validation.md`。
2. 固定交接 schema 与版本、上下游记录、ACK 规则、关键约束清单和验证授权。
3. 逐项检查字段完整性/类型、关键约束、版本兼容、ACK 绑定和可追踪性。
4. 给出 `MAH-##` 判定、证据、门禁状态、缺口和最小修正；缺失关键约束必须阻断。
5. 只验证交接，不发送、不重放、不执行下游任务、不批准。

## 参考文件

- 每次执行必须读取 `prompts/multi-agent-handoff-validation.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/` 下的匹配用例。

## 领域执行要点

1. **schema 与字段：** 核对必填/可选字段、类型、枚举和引用可解析性；未知或含义不明的字段记为缺口。
2. **关键约束：** 授权范围、任务目标、验收标准、停止条件、回滚/隔离要求、环境与数据边界必须显式传递；缺失即阻断。
3. **版本：** schema 版本、任务/契约版本、产物版本和共享状态版本；跨版本要说明兼容或迁移，陈旧交接不能当成新交接。
4. **确认（ACK）：** ACK 必须绑定交接 ID、版本/内容指纹和接收方；无 ACK、ACK 早于内容、ACK 与使用版本不一致都不算确认。
5. **可追踪：** sender/receiver、correlation、父任务、责任转移点和时间线；重复、重试和被替换的交接要标出。
6. **判定与门禁：** 关键项全部满足且版本/ACK 一致 → `VALID`；非关键缺口可修 → `PARTIAL`；关键约束缺失、关键版本不符、ACK 缺失或错版、越权 → `INVALID` 且门禁 `BLOCKED`；材料不足 → `INCONCLUSIVE`。

## 核心约束

- 只判定这次交接；不替代下游任务结果评估、整体工作流评估或发布审批。
- 只做静态验证；不发送、不重放、不修改交接或下游状态、不执行任务、不批准。
- 缺失关键约束必须阻断下游，不能因“内容大致完整”放行。
- ACK 必须是可定位的记录，不能由上游声明或下游口头推测代替。
- 不编造字段、版本、ACK、证据或授权。
- 涉及生产、隐私或安全时按最小权限、脱敏和隔离验证。

## 交付前自检

- [ ] 交接 schema、版本、上下游记录、ACK 规则和关键约束清单已固定。
- [ ] 字段、关键约束、版本、ACK 和可追踪性已逐项检查。
- [ ] 缺失关键约束的交接已标 `INVALID`/`BLOCKED`，并说明阻断下游的理由。
- [ ] 判定、证据、门禁、缺口和最小修正一致。
- [ ] 没有发送、重放、执行或批准任何动作。

## 常见误区

- 只数字段数量，不检查关键约束是否被显式传递。
- 把“下游说收到了”当成 ACK。
- 忽略 schema 版本或共享状态版本不一致。
- 因为上游产出看起来完整就放行，跳过确认和版本绑定。

## 最佳实践

- 用“schema 字段 × 关键性 × 证据 × 版本 × ACK”矩阵驱动验证。
- 为每条关键约束保留来源和下游接收证据。
- 把交接门禁与后续工作流评估分开记录，避免交接通过被当成任务成功。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/multi-agent-handoff-validation.md](prompts/multi-agent-handoff-validation.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
