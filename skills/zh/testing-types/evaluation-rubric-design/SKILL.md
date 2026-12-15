---
name: evaluation-rubric-design
description: Use this skill when an evaluation rubric must be designed for a task from its goal, failure modes, and scoring examples, with mutually exclusive levels, observable anchors, hard fails, abstention, and calibrated weighting; triggers include 评估量规设计, 评估量规校准, evaluation rubric design, and rubric calibration review.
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

# 评估量规设计（中文版）

## 何时使用

- 需要为 LLM 或 Agent 输出、RAG 回答或人工评审设计可复现的评分量规。
- 需要把“好/不好”变成互斥等级、可观察锚点、硬失败与弃权规则。
- 需要处理“流畅但事实错误”“简短但正确”这类评分陷阱。
- 需要为评测、标注或门禁提供可校准、可复核的评分标准。

## 输出格式选项

- 默认 Markdown + `EVR-##` 量规合同；表格或 JSON 保留相同字段与判定枚举。
- 判定枚举：`CALIBRATED`、`PARTIAL`、`AMBIGUOUS`、`INCONCLUSIVE`。

## 如何使用

1. 阅读并遵循 `prompts/evaluation-rubric-design.md`。
2. 固定任务目标、输出类型、失败模式、评分示例与使用场景。
3. 检查维度、等级互斥性、可观察锚点、硬失败、弃权与权重校准。
4. 给出 `EVR-##` 判定、证据、缺口和最小修正；不批准未经校准的权重。
5. 只设计并评估量规，不替代评分执行、指标汇总或发布审批。

## 参考文件

- 每次执行必须读取 `prompts/evaluation-rubric-design.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/` 下的对应用例。

## 领域执行要点

1. **等级互斥：** 同一维度的等级必须互斥且可判定；同一个答案不能同时落入两个等级，重叠即 `AMBIGUOUS`。
2. **可观察锚点：** 锚点描述输出中可观察的事实（是否给出引用、是否声明不确定、是否可执行），不用“好/专业/合理”这类主观词。
3. **硬失败：** 明确哪些违规无论其他维度多好都判失败（编造引用、违背权威依据、越权动作、泄露隐私）；硬失败优先于加权总分。
4. **事实维度独立：** 流畅、完整、语气好不能抵消事实错误；事实错误的回答在事实维度必须失败。
5. **简短正确可过：** 只按锚点判断，不奖励长度或铺陈；简短但正确的回答可以拿满该维度的分。
6. **弃权与权重：** 必须定义证据不足时的弃权规则（弃权不等于通过）；不得使用未经校准的统一权重。
7. **示例校准：** 评分示例要覆盖每个等级与硬失败，包括“流畅但错误”“简短但正确”两类陷阱样例。

## 核心约束

- 不设置未经校准的统一权重；无校准时按维度报告或依赖硬失败。
- 不把流畅度、长度或自信语气当作正确性。
- 不编造失败模式、评分示例、校准证据或评审结果。
- 等级重叠、缺可观察锚点、缺硬失败或缺弃权规则时不得判 `CALIBRATED`。

## 交付前自检

- [ ] 任务目标、输出类型、失败模式、评分示例与场景已固定。
- [ ] 维度与等级互斥，每个等级都有可观察锚点。
- [ ] 硬失败、弃权规则与权重立场明确。
- [ ] 示例覆盖流畅但错误、简短但正确与硬失败。
- [ ] 判定与证据一致，缺口与最小修正明确。

## 常见误区

- 用“优秀/良好/一般/差”做等级，却不写可观察锚点。
- 让流畅但事实错误的回答拿高分。
- 因为回答短就判低分。
- 对维度做等权平均，却没有校准依据。

## 最佳实践

- 先定失败模式，再定维度，最后写互斥等级与锚点。
- 为每个等级写清“满足什么可观察条件”，并各配一个样例。
- 让硬失败先于总分，让弃权先于猜测。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/evaluation-rubric-design.md](prompts/evaluation-rubric-design.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
