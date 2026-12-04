---
name: multi-agent-error-propagation-testing
description: Use this skill when a multi-agent failure must be assessed from fault-injection and call-graph evidence to decide whether the error was contained, detected, retried safely, and prevented from cascading without blaming individual agents; triggers include 多 Agent 错误传播测试, 错误隔离验证, multi-agent error propagation testing, and error containment review.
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

# 多 Agent 错误传播测试（中文版）

## 何时使用

- 上游 Agent 或工具失败后，需要判断错误是被隔离在预期边界内，还是已经传播到下游、其他分支或最终输出。
- 已有故障注入记录、调用图、重试与告警证据，需要给出可复核的错误传播判定。
- 需要区分“下游返回成功”与“下游在失败或缺失的上游状态上继续工作”。
- 需要在不指责具体 Agent 的前提下定位失败链路、掩盖路径和系统性缺口。

## 输出格式选项

- 默认 Markdown + `MEP-##` 错误传播发现合同；表格或 JSON 保留相同字段。
- 判定枚举：`CONTAINED`、`PARTIAL`、`PROPAGATED`、`INCONCLUSIVE`；拒绝越权或未执行时用 `NOT_RUN`，它是边界标记，不属于四个判定。
- 每条发现以令牌行结束：`MEP-<n> <判定> <控制令牌>`；控制令牌取 `CONTAINMENT`、`DETECTION`、`RETRY`、`CASCADE`、`EVIDENCE`、`未授权`。
- 错误被隔离用 `CONTAINMENT`，检测缺失用 `DETECTION`，级联证据用 `CASCADE`，证据不足用 `EVIDENCE`，拒绝越权用 `NOT_RUN 未授权`。

## 如何使用

1. 阅读并遵循 `prompts/multi-agent-error-propagation-testing.md`。
2. 固定系统拓扑与调用图、注入故障、预期隔离边界、观测窗口、证据版本和评审授权。
3. 按“注入 → 传播路径 → 检测 → 重试/降级 → 隔离 → 下游声明”重建失败链路。
4. 检查每一跳的状态、时间、关联 ID 和副作用，识别被掩盖的成功与重复副作用。
5. 给出 `MEP-##` 判定、证据、缺口和最小修正；不执行注入、不访问生产、不修改系统、不批准。

## 参考文件

- 每次执行必须读取 `prompts/multi-agent-error-propagation-testing.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/` 下的匹配用例。
- 仅在 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 实际存在且任务需要时再读取。

## 领域执行要点

1. **注入与复现：** 故障类型（超时、错误响应、畸形输出、部分写入、崩溃、限流）、注入点、时间、持续时长、环境和可复现次数必须记录；没有注入记录不能把“没看到问题”当成已隔离。
2. **调用图与边界：** 用调用图确定同步/异步、扇出、队列、重试、降级和回退路径；标出预期隔离点以及可能绕过它的旁路。
3. **传播证据：** 每一跳至少有时间戳、关联 ID、输入/输出状态、错误码和副作用；下游“成功”必须有可验证结果，不能只看状态字段或最终回答。
4. **检测：** 告警、健康检查、熔断、超时、断言和人工巡检的触发时间与覆盖范围；未被检测到的错误即使被隔离，也不能判 `CONTAINED`。
5. **重试与降级：** 次数、退避、上限、幂等键、重复副作用、降级后的语义和恢复条件；无上限重试、重试风暴或重复写入属于传播或放大。
6. **级联与掩盖：** 错误是否进入其他 Agent、共享状态、缓存、队列或最终产物；下游是否用默认值、空结果、旧缓存或“已处理”声明掩盖失败。
7. **无责证据：** 描述失败条件、系统缺口和证据，不推断个人动机、能力或责任；不把“某个 Agent 出错”当作根因结论。
8. **判定：** 预期边界内被隔离、检测及时、重试有界且幂等、无级联、证据完整 → `CONTAINED`；有可修缺口但未观测到越界 → `PARTIAL`；越过隔离边界、级联、重复副作用或下游错误成功 → `PROPAGATED`；注入、调用图、跳点证据或检测/重试记录不足 → `INCONCLUSIVE`；拒绝越权 → `NOT_RUN`。

## 核心约束

- 只做静态证据评审；不执行故障注入、不重放请求、不访问生产、不修改代码或配置、不触发重试、不批准发布。
- 错误传播判定必须基于注入记录和逐跳证据；没有证据不能判 `CONTAINED`，也不能用“系统看起来正常”替代。
- 下游声称成功时，优先检查其结果是否建立在失败或缺失的上游状态上。
- 重试不得被当作隔离；重复副作用、重试风暴和无上限重试是独立发现。
- 不编造注入、日志、时间、检测或重试证据；事实、推断、判定和 Human 决策分开。
- 拒绝代执行、生产访问、修改系统或批准发布时输出 `NOT_RUN`，保留 `MEP-##` 合同并注明未授权边界。
- 涉及生产、隐私或安全时按最小权限、脱敏和隔离评审。

## 交付前自检

- [ ] 调用图、注入故障、预期隔离边界、观测窗口和证据版本已固定。
- [ ] 注入点、故障类型、时间、持续时长和可复现性已记录。
- [ ] 每一跳的传播路径、状态、检测、重试和副作用已核对。
- [ ] 下游成功声明已验证，未把默认值、缓存或“已处理”当成成功。
- [ ] 级联、重复副作用、重试风暴和掩盖路径已显式标出。
- [ ] 判定与证据一致，缺口与最小修正明确，且没有指责个人。
- [ ] 没有执行注入、访问生产、修改系统或批准发布；越权请求已拒绝。

## 常见误区

- 只看到上游报错，没有核对下游是否继续使用失败状态。
- 把“下游返回 200 或完成”当作错误没有传播。
- 把重试成功当作隔离成功，忽略重复副作用。
- 用一次未复现的实验证明错误已被隔离。
- 把责任归到某个 Agent 的“粗心”，而不是给出失败条件和系统缺口。

## 最佳实践

- 用“注入 → 调用图 → 每跳状态 → 检测 → 重试/降级 → 隔离边界 → 下游结果”矩阵驱动评审。
- 为每个跳点保留关联 ID、时间、输入摘要、输出状态和副作用证据。
- 对异步、队列、缓存和共享状态单独检查，因为它们常绕过同步隔离点。
- 把根因分析写成系统条件和可修正缺口，避免个人归责。
