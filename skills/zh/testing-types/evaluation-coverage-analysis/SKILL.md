---
name: evaluation-coverage-analysis
description: Use this skill when an evaluation set must be analyzed against an obligation list, sample mapping, and risk weights to separate covered, uncovered, and unknown obligations and report stratified coverage; triggers include 评估覆盖分析, 覆盖缺口, 义务覆盖, evaluation coverage analysis, and coverage gap analysis.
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

# 评估覆盖分析（中文版）

## 何时使用

- 需要判断评测集实际触达了哪些义务，而不是只看样本数量。
- 已有义务清单、样本映射和风险权重，需要得到已覆盖、未覆盖、未知义务以及分层覆盖。
- 大量相似或重复样本不能掩盖未覆盖的高风险义务。
- 需要在报告评测就绪度或质量前，把“覆盖”和“通过率”分开。

## 输出格式选项

- 默认 Markdown + `ECA-##` 发现合同；表格/JSON 保留相同字段。
- 判定枚举：`COVERED`、`PARTIAL`、`GAP`、`INCONCLUSIVE`。
- 拒绝执行或发布越权时输出 `NOT_RUN`，并保留 `ECA-##` 合同。
- 每个覆盖数字都写明单位（义务或样本）、分子、分母、分层和输入版本。

## 如何使用

1. 阅读并遵循 `prompts/evaluation-coverage-analysis.md`。
2. 固定覆盖问题、范围、义务清单版本、样本清单版本、风险分层与权重、分层维度。
3. 按等价场景与义务对样本去重；建立样本→义务映射，附证据引用和 oracle。
4. 把每个义务分为 covered、uncovered、unknown；按层计算原始覆盖和风险加权覆盖。
5. 给出 `ECA-##` 判定、高风险缺口和最小补充样本建议；不执行测试、不批准发布。

## 参考文件

- 每次执行必须读取 `prompts/evaluation-coverage-analysis.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/` 下匹配的用例。
- 仅当 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 存在且任务需要时再加载，不假设这些目录一定存在。

## 领域执行要点

1. **义务清单：** 每个需求、策略或风险控制都转成带 ID、来源、验收标准、风险等级和权重的义务；清单缺失或不完整时判定最多 `INCONCLUSIVE`。
2. **样本映射：** 每条样本通过证据引用和 oracle 映射到义务；一条样本可覆盖多个义务，每个义务至少需要一条有效映射样本。
3. **三态分类：** covered 表示有有效映射证据；uncovered 表示没有映射样本；unknown 表示映射不可核验、oracle 缺失/过期或证据含糊。unknown 不能算 covered。
4. **风险加权与分层：** 同时报告原始覆盖、风险加权覆盖、每层分子/分母和样本量；高风险层单独报告，不能混成一个好看的总体数字。
5. **同类样本压力：** 样本量单独报告；某层大量简单样本不能抵消一条未覆盖的高风险义务。
6. **重复不增加覆盖：** 改写措辞、同场景重复运行、重采样变体对同一义务只计一次；按等价场景+义务去重。
7. **覆盖不等于通过：** 已覆盖的义务仍可能失败；不得由覆盖推断通过率、质量或发布就绪。

## 核心约束

- 只做覆盖分析；不执行测试、不修改数据集、不编造样本、不批准发布。
- 不编造义务、映射、风险权重、分层或覆盖数字。
- 无义务清单、样本映射或风险权重时给 `INCONCLUSIVE`，不得默认 `COVERED`。
- 重复与近重复样本不增加任何覆盖。
- 高风险义务未覆盖或未知即 `GAP`，任何总体百分比都不能掩盖。
- 样本内容脱敏；事实、推断、判定和 Human 决策分开。

## 交付前自检

- [ ] 覆盖问题、范围、义务清单版本、样本清单版本、权重和分层已固定。
- [ ] 每个义务已标注 covered/uncovered/unknown 并给出证据与理由。
- [ ] 重复与近重复样本已按等价场景+义务去重。
- [ ] 原始与风险加权分层覆盖均已计算，分子/分母明确。
- [ ] 高风险未覆盖与未知义务排在前面，没有被平均掉。
- [ ] 判定与证据一致，且没有把覆盖写成通过、质量或发布批准。

## 常见误区

- 只数样本数量，不数义务。
- 用两百条相似正常样本掩盖缺失的高风险拒绝义务。
- 把映射未知当成已覆盖。
- 只报一个混合覆盖率，掩盖未覆盖的高风险层。
- 把覆盖写成通过率或发布就绪。

## 最佳实践

- 用“义务→样本→证据→风险→判定”矩阵驱动分析。
- 分析前冻结并版本化义务清单、权重和分层。
- 在总体覆盖率旁按层报告，高风险层优先。
- 对每个未覆盖或未知义务给出最小补充样本建议。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/evaluation-coverage-analysis.md](prompts/evaluation-coverage-analysis.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
