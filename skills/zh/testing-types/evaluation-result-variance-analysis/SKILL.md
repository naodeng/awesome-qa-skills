---
name: evaluation-result-variance-analysis
description: Use this skill when repeated evaluation runs must be analyzed for run-to-run variance, within-task and between-task variance decomposition, distributions, confidence intervals, flaky samples, and decision-threshold robustness; triggers include 评估结果方差分析, 重复运行波动分析, evaluation result variance analysis, and run variance review.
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

# 评估结果方差分析（中文版）

## 何时使用

- 同一模型、提示词、工具集和配置下存在多次重复评测运行，需要判断分数差异是噪声还是真实差异。
- 需要分解任务内（重复运行）与任务间（任务难度）波动，并报告分布和置信区间。
- 需要识别 flaky 样本与方差来源，判断预注册决策阈值是否稳健。
- 需要回答“当前结果是否稳定到可以下结论或过门禁”。

## 输出格式选项

- 默认 Markdown + `ERV-##` 发现合同；表格或 JSON 保留相同字段。
- 判定枚举：`STABLE`、`PARTIAL`、`UNSTABLE`、`INCONCLUSIVE`。
- 拒绝补跑、编造重复运行或篡改阈值时使用 `NOT_RUN` 与 `未授权`，不得伪造判定。

## 如何使用

1. 阅读并遵循 `prompts/evaluation-result-variance-analysis.md`。
2. 固定运行集合、任务分组、配置、种子、评测器和预注册决策阈值。
3. 核对重复次数、任务覆盖、配对结构和缺失单元；数据不足时降级判定。
4. 计算任务内/任务间方差、分布、置信区间、flaky 率和跨阈值概率。
5. 给出 `ERV-##` 判定、证据、缺口和最小补证；不补跑、不改阈值、不承诺 seed 可复现所有模型。

## 参考文件

- 每次执行必须读取 `prompts/evaluation-result-variance-analysis.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。
- 仅在 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 存在且任务需要时再读取，不要假设缺失资源可用。

## 领域执行要点

1. **重复运行：** 方差只能从同一配置下的多次重复运行估计；每个任务至少 2 次，关键任务建议 3–5 次，并记录运行 ID 与顺序。
2. **任务内/任务间：** 先按任务分组估计运行波动，再估计任务难度差异；不能把重复运行当独立样本，也不能只报总体均值。
3. **分布：** 报告每个任务和总体的中位数、IQR、极值、通过率和失败分布，避免均值掩盖双峰或长尾。
4. **置信区间：** 按任务聚类重采样（如配对 bootstrap），写明重采样单位、次数、置信水平和随机种子；跨任务推断不能用运行级独立重采样。
5. **flaky 样本：** 逐样本记录跨重复运行的判定翻转率、影响面和是否改变门禁或排序；flaky 集中出现是 `UNSTABLE` 信号。
6. **方差来源：** 区分模型采样/温度、Judge 噪声、工具与环境漂移、缓存/重试、提示词歧义和任务难度；无法区分时保留“未知”，不强行归因。
7. **决策阈值：** 阈值必须预注册（点估计、置信区间宽度、跨阈值概率、flaky 上限）；禁止看到结果后再调阈值。
8. **种子边界：** 固定 seed 只降低部分采样方差，不保证跨模型或跨框架可复现；不得承诺 seed 可复现所有模型。

## 核心约束

- 只分析已有运行记录；不补跑、不生成、不修改原始结果，不篡改阈值、样本或配置。
- 只有一次运行或缺少任务分组时不能估计运行方差，最高 `INCONCLUSIVE`。
- 重复次数不足、置信区间过宽或关键任务缺失时最高 `PARTIAL`；关键 flaky 改变结论或区间跨阈值给 `UNSTABLE`。
- 不把均值差异写成显著差异，不把统计稳定写成业务价值，不把固定 seed 写成跨模型可复现保证。
- 不编造运行次数、种子、区间、flaky 率或方差来源；敏感数据脱敏。

## 交付前自检

- [ ] 运行集合、任务分组、配置、种子、评测器和预注册阈值已固定。
- [ ] 重复次数、配对结构、缺失单元和 flaky 样本已核对。
- [ ] 任务内/任务间方差、分布、置信区间和跨阈值概率已报告。
- [ ] 方差来源与未知项分开，判定与证据一致。
- [ ] 没有把方差分析写成补跑执行、模型排名或发布批准。

## 常见误区

- 用一次运行的标准差冒充运行方差。
- 把重复运行当独立样本，夸大区间或显著性。
- 只报总体均值，掩盖双峰、长尾和 flaky 任务。
- 看到结果后再调决策阈值，把不稳定结论包装成 `STABLE`。
- 把固定 seed 当成跨模型可复现保证。

## 最佳实践

- 按“运行集合→任务分组→重复次数→分布/区间→flaky→方差来源→阈值”链路评审。
- 用任务级配对 bootstrap 估计区间，并报告重采样单位与随机种子。
- 预先登记决策阈值，并把跨阈值概率作为门禁输入。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/evaluation-result-variance-analysis.md](prompts/evaluation-result-variance-analysis.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
