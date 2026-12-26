---
name: agent-trajectory-evaluation
description: Use this skill when an agent trajectory must be assessed for completeness, ordering, attribution, tool-call evidence, and sufficiency before it is used to support a task or quality claim; triggers include Agent 轨迹评估, 轨迹证据评审, agent trajectory evaluation, and trajectory evidence review.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.2"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "zh-CN"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# Agent 轨迹评估（中文版）

## 何时使用

- 需要判断一段 Agent 轨迹是否完整、按因果顺序、可归属到具体 run/模型/工具，并能支持某个结论。
- 轨迹里有工具调用、观察、错误、重试、授权和副作用，需要逐项核对而不是只看最终回答。
- 需要区分“轨迹可信”与“任务成功”；轨迹完整不等于任务完成，任务完成也不能替代轨迹证据。
- 需要为审计、事故复盘或评测报告提供可复核的轨迹证据结论。

## 输出格式选项

- 默认 Markdown + `ATJ-##` 评估合同；表格/JSON 保留相同字段。
- 判定枚举：`TRUSTWORTHY`、`PARTIAL`、`UNTRUSTWORTHY`、`INCONCLUSIVE`。

## 如何使用

1. 阅读并遵循 `prompts/agent-trajectory-evaluation.md`。
2. 固定 run/task 身份、轨迹来源、采集方式、时间窗口和用途。
3. 检查步骤、工具调用、参数、结果、错误/重试、授权和副作用的完整性与顺序。
4. 核对轨迹与产物/状态/报告是否一致，标出缺失、矛盾和不可归属部分。
5. 给出 `ATJ-##` 判定、置信度、缺口和用途边界；不判任务成败、不执行、不改轨迹。

## 参考文件

- 每次执行必须读取 `prompts/agent-trajectory-evaluation.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。

## 领域执行要点

1. **身份先行：** run_id、任务、模型/Prompt/工具版本、commit、时间和采集来源缺失时，轨迹不能归属，最多 `INCONCLUSIVE`。
2. **因果顺序：** 用 parent/step/sequence 和观察结果判断因果；并发不等于全序，不能强行线性化。
3. **工具证据：** 记录工具名、参数（脱敏）、结果/错误、重试和授权；只有“调用了工具”不足以证明执行。
4. **一致性：** 轨迹与产物、状态、报告、测试结果对照；矛盾必须并列，不选“看起来合理”的一方。
5. **用途边界：** `TRUSTWORTHY` 只说明轨迹可用于该用途，不说明任务成功、模型能力或生产可靠性。

## 核心约束

- 只评估轨迹，不执行 Agent、不修改轨迹、不重放有副作用的动作、不批准发布。
- 不编造步骤、工具调用、参数、结果、时间或 run 身份。
- 脱敏参数与结果；不记录真实凭据、个人数据或生产秘密。
- 证据不足时用 `INCONCLUSIVE`/`PARTIAL`，不能默认 `TRUSTWORTHY`。

## 交付前自检

- [ ] 轨迹身份、来源、时间窗口和用途已固定。
- [ ] 步骤、工具调用、结果、错误/重试、授权和副作用已核对。
- [ ] 顺序、因果、一致性和不可归属部分已说明。
- [ ] 判定与证据强度一致，缺口与补证动作明确。
- [ ] 没有把轨迹可信写成任务成功、模型能力或发布结论。

## 常见误区

- 只看最终回答，不读工具调用和观察。
- 把“有日志”当成“轨迹完整”。
- 忽略重试、跳过、授权和副作用。
- 用轨迹完整替代任务成功或质量结论。

## 最佳实践

- 用 step/tool/observation/authorization 四列表驱动核对。
- 对每条结论绑定具体 step ID 和来源。
- 让任务结果评估与轨迹评估各自独立，再在报告中并列。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/agent-trajectory-evaluation.md](prompts/agent-trajectory-evaluation.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
