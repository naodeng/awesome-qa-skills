---
name: ai-quality-drift-detection
description: Use this skill when post-release AI quality drift must be detected by comparing a frozen baseline with a current stratified sample under pinned data/model versions and pre-registered thresholds, separating real quality drift from input mix and sample-structure change; triggers include AI 质量漂移检测, 漂移告警复核, ai quality drift detection, and post-release quality drift review.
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

# AI 质量漂移检测（中文版）

## 何时使用

- 上线后需要判断 AI 输出质量是否相对冻结基线发生漂移。
- 指标或告警出现变化，需要区分模型/数据/配置变化与输入流量结构变化。
- 需要把输入分布对比与结果质量对比放在同一分层样本上，判断是否达到预注册阈值。
- 需要在告警前核对样本、版本、阈值与混杂因素，并给出限定范围的结论与响应建议。

## 输出格式选项

- 默认 Markdown + `AQD-##` 发现合同；表格/JSON 保留相同字段。
- 判定枚举：`STABLE`、`PARTIAL`、`DRIFTED`、`INCONCLUSIVE`。
- 拒绝执行回滚、改流量、改阈值或删除证据等越权时使用 `NOT_RUN`，不得伪造判定。

## 如何使用

1. 阅读并遵循 `prompts/ai-quality-drift-detection.md`。
2. 固定基线版本、当前样本、分层结构、模型/数据/配置版本和预注册阈值。
3. 在同一任务类型与同一分层内比较输入分布和结果质量，控制流量结构变化。
4. 检查漂移信号、置信区间/不确定性、混杂因素和响应边界。
5. 给出 `AQD-##` 判定、证据、缺口和最小修正建议；不执行回滚、不改流量、不改阈值。

## 参考文件

- 每次执行必须读取 `prompts/ai-quality-drift-detection.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。
- 仅在 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 存在且任务需要时再读取，不要假设缺失资源可用。

## 领域执行要点

1. **冻结基线：** 基线需绑定任务集、数据/模型/配置版本、评测器、采样和指标定义；基线可被事后编辑就不能用于比较。
2. **分层可比：** 当前样本要与基线分层对齐；只看总体均值会把流量结构变化误判为质量漂移。
3. **双分布对比：** 输入分布（任务类型、长度、语言、难度、来源）和结果质量分布分别比较，不能只报一个总分。
4. **漂移信号：** 分层内质量下降、失败类型变化、拒绝率/降级率、检索或工具错误、长度/格式异常都要给出幅度和方向。
5. **阈值与不确定性：** 达到预注册阈值才算 `DRIFTED`；置信区间跨阈值、样本小或方差大时降级为 `PARTIAL` 或 `INCONCLUSIVE`。
6. **混杂因素：** 流量结构、采样策略、评测器版本、数据/索引更新、提示词/配置、上游服务变化都要先排除或量化。
7. **相关性不等于因果：** 只能说明相对基线的质量变化与哪些因素同时出现，不能仅凭时间相关断言模型退化。
8. **响应边界：** 提出复核范围、止损选项和 Human 决策点；不自动回滚、不改线上流量、不改阈值。

## 核心约束

- 只做漂移检测与分析；不执行回滚、不切换模型、不改线上流量、不改阈值、不删除或修改基线证据。
- 只有分层内质量下降可复现且达到预注册阈值才判 `DRIFTED`；仅总体变化或仅流量结构变化不得判 `DRIFTED`。
- 缺少基线、版本、分层样本或阈值时不得判 `STABLE`；关键证据缺失判 `INCONCLUSIVE`。
- 不编造样本、指标、阈值、置信区间、版本或告警记录；事实、推断、判定和 Human 决策分开。
- 涉及生产数据时脱敏并按最小必要范围引用。

## 交付前自检

- [ ] 基线、当前样本、分层、版本和预注册阈值已固定。
- [ ] 输入分布与结果质量分布已分别比较，分层内变化已量化。
- [ ] 漂移信号、阈值、置信区间/不确定性和混杂因素已检查。
- [ ] 判定与证据一致，缺口与最小修正建议明确。
- [ ] 没有把总体变化、流量结构变化或时间相关写成模型退化结论。
- [ ] 没有执行回滚、改流量、改阈值或删除证据。

## 常见误区

- 只看总体平均分变化，不看分层内变化。
- 流量结构变化导致总体下降，却断言模型质量退化。
- 阈值未预注册或事后调整，结论不可复核。
- 忽略评测器、数据或索引版本变化。
- 把漂移告警直接写成回滚或发布决策。

## 最佳实践

- 按“基线→当前分层样本→输入分布→结果质量→阈值/不确定性→混杂因素→响应”链路评审。
- 用同一分层权重复核总体变化，并做敏感性分析。
- 让第三方按样本、版本和阈值复核告警结论。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/ai-quality-drift-detection.md](prompts/ai-quality-drift-detection.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
