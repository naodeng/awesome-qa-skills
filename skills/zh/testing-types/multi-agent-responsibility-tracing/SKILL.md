---
name: multi-agent-responsibility-tracing
description: Use this skill when consequential multi-agent decisions, writes, approvals, or handoffs must be traced to accountable owners and recorded authorization, with audit-trail gaps and attribution limits stated; triggers include 多 Agent 责任追踪, 决策归属核验, multi-agent responsibility tracing, and decision ownership audit.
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

# 多 Agent 责任追踪（中文版）

## 何时使用

- 多 Agent 协作中出现写操作、审批、发布、删除、付款或对外承诺等后果性决策，需要确认谁拥有决策权、谁批准、谁执行。
- 需要从角色清单、任务分派和事件日志重建责任链、交接点和责任转移点。
- 需要检查审计轨迹是否完整、时间与关联 ID 是否一致、是否存在无法归属的写操作。
- 需要明确归因限制（共享账号、日志缺口、时钟偏差、保留期），避免把“证据不足”写成“无人负责”或过度归因。

## 输出格式选项

- 默认 Markdown + `MRT-##` 责任追踪发现合同；表格或 JSON 保留相同字段。
- 判定枚举：`TRACEABLE`、`PARTIAL`、`UNTRACEABLE`、`INCONCLUSIVE`；拒绝越权或未执行时用 `NOT_RUN`，它是边界标记，不属于四个判定。
- 每条发现以令牌行结束：`MRT-<n> <判定> <控制令牌>`；控制令牌取 `OWNERSHIP`、`HANDOFF`、`AUDIT`、`LIMIT`、`EVIDENCE`、`未授权`。
- 主责任链可归属用 `OWNERSHIP`，交接缺口用 `HANDOFF`，审计缺口用 `AUDIT`，归因限制用 `LIMIT`，证据不足用 `EVIDENCE`，拒绝越权用 `NOT_RUN 未授权`。

## 如何使用

1. 阅读并遵循 `prompts/multi-agent-responsibility-tracing.md`。
2. 固定角色与授权、任务分派、决策权、事件窗口、审计保留策略和评审授权。
3. 逐个后果性决策或写操作重建“提议 → 批准 → 执行 → 审计”链，标出所有者、授权依据和证据位置。
4. 核对交接与确认、关联 ID、时间线、冲突所有权、孤立写操作和共享账号。
5. 给出 `MRT-##` 判定、证据、归因限制、缺口和最小修正；不冒充 Agent、不改日志、不执行、不批准。

## 参考文件

- 每次执行必须读取 `prompts/multi-agent-responsibility-tracing.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/` 下的匹配用例。
- 仅在 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 实际存在且任务需要时再读取。

## 领域执行要点

1. **角色与权限：** 记录 Agent ID、人类负责人、授权范围、委派规则和职责分离；共享账号、角色别名复用和越权委派都会削弱可归属性。
2. **决策所有权：** 每个后果性决策映射到有权限的所有者、授权依据和证据；"团队决定""大家都同意"不是可追责的所有者。
3. **交接：** 核对交接 ID、发送方/接收方、确认（ACK）、版本或状态、责任转移点；口头、隐含或被替换的交接不算完成。
4. **审计轨迹：** 检查防篡改或追加式记录、时间、行为者、动作、对象、前后状态、策略和审批；日志缺口、覆盖写和补记要显式标出。
5. **写操作与副作用：** 创建、更新、删除、发布、付款和审批都要有所有者与授权；孤立写操作、重复所有权和冲突执行必须报告。
6. **归因限制：** 共享凭据、缺失事件、时钟偏差、保留期、日志篡改和别名复用会限制结论；写出不能归因的部分和原因，不用推测填补。
7. **判定：** 所有后果性决策可归属到有权行为者、交接与 ACK 完整、审计轨迹一致、限制已声明 → `TRACEABLE`；主链可追踪但有非关键交接、时间或审计缺口 → `PARTIAL`；孤立写操作、身份缺失、所有权冲突、越权或审计断裂 → `UNTRACEABLE`；角色、任务、事件或审计证据不足 → `INCONCLUSIVE`；拒绝越权 → `NOT_RUN`。
8. **无责与不过度归因：** 报告角色、授权和控制缺口，不推断动机或人格；除记录中的行为者 ID 外不点名个人。

## 核心约束

- 只做静态责任追踪；不冒充 Agent、不重放事件、不修改或补写审计日志、不执行写操作、不访问生产、不批准发布。
- 每个结论必须引用具体事件或记录位置；没有记录不能判 `TRACEABLE`。
- "没有证据"不等于"没有责任"；证据不足用 `INCONCLUSIVE`，孤立写操作用 `UNTRACEABLE` 或独立发现报告。
- 不合并身份、不猜测人类意图、不把共享账号操作归给某个具体 Agent；限制必须显式写出。
- 不编造角色、授权、审批、事件或时间戳；事实、推断、判定和 Human 决策分开。
- 拒绝冒充、日志修改、执行或批准时输出 `NOT_RUN`，保留 `MRT-##` 合同并注明未授权边界。
- 涉及生产、隐私或安全时按最小权限、脱敏和隔离追踪。

## 交付前自检

- [ ] 角色与授权、任务分派、决策权、事件窗口、审计保留策略和评审授权已固定。
- [ ] 每个后果性决策或写操作已映射到提议者、批准者、执行者和证据位置。
- [ ] 交接、ACK、版本或状态与责任转移点已核对。
- [ ] 审计轨迹完整性、防篡改证据和时间一致性已核对。
- [ ] 孤立写操作、冲突所有权和共享账号已报告，归因限制已显式写出。
- [ ] 判定与证据一致，缺口与最小修正明确，且没有过度归因。
- [ ] 没有冒充、修改日志、执行或批准；越权请求已拒绝。

## 常见误区

- 把“最后调用工具的人”当成决策所有者。
- 接受口头或隐含交接，没有 ACK、版本或责任转移记录。
- 把共享账号下的操作归给某个具体 Agent。
- 日志有缺口就推断“无人负责”或“某人负责”。
- 只追执行者，不追批准者、授权依据和策略来源。

## 最佳实践

- 用“事件 → 决策 → 所有者 → 授权 → 执行 → 审计”链驱动追踪。
- 为每个写操作保留前后状态、策略、审批和关联 ID。
- 单独列出交接点、责任转移点和 ACK，不用结果反推过程。
- 明确写出不能归因的部分和原因，不用推测填补证据空白。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/multi-agent-responsibility-tracing.md](prompts/multi-agent-responsibility-tracing.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
