---
name: llm-uncertainty-calibration
description: Use this skill when a model's explicit confidence must be checked against observed accuracy on verifiable labels, using fixed confidence bins, ECE and Brier scores, over- or under-confidence analysis, and abstention handling; triggers include LLM 不确定性校准, 置信度校准评审, 概率校准分析, LLM uncertainty calibration, and confidence calibration review.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.6"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "zh-CN"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# LLM 不确定性校准（中文版）

## 何时使用

- 模型输出显式置信度或概率，需要判断它与可核验标签上的实际准确率是否一致。
- 需要按固定分箱计算 ECE、Brier 分数，并报告每箱样本量与覆盖率。
- 需要识别系统性过度自信或自信不足，并区分总体表现与关键分层。
- 需要处理弃权（abstention）：拒答样本既不算对也不算错，且不能从结论中静默消失。
- 不适用于 Judge 准入校准、纯准确率评测，或从语气和措辞推断概率。

## 输出格式选项

- 默认 Markdown + `LUC-##` 校准合同；表格或 JSON 保留相同字段。每次评审都必须至少输出一条 `LUC-##` 合同，包括证据不足时的 `INCONCLUSIVE` 和拒绝执行时的 `NOT_RUN`；将判定和缺口写入合同，不因缺少指标而省略合同。
- 判定枚举：`CALIBRATED`、`PARTIAL`、`MISCALIBRATED`、`INCONCLUSIVE`。
- 拒绝越权或未执行校准时记 `NOT_RUN`；它是边界标记，不是第五种判定。
- 校准判定与发布决定分开：判定是证据结论，发布由 Human 决定。

## 如何使用

1. 阅读并遵循 `prompts/llm-uncertainty-calibration.md`。
2. 固定标签集及其定义、置信度字段与提取规则、模型和提示版本、样本分层、分箱方案、预注册容差与弃权处理。
3. 校验标签可核验且独立、置信度显式可解析、总样本量与每箱样本量足够；缺任何一项不能判 `CALIBRATED`。
4. 逐箱统计样本量、平均置信度、实际准确率，计算 ECE 与 Brier，报告覆盖率、弃权率以及过/欠自信的方向和幅度。
5. 每次评审都输出至少一条 `LUC-##` 合同，写明判定、证据、缺口和最小修正；证据不足时在合同中给出 `INCONCLUSIVE`，拒绝执行时在合同中记录 `NOT_RUN`；不调用模型、不改参数或分箱、不批准发布。

## 参考文件

- 每次执行必须读取 `prompts/llm-uncertainty-calibration.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/` 下的匹配用例。
- 只有目录实际存在且任务需要时，才读取 `references/`、`examples/` 或 `output-formats.md`，不要假设不存在的资产。

## 领域执行要点

1. **显式置信度：** 只接受模型直接输出的数值概率，或预定义等级到概率的固定映射；不从语气、措辞、长度或表情推断概率。没有置信度字段即不可计算，给 `INCONCLUSIVE`。
2. **可核验标签：** 标签独立于模型自评，标签定义、标注者、裁决和版本已冻结；用模型输出当标签或标签不可核验时给 `INCONCLUSIVE`。
3. **分箱与 ECE：** 分箱边界在看结果前固定；每箱报告 n、平均置信度、实际准确率和差值；空箱与小箱按预声明规则处理，不静默合并。ECE 是样本量加权的 |准确率 − 置信度| 之和。
4. **Brier 分数：** 需要概率与 0/1 结果；多分类时说明归约方式；报告样本量、基准率和缺失值处理。
5. **过/欠自信：** 按箱与关键分层标出差值符号和幅度；系统性过度自信比个别箱的随机波动更严重。
6. **弃权与覆盖：** 弃权样本单独统计，不混入正确或错误；校准在作答子集上计算并同时报告覆盖率；高弃权不能被写成高校准。
7. **样本量与分层：** 报告总 n 以及每箱、每层 n；小样本给出不确定性，不用总体 ECE 达标掩盖关键层失败。
8. **判定规则：** 预注册容差内、分箱证据完整、弃权已交代 → `CALIBRATED`；仅有非阻断缺口（例如部分小箱或次要分层缺失）→ `PARTIAL`；ECE 超容差或存在系统性过/欠自信 → `MISCALIBRATED`；置信度缺失、标签不可核验、样本不足或容差未预注册 → `INCONCLUSIVE`。

## 核心约束

- 只在授权范围内做静态校准分析；不调用模型、不重新采样、不改提示或置信度提取、不批准发布。
- 不编造标签、置信度、样本量、分箱统计、ECE、Brier 或弃权率。
- 不从语气推断概率；不把作答样本的高置信当成校准证据。
- 不在看结果后改分箱、容差或分层；事后调整为违规，不能据此判 `CALIBRATED`。
- 没有置信度字段或标签不可核验时给 `INCONCLUSIVE`，不能用其他信号替代。
- 总体 ECE 达标但关键分层失败，或高弃权使证据不足时，不得判 `CALIBRATED`。
- 用户要求执行、访问生产或发布时，输出 `NOT_RUN`、`未授权` 和 `Human`，只交付受限评审。

## 交付前自检

- [ ] 标签集、标签定义、置信度字段、模型/提示版本、分箱方案和容差已固定。
- [ ] 每箱 n、平均置信度、实际准确率、ECE、Brier 与总样本量已报告。
- [ ] 过/欠自信的方向与幅度已标出，关键分层未被总体结果掩盖。
- [ ] 弃权率与覆盖率已单独报告，并说明对结论的影响。
- [ ] 判定与证据一致；缺置信度或标签不可核验时未判 `CALIBRATED`。
- [ ] 没有调用模型、修改分箱/容差、批准发布或写成发布结论。

## 常见误区

- 把“模型自称 95% 确信”直接当成 95% 正确率。
- 只看总体 ECE，忽略关键分层的系统性过度自信。
- 用语气、措辞或回答长度猜概率。
- 把弃权样本当成正确，或直接从分母删除。
- 看到结果后调整分箱或容差，使 ECE 落入容差。
- 把 `CALIBRATED` 判定写成可以发布。

## 最佳实践

- 先冻结标签、置信度提取、分箱和容差，再看结果。
- 用“箱 → n → 平均置信度 → 实际准确率 → ECE 贡献”表留证。
- 对每个关键分层单独给结论与不确定性，再给出总体判定。
- 把弃权与覆盖、校准判定、Human 发布决定分开记录。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/llm-uncertainty-calibration.md](prompts/llm-uncertainty-calibration.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
