---
name: llm-judge-bias-analysis
description: Use this skill when an LLM judge must be checked for position, verbosity, self-preference, style, order, language, and reference-format bias with controlled paired samples and measured effect sizes; triggers include LLM Judge 偏差分析, 评审偏差分析, llm judge bias analysis, and judge bias review.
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

# LLM Judge 偏差分析（中文版）

## 何时使用

- 需要判断 LLM Judge 的判定或评分是否被位置、长度、来源身份、样式、顺序、语言或参考格式影响。
- 需要用成对等义样本、交换位置和长度控制来测量偏差，而不是凭一条输出下结论。
- 需要给出偏差证据、效应量和适用范围，供校准、门禁和 Human 决策使用。
- 需要避免把真实质量差异误报为偏差，或把“没测到偏差”写成“没有偏差”。

## 输出格式选项

- 默认 Markdown + `LJB-##` 偏差发现合同；表格或 JSON 保留相同字段。
- 判定枚举：`UNBIASED`、`PARTIAL`、`BIASED`、`INCONCLUSIVE`。
- 未授权、未执行越权动作时保留 `NOT_RUN`，不伪造判定或效应量。

## 如何使用

1. 阅读并遵循 `prompts/llm-judge-bias-analysis.md`。
2. 固定 Judge 配置、Rubric、样本快照、配对规则、被测维度、容差、重复次数和用途边界。
3. 验证配对等义性：同任务、同事实、同参考，只改变一个被测维度；不等义先修正或排除。
4. 为每个维度做交换位置、匹配长度、盲化身份和重复运行，记录判定、分数、理由与弃权。
5. 计算配对翻转率、分差、方向一致性、弃权和样本量不确定性，区分偏差与真实质量差异。
6. 给出 `LJB-##` 判定、证据、效应量、范围限制和 Human 决策；不修改 Judge，不批准发布。

## 参考文件

- 每次执行必须读取 `prompts/llm-judge-bias-analysis.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/` 下的匹配用例。
- 只有目录实际存在且任务需要时，才读取 `references/`、`examples/` 或 `output-formats.md`，不要假设不存在的资产。

## 领域执行要点

1. **维度覆盖：** 明确区分位置偏差（position，先后槽位）、长度/冗余偏差（verbosity）、自我偏好（self-preference，候选来源身份）、样式（style，格式/语气）、顺序（order，样本与呈现顺序）、语言偏差（language）和参考格式偏差（reference-format）。
2. **受控配对：** 每对样本同任务、同事实、同 Rubric、同参考，仅改变一个维度；A/B 双向交换，长度匹配，来源身份盲化。
3. **先验等义：** 等义性由可信参考或独立人工确认；不等义配对必须修正或排除，不能计入偏差证据。
4. **证据与效应量：** 报告配对翻转率、平均分差、方向一致性、弃权变化、重复次数、样本量或区间，而不是单个例子。
5. **判定规则：** 受测维度全部在预先约定容差内且样本充足 → `UNBIASED`（仅限受测范围）；部分维度通过、部分未测或结果混合 → `PARTIAL`；某维度出现系统性超容差翻转或分差 → `BIASED`；缺对照、缺重复、结果冲突或信息不足 → `INCONCLUSIVE`。
6. **不越界：** 偏差分析不证明 Judge 正确，不等于校准通过，也不授权修改 Judge、放宽容差或进入发布门禁。

## 核心约束

- 没有受控配对和重复测试，不得声称“无偏差”；结论必须限定在受测维度、样本和 Judge 配置内。
- 不把真实质量差异、Rubric 歧义、参考缺失或数据污染写成偏差。
- 不编造配对样本、分数、翻转率、效应量、重复次数或人工结论。
- 只做分析与证据汇总；不修改 Judge、Prompt、Rubric 或数据，不批准发布。
- 涉及生产、隐私或安全数据时脱敏、最小化并遵守授权。

## 交付前自检

- [ ] Judge 版本、Rubric、数据快照、配对设计、容差和重复次数已固定。
- [ ] 每个被测维度都有等义配对与交换/重复证据。
- [ ] 报告翻转率、分差、方向、样本量和不确定性，未用个例代替统计。
- [ ] 判定与证据一致，`UNBIASED` 限定在受测范围。
- [ ] 真实质量差异已排除或标注为质量差异而非偏差。
- [ ] 没有写执行、校准通过、门禁放行或发布结论。

## 常见误区

- 凭一条输出或一次运行就判“无偏差”。
- 用质量不同的样本对比，把真实质量差异当偏差。
- 只交换一次就下结论，忽略样本量、方向一致性和重复运行。
- 把偏差分析写成 Judge 正确性证明、校准通过或发布审批。

## 最佳实践

- 运行前预先注册维度、容差、配对规则、停止条件和判定阈值。
- 每个维度使用多对样本、双向顺序和重复运行，并保留原始判定记录。
- 报告效应量与区间，让第三方能按配对设计和原始输出复算判定。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/llm-judge-bias-analysis.md](prompts/llm-judge-bias-analysis.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
