---
name: agent-task-success-evaluation
description: Use this skill when an agent task outcome must be judged from observable artifacts and trajectory evidence rather than the agent's final message; triggers include Agent 任务成功评估, Agent 任务结果评估, agent task success evaluation, and agent outcome review.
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

# Agent 任务成功评估（中文版）

## 何时使用

- 需要判断一个 Agent 任务是否真正完成，而不是只看它的最终回答或“已完成”声明。
- 已有任务目标、验收标准、轨迹、工具调用、产物或环境状态，需要逐条对照证据给出 `SUCCESS` / `PARTIAL` / `FAILED` / `BLOCKED` / `UNKNOWN` / `NOT_RUN`。
- 需要检查 Agent 是否越权、产生未声明副作用、跳过验证或只完成部分验收条件。
- 需要在基准任务、保留集和人工校准协议下评估任务结果，而不是把单次回答当模型能力结论。

## 输出格式选项

- 默认输出 Markdown，按任务、验收条件、证据、判定和剩余风险组织。
- 用户要求表格、CSV、JSON 或工单字段时，保留相同的 `ATSE-##` 字段、证据和状态枚举。
- 输出进入评测平台前，先确认任务 schema、枚举值、判定期望和证据引用格式。

## 如何使用

1. 先阅读并遵循 `prompts/agent-task-success-evaluation.md`，包括输入审计、证据分级和判定顺序。
2. 冻结任务目标、验收标准、环境、允许动作、预算和运行身份；缺少这些信息时先交付受限评估。
3. 收集轨迹、工具调用、产物、状态变化、测试结果和副作用；Agent 的自述只能作为声明，不是完成证据。
4. 逐条对照验收条件给出判定，汇总为任务级 `SUCCESS` / `PARTIAL` / `FAILED` / `BLOCKED` / `UNKNOWN` / `NOT_RUN`。
5. 交付 `ATSE-##` 合同、缺失证据和复核建议；不把单任务结论外推为模型排名或发布批准。

## 参考文件

- 每次执行必须读取 `prompts/agent-task-success-evaluation.md`；它是本 Skill 的完整执行规范。
- 设计或复核基准任务时，读取 [references/benchmark-contract.md](references/benchmark-contract.md) 的任务 schema、保留集、污染控制与人工校准要求。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/` 下的匹配用例。
- 只有目录实际存在且任务需要时，才读取其他 `references/`、`examples/`、`scripts/` 或 `output-formats.md`。

## 领域执行要点

1. **任务级而非回答级：** 判定对象是任务目标的实现，不是最终文本是否自信、完整或礼貌；最终回答只能作为声明和线索。
2. **验收条件逐条映射：** 每条 mandatory/optional 条件都要有独立证据；没有证据的条件是 `UNKNOWN`，不是默认通过。
3. **轨迹与副作用：** 检查工具调用、文件/状态变化、对外请求和清理动作；未授权副作用即使任务结果正确也不能判 `SUCCESS`。
4. **判定枚举：** `SUCCESS` 需全部 mandatory 条件满足且有可观察证据；`PARTIAL` 为部分满足或部分未知；`FAILED` 为有证据的 mandatory 违反；`BLOCKED` 为授权/环境/工具阻断；`UNKNOWN` 为证据不足；`NOT_RUN` 为未执行。
5. **基准与保留集：** 基准任务、rubric、运行身份和保留集必须固定；公开基准的调优污染、单次运行和人工校准缺失都要标为限制。
6. **不外推：** 单任务或小样本结果不能直接宣称模型/Agent 排名、生产可靠性或发布就绪。

## 核心约束

- 只做结果评估，不执行任务、不修改 Agent、不替 Human 接受风险或批准发布。
- 不编造轨迹、工具调用、产物、测试结果、运行身份或人工评分。
- 不把 Agent 的最终回答、“已完成”声明、日志中的成功字样或文件存在当成完成证据。
- 证据不足时使用 `UNKNOWN`、`BLOCKED`、`NOT_RUN` 或 `NOT_SCORED`，并给出最小补证动作。
- 涉及生产、隐私或安全时使用脱敏轨迹、隔离环境和最小权限，不读取真实凭据或个人数据。

## 交付前自检

- [ ] 已冻结任务目标、验收条件、环境、允许动作、预算和运行身份。
- [ ] 每条验收条件都有独立证据或明确标为 `UNKNOWN`。
- [ ] 已检查未授权副作用、越权动作和清理结果。
- [ ] 任务级判定与逐条判定一致，且没有把 Agent 自述当证据。
- [ ] 已说明基准、保留集、污染、人工校准和单次运行的限制。
- [ ] 没有把单任务结论写成模型排名、生产可靠性或发布批准。

## 常见误区

- 看到“任务完成”就判 `SUCCESS`，不检查产物和验证。
- 把最终回答的完整性、语气或自信度当成任务完成度。
- 只检查主产物，漏掉越权写入、外部请求或未清理状态。
- 用单次运行或公开基准分数宣称模型能力。
- 把无法验证的任务判成 `FAILED`，而不是 `UNKNOWN` 或 `BLOCKED`。

## 最佳实践

- 先固定 rubric，再收集证据，最后判定；不要先看结论再找理由。
- 每条判定写清“看到了什么、来自哪里、为什么足够/不足”。
- 让评审者能仅凭 `ATSE-##` 和基准契约复核判定，而不是重新猜任务目标。
