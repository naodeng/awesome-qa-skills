---
name: evaluation-statistical-analysis
description: Use this skill when evaluation results must be analyzed statistically before a quality claim or release decision, covering confidence intervals, significance tests, multiple comparisons, effect size, assumption checks, and pre-specified decision thresholds; triggers include 评估统计分析, 评测结果统计, evaluation statistical analysis, and eval significance review.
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

# 评估统计分析（中文版）

## 何时使用

- 需要用评测结果支撑质量结论、模型对比或发布决策，而不是只看一个分数或一句“显著提升”。
- 需要计算或审查置信区间、显著性检验、多重比较校正、效应量和统计假设。
- 需要判断现有分析能否支撑“新版本更好”“回归可忽略”“达到发布阈值”等结论。
- 需要在看到结果前固定指标、比较族、alpha、决策阈值和最小可检测效应（MDE）。
- 需要区分统计显著、业务显著和数据证据不足。

## 输出格式选项

- 默认 Markdown 加 `EST-##` 分析合同；表格或 JSON 保留相同字段。
- 判定枚举：`VALID`、`PARTIAL`、`INVALID`、`INCONCLUSIVE`。
- 未授权、未执行或缺少数据授权时记录 `NOT_RUN`，不伪造分析结果。

## 如何使用

1. 阅读并遵循 `prompts/evaluation-statistical-analysis.md`。
2. 固定决策问题、指标、比较组、样本单位、样本量、alpha、比较族、校正方法、决策阈值和 MDE。
3. 审查原始数据、独立性、缺失与异常；计算点估计、置信区间、效应量和校正后的显著性。
4. 检查正态性、独立性、方差齐性、配对结构等假设；违反时使用稳健或非参数方法并说明。
5. 给出 `EST-##` 判定、估计、区间、效应量、限制和建议；不批准发布门禁。
6. 只做统计分析与审查，不替代业务验收、质量门禁审批或发布决策。

## 参考文件

- 每次执行必须读取 `prompts/evaluation-statistical-analysis.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/` 下的用例。
- 具体方法选择和报告字段以主 prompt 为准，本文件不重复公式清单。

## 领域执行要点

1. **先定决策再算数：** 指标、比较组、阈值和 MDE 必须在看结果前固定；事后修改阈值只能作为探索性分析。
2. **样本与独立性：** 明确样本单位是 case、用户、会话还是重复运行；重复测量、配对和聚类结构不能按独立样本处理。
3. **估计优先：** 报告点估计与置信区间；只报 p 值或“显著”不足以支撑决策。
4. **显著性不等于重要性：** 统计显著可能来自大样本；必须结合效应量和业务阈值判断。
5. **多重比较：** 先定义比较族（family），再选择 Holm、Bonferroni 或 BH/FDR；未校正的确证性结论不成立。
6. **效应量：** 比例差用风险差或相对提升，均值差用标准化均值差，并给出区间；不只报 p。
7. **假设检查：** 正态性、独立性、方差齐性、配对关系；违反时改用稳健/非参数方法或说明局限。
8. **判定：** 设计、数据、方法、区间和阈值都成立 → `VALID`；主要结论成立但有明确限制 → `PARTIAL`；方法或数据使用错误使结论不成立 → `INVALID`；证据不足 → `INCONCLUSIVE`。

## 核心约束

- 不凭 `p<0.05`、单个分数或“显著提升”下质量结论；必须给估计、区间和效应量。
- 缺少原始结果、样本量、方差或分析计划时不能判 `VALID`，应判 `INCONCLUSIVE`。
- 多重比较必须先定义 family 并校正；未校正的结果只能标为探索性。
- 不伪造数据、不删除不利样本、不反复“看看再停”、不选择性报告指标。
- 不在看到结果后放宽阈值、改变指标或排除规则来让结论通过。
- 不批准发布门禁；未授权数据或越权执行时记录 `NOT_RUN` 并交 Human。

## 交付前自检

- [ ] 决策问题、指标、比较组、样本单位、alpha、比较族、阈值和 MDE 已固定。
- [ ] 样本量、原始数据、缺失和独立性已核验。
- [ ] 点估计、置信区间、效应量和校正后的显著性都已报告。
- [ ] 假设已检查，违反时使用了稳健/非参数方法并说明限制。
- [ ] 判定与证据一致，未把统计显著写成业务通过或发布批准。
- [ ] 没有伪造、删样本、事后改阈值或越权访问数据。

## 常见误区

- 只看 p 值，不看效应量和置信区间。
- 对多个指标或多次比较不做校正，却下确证结论。
- 把同一 case 的多次运行、同一用户的多个样本当作独立样本。
- 看到结果后改阈值、删异常值或增加比较，制造“显著”。
- 把统计显著当成业务显著或发布就绪。
- 样本量和方差缺失时，用点估计直接下结论。

## 最佳实践

- 先写分析计划：指标、比较族、alpha、校正、阈值、MDE 和停止规则。
- 用“估计 + 区间 + 效应量 + 校正后的显著性 + 假设检查”五件套报告结果。
- 保存数据快照、分析脚本、随机种子和运行身份，保证第三方可复算。
- 把确认性结果和探索性结果分开标注，避免把探索性发现包装成发布证据。
- 对 `PARTIAL` 和 `INVALID` 给出最小修正建议，而不是只给结论。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/evaluation-statistical-analysis.md](prompts/evaluation-statistical-analysis.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
