---
name: evaluation-harness-design
description: Use this skill when an evaluation harness must be designed or reviewed for task interface, environment, budget, evaluator contract, runner, isolated reset, timeout, logging, and error taxonomy so runs stay independent and framework-neutral; triggers include 评估 Harness 设计, 评测执行器设计, evaluation harness design, and harness review.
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

# 评估 Harness 设计（中文版）

## 何时使用

- 需要设计或评审一个评估 harness：任务接口、环境、预算、评测器契约、runner、隔离重置、超时、日志和错误分类。
- 需要判断每次运行是否从独立初始状态开始，以及上一次任务的状态是否会泄漏到下一次。
- 需要把评测器契约映射到 runner 行为，且不绑定某个特定评测框架。
- 需要区分“harness 能跑起来”与“harness 能产出可信、可复现的评测证据”。

## 输出格式选项

- 默认 Markdown + `EHD-##` 发现合同；表格/JSON 保留相同字段。
- 判定枚举：`SOUND`、`PARTIAL`、`UNSOUND`、`INCONCLUSIVE`。
- 拒绝执行评测、真实运行或采纳越权时使用 `NOT_RUN`，不得伪造判定。

## 如何使用

1. 阅读并遵循 `prompts/evaluation-harness-design.md`。
2. 固定任务接口、环境、预算、评测器契约和 harness 版本。
3. 检查 runner 的执行模型、隔离重置、超时、日志和错误分类是否覆盖成功、失败、超时和中断路径。
4. 检查任务间状态泄漏：只要存在未清理的上次状态，就阻断该次运行。
5. 给出 `EHD-##` 判定、证据、缺口和最小修正；不执行评测、不运行框架、不批准采纳。

## 参考文件

- 每次执行必须读取 `prompts/evaluation-harness-design.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。
- 仅在 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 存在且任务需要时再读取，不要假设缺失资源可用。

## 领域执行要点

1. **任务接口：** 输入、输出、调用方式、失败语义和验收信号必须一致；接口含糊会让评测器契约无法落地。
2. **环境与预算：** 镜像/依赖、资源、并发、token/时间/成本预算都要固定；环境漂移和超预算要有停止条件。
3. **评测器契约：** 评测器输入、输出 schema、判定顺序、弃权和错误处理要显式；runner 只按契约调用。
4. **隔离重置：** 每次任务开始前重置文件系统、进程、缓存、数据库、网络会话和工具状态；复用状态视为污染。
5. **超时与日志：** 每步有超时、退出和清理；日志记录输入引用、命令、时间、退出码、错误分类和产物引用。
6. **错误分类：** 区分任务失败、评测器失败、数据失败、环境失败、工具失败和未知；未知不得归因给被测系统。
7. **不绑定框架：** 用契约和行为描述设计，不写死某个评测框架的 API；允许适配，不锁死实现。

## 核心约束

- 只设计或评审 harness；不执行评测、不运行真实任务、不修改代码或环境、不批准采纳。
- 发现上次任务状态泄漏、残留进程/缓存/数据库/凭证或未清理会话时阻断运行，不得给出 `SOUND`。
- 无隔离重置、无超时、无日志或无错误分类时，最高不超过 `PARTIAL`；关键项缺失给 `UNSOUND`。
- 不绑定特定框架，不编造运行记录、日志、错误分类或评测结果。
- 涉及生产、隐私或安全数据时使用隔离环境与脱敏输入。

## 交付前自检

- [ ] 任务接口、环境、预算、评测器契约和 harness 版本已固定。
- [ ] runner、隔离重置、超时、日志和错误分类逐项检查。
- [ ] 上次任务状态泄漏已检查；存在泄漏时已阻断运行。
- [ ] 判定与证据一致，缺口与最小修正明确。
- [ ] 没有把 harness 设计写成评测结果、任务成功或采纳结论。

## 常见误区

- 把“评测脚本能跑通”当成 harness 设计合格。
- 只重置工作目录，不清理进程、缓存、数据库和会话状态。
- 评测器契约只写成功路径，不定义弃权、超时和错误。
- 把最新运行结果直接当评测证据，忽略 harness 自身错误。

## 最佳实践

- 按“任务接口→环境→预算→评测器契约→runner→隔离/超时/日志→错误分类”链路评审。
- 每次运行前做状态基线快照，结束后比对残留。
- 让第三方按同一契约与日志复核一次运行路径。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/evaluation-harness-design.md](prompts/evaluation-harness-design.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
