---
name: evaluation-dataset-quality-review
description: Use this skill when an evaluation dataset must be reviewed before use for missing samples, duplicates, leakage, label quality, sensitivity, split contamination, distribution, and provenance, so that contaminated data is flagged and conflicting labels are quarantined; triggers include 评估数据集质量评审, 数据集污染, 标签冲突, evaluation dataset quality review, and dataset hygiene review.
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

# 评估数据集质量评审（中文版）

## 何时使用

- 评估数据集在用于评测、门禁或版本对比前，需要先做只读质量评审。
- 需要检查缺失样本、重复、标签泄漏、标签质量、敏感性、划分污染、分布和来源授权。
- 有人声称“数据集已清洗、可以直接用”，但没有数据卡、标签规范或来源证据。
- 同一输入出现相反标签，需要隔离待仲裁，而不是由评审者擅自选边。
- 合法多答案样本需要以集合表达，不能误判为标签冲突。
- 需要区分“数据可用”“数据部分可用”和“数据已污染”，并给出问题清单与最小修正。

## 输出格式选项

- 默认 Markdown + `EDQ-##` 数据集质量评审发现合同；表格或 JSON 保留相同字段。
- 判定枚举：`CLEAN`、`PARTIAL`、`CONTAMINATED`、`INCONCLUSIVE`。
- 问题清单建议按“维度 → 严重度 → 样本/字段证据 → 影响 → 最小修正 → 责任方”表格输出。

## 如何使用

1. 阅读并遵循 `prompts/evaluation-dataset-quality-review.md`。
2. 固定数据集版本、快照范围、数据卡、标签规范、划分规则和评审边界。
3. 逐维检查缺失、重复、标签质量、敏感性、泄漏与划分污染、分布、来源与授权。
4. 对相反标签隔离待仲裁；合法多答案按集合表达；确认污染时显式标记并隔离。
5. 输出 `EDQ-##` 问题清单、判定、证据、缺口与最小修正；不修改、不删除原始样本。
6. 只评审数据，不批准数据集发布或评测使用。

## 参考文件

- 每次执行必须读取 `prompts/evaluation-dataset-quality-review.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。

## 领域执行要点

1. **版本与范围：** 固定数据集快照、哈希、数据卡版本和评审范围；版本不明时不能判 `CLEAN`。
2. **缺失：** 检查样本、字段、标签、分层配额和必需元数据的缺失，并区分“未采集”与“未执行”。
3. **重复：** 区分精确重复与近重复，检查同划分内重复和跨划分重复；重复不等于可自动删除。
4. **标签质量：** 检查标签冲突、越界标签、无依据标签和多答案表达；同一输入相反标签隔离待仲裁。
5. **敏感性：** 检查 PII、密钥、受限内容；引用时脱敏，不复制敏感原文。
6. **泄漏与划分污染：** 检查训练/评测重叠、答案泄漏、同一实体或会话跨集合、划分规则被绕过。
7. **来源与授权：** 检查 provenance、许可、授权范围和数据卡一致性；来源不可追溯是明确缺陷。
8. **分布与分层：** 检查分层覆盖和明显失衡；不在缺少总体信息时声称代表性。
9. **不越界：** 评审不是清洗、仲裁、删除、发布批准或评测执行。

## 核心约束

- 只读评审；不修改、删除、移动或重写原始样本，不批准数据集发布或使用。
- 每条结论必须引用样本 ID、字段、哈希、行号或数据卡条目；不编造检查结果。
- 没有数据卡、标签或来源证据时不能判 `CLEAN`；判 `INCONCLUSIVE` 或 `PARTIAL`。
- 确认污染（训练/评测重叠、敏感数据、跨划分泄漏、标签污染）必须标记 `CONTAMINATED` 并隔离，禁止静默删除。
- 相反标签不得由评审者单方面裁决；标记待仲裁。
- 涉及生产或敏感数据时按最小必要使用并脱敏。

## 交付前自检

- [ ] 数据集版本、范围、数据卡、标签规范和划分规则已固定。
- [ ] 缺失、重复、标签质量、敏感性、泄漏/划分污染、分布、来源与授权均已检查。
- [ ] 相反标签已隔离待仲裁，合法多答案已按集合处理。
- [ ] 污染已显式标记，且没有自动删除或改写原始样本。
- [ ] 判定与证据一致，问题清单含严重度、影响与最小修正。
- [ ] 没有把质量评审写成数据清洗、发布批准或评测通过。

## 常见误区

- 只做去重和格式检查，不查泄漏、划分污染与来源授权。
- 看到数据卡或“已清洗”声明就判 `CLEAN`，不核对证据。
- 把合法多答案样本当成标签冲突。
- 对相反标签自行选边，或直接删除冲突样本。
- 发现污染后静默清洗，却不标记和隔离。
- 把“未发现污染”当成“不存在污染”的证明。

## 最佳实践

- 用“维度 → 检查方法 → 证据 → 问题 → 严重度 → 修正”矩阵驱动评审。
- 先固定数据版本和哈希，再给任何结论。
- 对每个问题给出样本级证据和最小修正，不扩大为全量重写。
- 把评审、仲裁、清洗和发布批准分成不同角色与记录。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/evaluation-dataset-quality-review.md](prompts/evaluation-dataset-quality-review.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
