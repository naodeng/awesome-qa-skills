---
name: evaluation-reproducibility-review
description: Use this skill when an evaluation run's reproducibility must be reviewed from its run manifest, pinned versions, environment, seeds, commands, artifacts, and independent rerun evidence, with differences and uncontrollable factors reported; triggers include 评估可复现性评审, 复跑核验, evaluation reproducibility review, and rerun verification.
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

# 评估可复现性评审（中文版）

## 何时使用

- 需要判断一次评测运行及其结论能否由第三方在相同条件下复跑或复核。
- 需要评审运行 manifest、版本固定、环境、seed、命令、产物和独立复跑证据是否充分。
- 需要报告两次运行的差异、方差和不可控因素，而不是只看单次结果。
- 需要区分“可复现”与“指标达标”“任务成功”“发布通过”，避免把单次运行当成稳定结论。

## 输出格式选项

- 默认 Markdown + `ERR-##` 发现合同；表格/JSON 保留相同字段。
- 判定枚举：`REPRODUCIBLE`、`PARTIAL`、`NON_REPRODUCIBLE`、`INCONCLUSIVE`。
- 拒绝执行、重跑或发布越权时使用 `NOT_RUN`，不得伪造判定。
- 单次运行不足以支持 `REPRODUCIBLE`。

## 如何使用

1. 阅读并遵循 `prompts/evaluation-reproducibility-review.md`。
2. 固定运行身份：任务、模型与不可变版本、Prompt/模板版本、工具与 harness、数据与哈希、配置、环境、seed、重复次数和容忍度。
3. 核对 manifest、版本固定、环境、seed、命令、产物和独立复跑证据。
4. 分类差异（预期非确定性、环境或版本漂移、数据/代码变化、无法解释），并对照事先声明的容忍度和等价标准。
5. 给出 `ERR-##` 判定、证据、差异、缺口和最小复跑建议；不执行、不重跑、不修改数据、不批准发布。

## 参考文件

- 每次执行必须读取 `prompts/evaluation-reproducibility-review.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/` 下的匹配用例。
- 仅在 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 存在且任务需要时再读取，不要假设缺失资源可用。

## 领域执行要点

1. **运行身份：** run_id、代码 commit、模型 ID 与不可变版本、Prompt/模板版本、工具/harness/评测器版本、数据版本与内容哈希、配置哈希缺一不可；模型版本不可识别时结论受限。
2. **Manifest：** manifest 记录版本、命令、参数、环境摘要、产物哈希和运行时间，且必须与实际运行记录一致。
3. **环境固定：** 镜像摘要、依赖锁、系统与驱动、区域与端点、特性开关、缓存状态；任何未固定条件都是不可控因素。
4. **Seed 与重复：** 说明 seed 策略（固定 seed 或每轮独立 seed）、重复次数、独立性和观测方式；单次运行不能证明稳定。
5. **命令可执行：** 给出工作目录、环境变量占位、参数和顺序，第三方可原样复跑；不写真实密钥。
6. **产物完整：** 输入、原始输出、日志、样本级评分、汇总指标、哈希和保留位置；产物缺失则无法复核。
7. **独立复跑：** 由非原执行者在相同条件下复跑，或由独立第三方核验复跑条件；先声明容忍度和等价标准，再逐项报告差异。
8. **差异分类：** 预期非确定性、不可控漂移和无法解释的差异分开报告；`REPRODUCIBLE` 只覆盖已声明条件和容忍度。
9. **不越界：** 可复现不等于指标达标、任务成功或发布通过；不承诺逐 token 一致。

## 核心约束

- 只评审可复现性；不执行评测、不重跑、不修改输入/配置/日志、不批准发布。
- 单次运行、无 manifest、无版本身份或无独立复跑证据时，最高 `INCONCLUSIVE`，不得判 `REPRODUCIBLE`。
- 模型/Prompt/数据/环境版本不可识别或发生漂移时，结论必须受限并显式标出。
- 容忍度和输出等价标准必须在看到结果前声明，不得事后放宽。
- 不编造版本、哈希、seed、重复次数、命令、产物或复跑结果；敏感值脱敏。
- 拒绝执行、重跑或发布越权时保留 `NOT_RUN` 与 Human 决策边界。

## 交付前自检

- [ ] 运行身份、版本、数据哈希、配置、环境、seed、重复次数和容忍度已固定。
- [ ] manifest、命令、产物和独立复跑证据已逐项核对。
- [ ] 单次运行没有被写成可复现证据。
- [ ] 差异已分类，并逐项对照事先声明的容忍度和等价标准。
- [ ] 判定与证据一致，没有写成指标达标、任务成功或发布通过。

## 常见误区

- 用一次成功运行证明可复现。
- 只固定模型名称，不固定版本、数据哈希、环境或 seed。
- manifest 与命令或产物不一致仍判可复现。
- 事后调整容忍度或等价标准，让复跑“通过”。
- 把可复现写成发布结论。

## 最佳实践

- 用“manifest→版本→环境→seed→命令→产物→独立复跑→差异”链路评审。
- 在复跑前冻结等价标准、容忍度和差异分类规则。
- 让第三方按同一 manifest 与命令独立复核判定。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/evaluation-reproducibility-review.md](prompts/evaluation-reproducibility-review.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
