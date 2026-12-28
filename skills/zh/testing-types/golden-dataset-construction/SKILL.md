---
name: golden-dataset-construction
description: Use this skill when a golden dataset must be built from candidate samples with an authoritative basis and labeling rules, through double independent labeling, adjudication, and frozen answers with provenance; triggers include 黄金数据集构建, 黄金集冻结, golden dataset construction, and golden dataset review.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.3"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "zh-CN"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# 黄金数据集构建（中文版）

## 何时使用

- 需要把候选样本（问答对、任务、轨迹、判定样本）构建为可长期复用的黄金数据集。
- 需要确定哪些标签可以冻结为真值、哪些必须仲裁、哪些必须排除。
- 需要区分“多人或多模型给出相同答案”与“存在权威依据的真值”。
- 需要为评测、回归或基准提供带来源与版本的冻结答案。

## 输出格式选项

- 默认 Markdown + `GDC-##` 构建合同；表格或 JSON 保留相同字段与判定枚举。
- 判定枚举：`FROZEN`、`PARTIAL`、`DISPUTED`、`INCONCLUSIVE`。

## 如何使用

1. 阅读并遵循 `prompts/golden-dataset-construction.md`。
2. 固定候选样本、权威依据、标注规则、标注者身份与冻结版本。
3. 检查双人独立标注、一致性、冲突仲裁、冻结答案与来源。
4. 给出 `GDC-##` 判定、证据、排除项和最小修正；不写入未仲裁或依据缺失的答案。
5. 只做数据集构建与冻结判定，不替代评测设计、指标计算或发布审批。

## 参考文件

- 每次执行必须读取 `prompts/golden-dataset-construction.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/` 下的对应用例。

## 领域执行要点

1. **权威依据优先：** 每个冻结答案必须引用可追溯来源（政策文档版本、章节、工单、规范）；无可追溯来源的答案不得冻结。
2. **双人独立标注：** 两名标注者在互不可见的前提下独立标注，记录标注者 ID、时间与规则版本；同一人重复标注或互相可见的标注不算独立。
3. **仲裁前置：** 标签冲突必须先仲裁，记录仲裁人、理由与依据；未仲裁的冲突不得进入黄金集。
4. **冻结快照：** 冻结需记录数据集与样本版本、答案、来源、冻结时间与冻结人；冻结后的变更必须生成新版本并重新仲裁。
5. **模型共识不是真值：** 多模型一致只能作为候选信号，不能替代人工标注与权威依据。
6. **排除可审计：** `DISPUTED`、依据缺失、来源未授权的样本必须写明排除原因，不能静默丢弃。

## 核心约束

- 不以模型共识、投票多数或标注者自信当作真值。
- 不编造样本、标注者、来源、授权状态或仲裁结论。
- 冲突未仲裁、依据缺失、来源未授权的样本不得判 `FROZEN`。
- 涉及隐私、授权或合规样本时按最小化与脱敏处理。

## 交付前自检

- [ ] 候选样本、权威依据、标注规则、标注者与版本已固定。
- [ ] 双人独立标注与一致性已检查，冲突已仲裁或标为 `DISPUTED`。
- [ ] 每个冻结答案都有可追溯来源与冻结记录。
- [ ] 排除项、缺口与最小修正明确，判定与证据一致。
- [ ] 没有把模型共识、多数投票或“看起来对”写成真值。

## 常见误区

- 把多个模型答案一致当作黄金标签。
- 只做单次标注就宣布冻结。
- 冲突样本“先放进去，以后再仲裁”。
- 冻结后原地改答案，不升版本、不留来源。

## 最佳实践

- 用“样本→双标→一致性→仲裁→来源→冻结”流水线驱动构建。
- 为每类冲突定义仲裁人与仲裁时限。
- 冻结时保存不可变快照与来源引用，冻结后只追加新版本。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/golden-dataset-construction.md](prompts/golden-dataset-construction.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
