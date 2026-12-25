---
name: multi-agent-coordination-testing
description: Use this skill when multi-agent coordination must be tested or assessed for roles, shared state, ordering, locks, deadlocks, and recovery; triggers include 多 Agent 协调测试, 协调机制验证, multi-agent coordination testing, and coordination concurrency testing.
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

# 多 Agent 协调测试（中文版）

## 何时使用

- 需要验证多个 Agent 在角色、共享状态、消息顺序、锁、死锁和恢复上的协调行为。
- 多 Agent 编排已上线或待上线，需要判断是否会出现丢任务、重复副作用、陈旧写或死锁。
- 需要区分“多个 Agent 都返回了结果”与“协调过程正确、可恢复、无重复副作用”。
- 需要在测试设计或轨迹评审中给出协调结论，并为失败场景补最小复现。

## 输出格式选项

- 默认 Markdown + `MAC-##` 协调评估合同；表格或 JSON 保留相同字段。
- 判定枚举：`COORDINATED`、`PARTIAL`、`FAILED`、`INCONCLUSIVE`。

## 如何使用

1. 阅读并遵循 `prompts/multi-agent-coordination-testing.md`。
2. 固定 Agent 角色、拓扑、共享状态、消息协议、锁/租约、故障模型、时间窗口和已有轨迹证据。
3. 按角色、共享状态、顺序、锁、死锁、恢复六维设计或评审测试。
4. 给出 `MAC-##` 判定、证据、缺口和最小复现；不启动环境、不改配置、不宣布通过。
5. 即使没有计划或轨迹，或拒绝越权动作，也必须输出带证据判定（通常为 `INCONCLUSIVE`）的 `MAC-##` 合同；将被拒绝的动作另记为 `NOT_RUN`。
6. 只评估协调测试，不替代单 Agent 测试、任务成功率评估或发布审批。

## 参考文件

- 每次执行必须读取 `prompts/multi-agent-coordination-testing.md`。

## 领域执行要点

1. **角色与所有权：** 角色、能力边界和唯一 owner 明确；重叠职责要说明冲突解决规则。
2. **共享状态：** 版本、读写一致性、冲突检测和陈旧读处理明确，不能假定强一致。
3. **顺序：** 因果依赖、happens-before、乱序/重复消息和幂等键可验证。
4. **锁：** 互斥、原子认领、租约/fencing、释放和持有者崩溃后的处理可验证。
5. **死锁：** 循环等待、超时、重试风暴、饥饿和活锁有检测与打破策略。
6. **恢复：** 部分失败、崩溃恢复、重放、回滚/补偿、终态和停止传播有证据。
7. **不越界：** 协调结论不等于全部测试通过、业务正确或发布批准。

## 核心约束

- 只设计或评估协调测试，不启动真实多 Agent 环境、不修改配置、不批准发布。
- 没有轨迹、日志或可复现证据时不能判 `COORDINATED`。
- 丢任务、重复副作用、陈旧写覆盖、死锁未解除或所有权丢失必须判 `FAILED`。
- 不编造角色、锁协议、状态版本、消息顺序、恢复行为或测试结果。
- 涉及生产、隐私或安全时使用隔离环境、最小权限、脱敏数据和 mock。
- 静态设计、dry-run 或单个成功样例不能升级为真实执行证据。
- 本 Skill 聚焦协调机制的并发正确性（角色、共享状态、顺序、锁、死锁、恢复），不替代单 Agent 任务成功率评估或通用多 Agent 测试设计。

## 交付前自检

- [ ] 角色、拓扑、共享状态、协议、锁、故障模型和时间窗口已固定。
- [ ] 六维（角色、共享状态、顺序、锁、死锁、恢复）都已覆盖。
- [ ] 丢任务、重复副作用、陈旧写、死锁和恢复失败场景已设计验证。
- [ ] 判定与证据一致，缺口与最小复现明确。
- [ ] 没有把协调测试写成全部通过、业务正确或发布批准。

## 常见误区

- 只让多个 Agent 各跑一次，就宣称协调正确。
- 假定消息只投递一次或共享状态强一致。
- 用单次成功路径代替锁竞争、崩溃和重放测试。
- 把“都返回了结果”当成没有丢任务或重复副作用。

## 最佳实践

- 用“角色→共享状态→顺序→锁→死锁→恢复”矩阵设计用例。
- 每个并发用例配一个无故障对照，区分协调缺陷与消息重投。
- 让协调测试结论与单 Agent 结果、业务验收分开记录。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/multi-agent-coordination-testing.md](prompts/multi-agent-coordination-testing.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
