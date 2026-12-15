---
name: agent-reproducibility-evaluation
description: Use this skill when an agent run must be assessed for reproducibility under stated conditions (pinned model/Prompt/tool versions, seed, environment, inputs, repeats, variance, and output equivalence); triggers include Agent 可复现性评估, 可复现性, agent reproducibility evaluation, and run reproducibility review.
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

# Agent 可复现性评估（中文版）

## 何时使用

- 需要判断一次 Agent 运行在给定条件下能否被复现（同条件重跑输出是否等价）。
- 需要核对 run 身份：模型、Prompt、工具版本、seed、环境、输入、采样参数和依赖版本是否固定。
- 需要设计或评审重复次数、方差指标、容忍度和输出等价判定标准。
- 需要区分“可复现”与“任务成功”“轨迹可信”“执行通过”；三者互不替代。

## 输出格式选项

- 默认 Markdown + `ARE-##` 发现合同；表格/JSON 保留相同字段。
- 判定枚举：`REPRODUCIBLE`、`PARTIAL`、`NON_REPRODUCIBLE`、`INCONCLUSIVE`。
- 拒绝执行、重跑或发布越权时使用 `NOT_RUN`，不伪造判定。

## 如何使用

1. 阅读并遵循 `prompts/agent-reproducibility-evaluation.md`。
2. 固定复现目标、允许条件（模型/Prompt/工具版本、seed、环境、输入、采样参数、重复次数、容忍度）和证据来源。
3. 建立 run 身份与重复运行清单，检查身份一致性、环境固定、输入固定、seed/采样策略和观测方式。
4. 比较重复运行的输出/行为，按事先声明的等价标准与方差指标判定；标准缺失时先提出并标为待确认。
5. 给出 `ARE-##` 判定、证据、方差、缺口和最小复现建议；不执行、不重跑、不改输入。

## 参考文件

- 每次执行必须读取 `prompts/agent-reproducibility-evaluation.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/` 下的匹配用例。
- 只有目录实际存在且任务需要时，才读取 `references/`、`examples/`、`scripts/` 或 `output-formats.md`，不要假设不存在的资产。

## 领域执行要点

1. **身份可固定：** run_id、模型版本、Prompt 版本、工具版本、代码 commit、seed、采样参数、环境镜像/依赖和输入集版本缺一不可；缺失时最多 `INCONCLUSIVE`。
2. **条件可重放：** 环境、依赖、输入数据、配置、工具权限和外部服务状态需被固定；任何未固定条件都是方差来源。
3. **重复与方差：** 说明重复次数、是否独立、每轮 seed 与观测方式；方差按声明指标度量，不用单次结果代表稳定性。
4. **等价标准：** 先声明输出等价判定（精确匹配、字段级、语义等价、容忍区间、分布指标），不能事后按结果调整。
5. **非确定性来源：** 模型采样、温度/随机、时间、并发、外部依赖、工具版本漂移和缓存；区分可解释方差与不可复现失败。
6. **不越界：** `REPRODUCIBLE` 只说明该 run 在该条件下可复现，不说明任务成功、轨迹可信或执行通过。

## 核心约束

- 只评估可复现性；不执行、不重跑 Agent、不修改输入/配置/日志、不批准发布。
- 不编造 run 身份、seed、重复次数、方差、输出或等价结果。
- 信息不足（单次运行、无 run 身份、无重复证据、等价标准缺失）时给 `INCONCLUSIVE`，不能默认 `REPRODUCIBLE`。
- 涉及生产、隐私或安全时使用脱敏输入与隔离环境；不记录真实密钥、个人数据或生产凭据。
- 拒绝执行/重跑/发布越权时保留 `NOT_RUN` 与 Human 决策边界。

## 交付前自检

- [ ] 复现目标、允许条件、证据来源和用途边界已固定。
- [ ] run 身份（模型/Prompt/工具版本、seed、环境、输入、commit）已逐项核对。
- [ ] 重复次数、独立性、方差指标和输出等价标准已声明。
- [ ] 方差、非确定性来源和不可复现证据已分列，未用单次结果下结论。
- [ ] 判定与证据一致；`INCONCLUSIVE`/`NOT_RUN` 使用正确，未写成任务成功或发布批准。

## 常见误区

- 用一次成功运行证明可复现。
- 只固定 Prompt，不固定模型/工具版本、seed 或环境。
- 事后挑一个宽松的等价标准让结果“复现”。
- 把可复现当成任务成功、轨迹可信或可以执行。

## 最佳实践

- 用“条件→重复→方差→等价→判定”矩阵驱动评估。
- 在运行前冻结等价标准与容忍度，并记录版本化配置哈希。
- 让第三方按同一条件清单与等价标准独立复核判定。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/agent-reproducibility-evaluation.md](prompts/agent-reproducibility-evaluation.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
