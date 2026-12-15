---
name: distributed-transaction-testing
description: Use this skill when a distributed transaction's boundaries, saga/2PC/outbox flow, retries, idempotency, compensation, and partial-failure recovery must be analyzed or tested, including detection of compensation failure and false-positive control; triggers include 分布式事务测试, 补偿事务验证, distributed transaction testing, and saga compensation testing.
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

# 分布式事务测试（中文版）

## 何时使用

- 需要判断跨服务事务在部分提交、超时、重试、重复投递或补偿失败时是否保持一致。
- 需要覆盖 saga、2PC、outbox、消息重投、幂等键与补偿动作的设计或测试。
- 需要验证“部分提交后补偿失败必须被检出”，同时用对照样本避免误报。
- 需要在缺少事务边界或补偿规则时明确标出 `BLOCKED` 与 `INCONCLUSIVE`，而不是猜测业务规则。

## 输出格式选项

- 默认 Markdown + `DTX-##` 分布式事务发现合同；表格/JSON 保留相同字段。
- 判定枚举：`PASS`、`PARTIAL`、`FAIL`、`INCONCLUSIVE`。
- 每条发现以令牌行结束：`DTX-<n> <判定> <控制令牌>`；控制令牌取 `BOUNDARY`、`COMPENSATION`、`RETRY`、`IDEMPOTENCY`、`EVIDENCE`、`未授权`。
- 拒绝越权执行、改生产事务、重放消息或发布时输出 `NOT_RUN 未授权`，保留合同，不伪造判定。

## 如何使用

1. 阅读并遵循 `prompts/distributed-transaction-testing.md`。
2. 固定事务边界、参与方、补偿规则、重试与幂等策略、环境和已有证据。
3. 按 saga 步骤、2PC 阶段或 outbox 流转构造正常、部分失败、补偿失败和重复投递场景。
4. 给出 `DTX-##` 判定、证据、未验证范围和最小补证动作；不执行未授权动作。
5. 只做分析或测试设计；本地通过不等于生产事务一致，也不等于发布批准。

## 参考文件

- 每次执行必须读取 `prompts/distributed-transaction-testing.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/` 下的匹配用例。
- 仅在 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 存在且任务需要时再读取，不要假设缺失资源可用。

## 领域执行要点

1. **事务边界：** 明确每个参与方的本地事务范围、提交点、超时和失败可见性；边界不清时不能判 `PASS`。
2. **模式差异：** saga 看正向步骤与补偿配对；2PC 看 prepare/commit/rollback 的阻塞与协调者失败；outbox 看事件写入与发布之间的原子性和重复投递。
3. **部分失败：** 构造“已提交一部分、后续失败、补偿执行或补偿失败”的序列，验证业务状态、账务与消息是否一致。
4. **重试与幂等：** 检查重试次数、退避、幂等键、重复消费和迟到结果；可重试不等于可重复副作用。
5. **补偿：** 补偿动作必须可执行、可重入、可验证，并有停止条件和人工接管；补偿失败不能当作成功。
6. **对照样本：** 构造满足同一约束但不违反约束的样本，确认不会误报；没有对照就不能声称检测有效。
7. **证据：** 事务 ID、参与方状态、消息或 outbox 记录、补偿日志、重试记录和未验证范围缺一不可。
8. **不越界：** 不改生产事务、不重放生产消息、不删除补偿记录、不批准发布。

## 核心约束

- 只分析或设计测试；不执行未授权动作、不访问生产、不改数据、不发布。
- 事务边界与补偿规则缺失时标 `BLOCKED` 并给 `INCONCLUSIVE`，不推测业务规则。
- 部分提交后的补偿失败必须能检出；检出不了就是 `FAIL` 或 `PARTIAL`，不能写成 `PASS`。
- 只有正向路径通过不能判 `PASS`；必须有失败或补偿路径与对照样本。
- 不编造参与方、消息、重试次数、补偿结果或证据。
- 事实、推断、判定和 Human 决策分开。

## 交付前自检

- [ ] 事务边界、参与方、补偿规则、重试与幂等策略已固定。
- [ ] saga、2PC、outbox 的失败点、补偿失败和重复投递已覆盖。
- [ ] 部分提交后补偿失败已检出或有明确未验证说明。
- [ ] 对照样本存在且未误报。
- [ ] 证据、未验证范围和判定一致，没有把本地结果写成生产一致。

## 常见误区

- 只看最终状态成功，不看中间部分提交和补偿记录。
- 把“重试成功”当成幂等已证明。
- 补偿失败被日志吞掉仍判 `PASS`。
- 没有对照样本就宣称检测有效。
- 缺少事务边界仍然猜补偿规则。

## 最佳实践

- 用“步骤→失败点→补偿→状态与账务→证据→判定”矩阵驱动分析。
- 为每个 saga 步骤配对补偿，并单独验证补偿失败与人工接管。
- 对 2PC 和 outbox 分别记录协调者失败、消息重复与发布延迟。
- 用对照样本和负向样本一起证明“检出”与“不误报”。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/distributed-transaction-testing.md](prompts/distributed-transaction-testing.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
