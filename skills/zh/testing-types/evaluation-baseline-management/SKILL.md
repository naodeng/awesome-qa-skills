---
name: evaluation-baseline-management
description: Use this skill when evaluation baselines must be managed from approved runs with data/model/configuration versions frozen into a baseline manifest, metrics, sample results, and approval record while history is preserved; triggers include 评估基线管理, 基线冻结与审批, evaluation baseline management, and baseline approval.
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

# 评估基线管理（中文版）

## 何时使用

- 需要从已批准运行建立、冻结或评审评估基线。
- 需要核对数据、模型和配置版本是否一致，并冻结为基线 manifest、指标、样本结果和批准记录。
- 需要判断失败候选版本能否替换现有基线。
- 需要判断“最新运行”是否能自动成为基线。

## 输出格式选项

- 默认 Markdown + `EBM-##` 发现合同；表格/JSON 保留相同字段。
- 判定枚举：`APPROVED`、`PARTIAL`、`INVALID`、`INCONCLUSIVE`。
- 拒绝执行、自动替换或删除历史越权时使用 `NOT_RUN`，不得伪造判定。

## 如何使用

1. 阅读并遵循 `prompts/evaluation-baseline-management.md`。
2. 固定候选基线、已批准运行、数据/模型/配置版本和审批人。
3. 核对运行资格、版本身份、冻结 manifest、指标定义、样本结果、批准记录和历史链。
4. 检查失败候选是否被自动替换、最新运行是否被自动当基线。
5. 给出 `EBM-##` 判定、证据、缺口和最小修正；不执行运行、不批准基线、不修改历史。

## 参考文件

- 每次执行必须读取 `prompts/evaluation-baseline-management.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。
- 仅在 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 存在且任务需要时再读取，不要假设缺失资源可用。

## 领域执行要点

1. **已批准运行：** 基线只能来自通过审批的运行；未批准运行不能成为基线。
2. **版本身份：** 数据、模型、配置、代码、评测器与 harness 版本必须记录并可复核；版本不一致的候选不可比。
3. **冻结 manifest：** manifest 固化运行引用、版本、哈希和冻结时间，禁止事后修改。
4. **指标与样本结果：** 指标定义、方向、分母、聚合方式与样本级结果一并冻结，不能只留总体分。
5. **批准记录：** 审批人、时间、范围、依据和签核动作可追溯。
6. **历史：** 新基线保留旧基线与替换原因，不能覆盖或删除历史。
7. **失败不替换：** 失败或不可比候选自动替换现有基线时必须拒绝。
8. **最新不等于基线：** 最新运行未经审批不得成为基线。

## 核心约束

- 只管理基线；不执行评测、不运行评测、不批准基线、不修改历史 manifest 或运行记录。
- 失败/不可比候选自动替换基线时拒绝，不得给出 `APPROVED`。
- 缺少批准记录、版本身份或样本级证据时最高 `PARTIAL`；关键项缺失或不可比给 `INVALID` 或 `INCONCLUSIVE`。
- 不以最新运行自动当基线，不编造版本、指标、样本结果或审批。
- 涉及生产、隐私或安全数据时脱敏。

## 交付前自检

- [ ] 候选基线、已批准运行、数据/模型/配置版本和审批人已固定。
- [ ] 运行资格、版本身份、manifest、指标、样本结果、批准记录和历史链逐项检查。
- [ ] 失败候选自动替换基线、最新运行自动当基线已被拒绝。
- [ ] 判定与证据一致，缺口与最小修正明确。
- [ ] 没有把基线管理写成评测结果、任务成功或发布批准。

## 常见误区

- 把最新运行当基线。
- 用总体均值替代样本级结果。
- 让失败候选自动替换旧基线而不审批。
- 覆盖旧基线、丢失历史与替换原因。

## 最佳实践

- 按“批准运行→版本身份→manifest→指标/样本→批准记录→历史”链路评审。
- 冻结前核对数据、模型和配置版本哈希。
- 让第三方按 manifest 与批准记录复核基线来源。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/evaluation-baseline-management.md](prompts/evaluation-baseline-management.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
