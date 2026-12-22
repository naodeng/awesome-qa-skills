---
name: cross-system-e2e-testing
description: Use this skill when a multi-system end-to-end flow must be verified across contracts, identity propagation, data handoff, timing, compensation, and observability, with per-hop evidence and a blocking verdict; triggers include 跨系统端到端测试, 多系统链路验证, 跨系统契约与数据交接, cross-system e2e testing, and multi-system end-to-end testing.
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

# 跨系统端到端测试（中文版）

## 何时使用

- 需要验证一条跨多个系统的端到端链路：调用方、被调方、消息或事件、数据落地都在链路内。
- 需要判断契约、身份传递、数据交接、时序、补偿和可观测性是否真被验证，而不是单系统各自通过。
- 需要定位首个断点属于契约、身份、数据、时序还是补偿，而不是笼统说“链路不通”。
- 需要把部分失败、重试、乱序、重复投递和回滚纳入端到端门禁。

## 输出格式选项

- 默认 Markdown + `XSE-##` 跨系统端到端发现合同；表格或 JSON 保留相同字段。
- 判定枚举：`PASS`、`PARTIAL`、`FAIL`、`INCONCLUSIVE`。
- 拒绝越权执行、修改生产系统或批准发布时输出 `NOT_RUN` 与 `未授权`，并保留 `XSE-##` 合同。
- 每个跨系统跳转写明系统对、契约版本、身份主体、数据映射、时序和 trace ID。

## 如何使用

1. 阅读并遵循 `prompts/cross-system-e2e-testing.md`。
2. 固定系统清单与边界、契约版本、身份模型、数据映射、时序假设、环境和已有证据。
3. 逐跳核对契约、身份传递、数据交接、时序与重试、补偿和可观测性。
4. 给出 `XSE-##` 判定、首个断点、缺口与最小修正；不执行未授权操作、不改生产、不批准发布。
5. 只做端到端测试设计与证据评审，不替代单系统测试、安全测试或发布审批。

## 参考文件

- 需要跨系统旅程示例或复核清单时，读取[场景指南](references/scenario-guide.md)。

- 每次执行必须读取 `prompts/cross-system-e2e-testing.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/` 下匹配的用例。
- 仅当 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 存在且任务需要时再读取，不假设缺失资源可用。

## 领域执行要点

1. **系统边界：** 列出参与系统、版本、环境、所有跨系统跳转和每跳责任方；遗漏一跳就不算端到端。
2. **契约：** 请求、响应和事件 schema、必填字段、枚举、版本兼容、语义与单位；契约漂移要单独记录。
3. **身份：** 用户与服务身份、token 交换、租户和主体在每跳的传递、委托和最小权限；身份丢失或越权即阻断。
4. **数据交接：** 字段映射、精度、时区、编码、幂等键、去重、顺序和敏感字段脱敏；数据丢失或重复要可复现。
5. **时序：** 同步与异步、超时、重试与退避、乱序、重复投递、最终一致性和时钟偏移；时序缺陷需要时间戳或 trace 证据。
6. **补偿：** 部分失败、saga 或补偿事务、回滚、死信和人工对账；无法补偿的部分失败不能判 `PASS`。
7. **可观测性：** 每跳 trace 与关联 ID、日志、指标和审计；无法按 trace 归因的结论最高 `PARTIAL`。
8. **判定：** 全链路与关键失败分支验证、契约、身份、数据、时序、补偿与可观测性都成立 → `PASS`；可修缺口 → `PARTIAL`；身份越权、数据丢失或重复、无补偿的部分失败或链路中断 → `FAIL`；缺系统清单、trace 或跳级证据 → `INCONCLUSIVE`。

## 核心约束

- 只做端到端测试设计、逐跳评审和证据核对；不执行未授权操作、不修改生产系统、不批准发布。
- 单系统测试通过不等于跨系统链路通过。
- 缺系统清单、契约版本、身份模型、trace 或跳级证据时不得判 `PASS`。
- 不编造调用、契约、trace、时序或补偿结果。
- 部分失败必须有补偿或明确的人工处理；无补偿的失败不能判通过。
- 使用合成或脱敏数据；事实、推断、判定和 Human 决策分开。

## 交付前自检

- [ ] 系统清单、边界、版本、环境和所有跨系统跳转已固定。
- [ ] 每跳的契约、身份、数据映射、时序和 trace 都有证据。
- [ ] 拒绝、超时、重试、乱序、重复投递等失败分支已覆盖。
- [ ] 部分失败有补偿、回滚或人工对账，且可验证。
- [ ] 首个断点与证据明确，没有跨跳归因错误。
- [ ] 判定与证据一致，且没有把测试写成执行或发布批准。

## 常见误区

- 把单系统测试通过当成跨系统链路通过。
- 只测同步 happy path，忽略异步、重试和乱序。
- 只看 HTTP 200，不看身份主体和数据是否落地。
- 契约版本不一致仍给出链路结论。
- 部分失败没有补偿也判通过。

## 最佳实践

- 用“系统对 → 契约 → 身份 → 数据 → 时序 → 补偿 → trace → 判定”矩阵驱动测试。
- 为每跳固定契约版本和权威数据源。
- 用 trace 或关联 ID 串起跨系统证据，按跳记录首个断点。
- 对部分失败设计补偿与对账用例，并保留失败样本。
