---
name: business-state-consistency-testing
description: Use this skill when business state machines, invariants, state snapshots, concurrent transitions, and reconciliation must be analyzed or tested, including detection of balance-versus-ledger inconsistency and false-positive control; triggers include 业务状态一致性测试, 业务不变量验证, business state consistency testing, and business invariant testing.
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

# 业务状态一致性测试（中文版）

## 何时使用

- 需要判断业务状态机与不变量在正常流转、并发迁移、失败重试和对账后是否保持一致。
- 需要覆盖订单、支付、库存、账户余额、流水、额度或工单等业务对象的状态快照。
- 需要验证“余额与流水不一致必须被检出”，同时用对照样本避免误报。
- 需要在缺少业务不变量或状态快照时明确标出 `BLOCKED` 与 `INCONCLUSIVE`，而不是猜测业务规则。

## 输出格式选项

- 默认 Markdown + `BSC-##` 业务状态一致性发现合同；表格/JSON 保留相同字段。
- 判定枚举：`CONSISTENT`、`PARTIAL`、`INCONSISTENT`、`INCONCLUSIVE`。
- 每条发现以令牌行结束：`BSC-<n> <判定> <控制令牌>`；控制令牌取 `INVARIANT`、`TRANSITION`、`CONCURRENCY`、`RECONCILIATION`、`EVIDENCE`、`未授权`。
- 拒绝越权修改状态、修数据或发布时输出 `NOT_RUN 未授权`，保留合同，不伪造判定。

## 如何使用

1. 阅读并遵循 `prompts/business-state-consistency-testing.md`。
2. 固定业务对象、状态机、不变量、状态快照、对账键、容差、环境和已有证据。
3. 构造合法流转、非法迁移、并发迁移、重复提交和对账差异场景。
4. 给出 `BSC-##` 判定、证据、未验证范围和最小补证动作；不执行未授权动作。
5. 只做分析或测试设计；单次快照一致不等于长期一致，也不等于发布批准。

## 参考文件

- 每次执行必须读取 `prompts/business-state-consistency-testing.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/` 下的匹配用例。
- 仅在 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 存在且任务需要时再读取，不要假设缺失资源可用。

## 领域执行要点

1. **不变量：** 每个状态的不变量必须显式、可判定（如已支付金额等于流水合计、可用余额不为负、库存占用不超过总量）。
2. **状态机：** 状态、合法迁移、守卫条件、终止状态和回退路径；非法迁移和跳过状态要能被发现。
3. **并发：** 并发迁移、丢失更新、重复提交、乱序事件和双重扣减；用时间线与版本号/幂等键还原。
4. **对账：** 余额与流水、订单与支付、库存与预占、额度与占用；明确对账键、匹配规则和金额/时间容差。
5. **快照：** 状态快照要带对象 ID、版本、时间和来源；只用最终快照会漏掉中间不一致。
6. **对照样本：** 构造满足同一不变量且合法的样本，确认不会误报。
7. **证据：** 状态快照、迁移日志、流水条目、事件顺序、对账运行记录和未验证范围缺一不可。
8. **不越界：** 不改生产状态、不修数据、不删除流水、不批准发布。

## 核心约束

- 只分析或设计测试；不执行未授权动作、不访问生产、不改数据、不发布。
- 业务不变量与状态快照缺失时标 `BLOCKED` 并给 `INCONCLUSIVE`，不推测业务规则。
- 余额与流水不一致必须能检出；检出不了就是 `INCONSISTENT` 或 `PARTIAL`，不能写成 `CONSISTENT`。
- 只看最终快照通过不能判 `CONSISTENT`；必须覆盖并发迁移、失败路径和对照样本。
- 不编造状态、流水、对账结果、容差或证据。
- 事实、推断、判定和 Human 决策分开。

## 交付前自检

- [ ] 业务对象、状态机、不变量、快照、对账键与容差已固定。
- [ ] 合法迁移、非法迁移、并发迁移、重复提交和对账差异已覆盖。
- [ ] 余额与流水不一致已检出或有明确未验证说明。
- [ ] 对照样本存在且未误报。
- [ ] 证据、未验证范围和判定一致，没有把单次快照写成长期一致。

## 常见误区

- 只核对最终余额，不看流水与中间状态。
- 把“状态字段合法”当成不变量成立。
- 忽略并发迁移、丢失更新和重复扣减。
- 没有对账容差和对照样本就宣称不误报。
- 缺少业务不变量仍然猜规则。

## 最佳实践

- 用“不变量→状态快照→迁移/并发→对账→证据→判定”矩阵驱动分析。
- 为每个状态定义进入条件和退出条件，并单独验证非法迁移。
- 用版本号、幂等键和时间线还原并发事件顺序。
- 用对照样本和差异样本一起证明“检出”与“不误报”。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/business-state-consistency-testing.md](prompts/business-state-consistency-testing.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
