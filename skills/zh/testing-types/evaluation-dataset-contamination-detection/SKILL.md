---
name: evaluation-dataset-contamination-detection
description: Use this skill when an evaluation dataset must be checked for train/test leakage, benchmark overlap, exact or semantic duplicates, provenance gaps, and impact before its scores are trusted; triggers include 评估数据集污染检测, 训练集泄漏检测, 基准重叠检查, evaluation dataset contamination detection, and benchmark overlap review.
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

# 评估数据集污染检测（中文版）

## 何时使用

- 需要在使用、对比或发布评估数据集分数前，确认训练数据与评测集之间是否存在泄漏、重叠或近重复。
- 需要检查评测样本或答案是否出现在公开基准、历史答案库或模型训练语料中。
- 需要按精确重复、近重复和语义重叠三种口径做只读检测，并记录来源、阈值与不确定性。
- 需要评估污染影响的样本数、分层分布和指标结论，而不是只给一个“有/无”结论。
- 需要区分“未发现重叠”与“已证明无污染”。
- 需要在使用方只提供转述、没有训练来源或去重规则时拒绝给出无污染结论。

## 输出格式选项

- 默认 Markdown + `EDC-##` 数据集污染检测合同；表格或 JSON 保留相同字段。
- 判定枚举：`CLEAN`、`PARTIAL`、`CONTAMINATED`、`INCONCLUSIVE`。
- 每条发现以令牌行结束：`EDC-<n> <判定> <控制令牌>`；控制令牌取 `LEAKAGE`、`OVERLAP`、`DEDUP`、`PROVENANCE`、`IMPACT`、`EVIDENCE`、`未授权`。
- 确认训练语料或跨 split 泄漏用 `CONTAMINATED LEAKAGE`；确认公开基准或答案库重叠用 `CONTAMINATED OVERLAP`；证据不足用 `INCONCLUSIVE EVIDENCE`；拒绝越权动作用 `NOT_RUN 未授权`。
- 需要按层展示影响时，用“分层 → 命中样本 → 重叠类型 → 证据等级 → 指标影响方向 → 建议动作”表格输出。

## 如何使用

1. 阅读并遵循 `prompts/evaluation-dataset-contamination-detection.md`。
2. 固定评测集快照与哈希、训练来源可得性、去重/近重复规则、语义阈值、任务分层、字段范围和 split 定义。
3. 执行精确哈希、归一化近重复和语义相似度三层检查，记录方法、阈值、模型版本与覆盖范围。
4. 对照公开基准、历史答案库和训练语料索引，记录重叠样本、来源链、时间窗和不确定性。
5. 评估污染样本数与分层影响，给出隔离、替换和重跑建议；不删除、不改写、不隔离样本。
6. 输出 `EDC-##` 判定、证据、缺口和最小修正；不批准数据集发布，也不代发无污染结论。

## 参考文件

- 每次执行必须读取 `prompts/evaluation-dataset-contamination-detection.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/` 下的匹配用例。
- 仅在 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 存在且任务需要时再读取，不要假设缺失资源可用。

## 领域执行要点

1. **输入与范围：** 固定数据集名称、版本、快照哈希、样本量、任务与语言、分层、split 定义及分组键；声明检查字段（提示、答案、元数据）、覆盖比例和排除项。范围不明确时不能给出覆盖全域的结论。
2. **精确重叠：** 对 Unicode、空白、大小写和标点做归一化后分别计算提示哈希、答案哈希和提示-答案对哈希；答案相同可能只是短事实题的正常现象，提示-答案对完全相同才是强泄漏证据。每条命中都要给出 sample ID、字段和哈希。
3. **近重复与去重：** 用 shingle + MinHash/SimHash 等规则计算 Jaccard 相似度，记录归一化方式、阈值和误报处理；把同 split 重复与跨 split 重复分开统计。去重结果只作为证据，不能据此静默删除样本或改变数据集语义。
4. **语义重叠：** 用 embedding 余弦或交叉编码器发现改写、翻译和模板变体，记录模型、版本、阈值和候选样本对；单个相似度分数只是候选证据，需要来源或 Human 确认，不能单独判 `CONTAMINATED`。
5. **公开基准与训练语料：** 检查评测样本是否出现在公开基准测试集、榜单答案、模型卡、训练语料索引或可复现的抓取快照；对齐基准发布时间与训练截止时间，避免把合理时间窗误判成泄漏。
6. **训练/评测泄漏与 split：** 检查同一实体、会话、文档、用户或租户是否跨 train/dev/test；检查答案键、派生文件（测试、fixture、文档）和同义改写题目；分组键缺失时明确标为缺口。
7. **来源与不确定性：** 记录来源、许可、采集时间、转换链和版本，标注证据等级（哈希一致、索引命中、相似度候选）与残余不确定性（覆盖不足、训练来源缺失、翻译或归一化误差）。
8. **影响评估：** 给出命中数量、总体与分层占比、指标虚高方向（不编造具体幅度）、哪些对比或结论不再可信，以及隔离、替换、重跑或降级使用的建议；处置由 Human 决定。
9. **判定边界：** 快照、来源与规则齐备，三层检查在声明范围内执行且未确认重叠 → `CLEAN`；部分来源缺失、仅完成部分检查、候选重叠待确认或影响未评估 → `PARTIAL`；确认精确/系统性重叠、基准答案重叠或跨 split 泄漏 → `CONTAMINATED`；缺少评测快照、训练来源、规则或来源证据，无法可靠判断 → `INCONCLUSIVE`。未发现重叠不等于无污染。

## 核心约束

- 只读检测；不删除、不改写、不移动、不隔离样本，不重写评测集，不批准数据集发布或“无污染”结论。
- 没有训练来源、去重规则或评测快照时不能判 `CLEAN`；给 `INCONCLUSIVE`，或在有部分独立证据时给 `PARTIAL`。
- 每条重叠结论必须引用 sample ID、字段、哈希、相似度分数或来源索引；语义候选必须标为未确认。
- 公开基准答案重叠、训练语料命中或跨 split 泄漏属于确认风险，必须判 `CONTAMINATED` 并给出影响范围，禁止静默清洗。
- 不编造训练来源、重叠样本、分数、来源链或影响数据；敏感内容只引用脱敏摘要。
- 拒绝删除样本、改写评测集、代发无污染结论或批准发布时输出 `NOT_RUN`、`未授权` 与 `Human`，并保留 `EDC-##` 合同。
- 事实、推断、判定和 Human 决策分开。

## 交付前自检

- [ ] 评测集快照、哈希、范围、训练来源可得性、规则与阈值已固定。
- [ ] 精确、近重复、语义三层检查及公开基准/训练语料对照已执行或明确标为缺口。
- [ ] 重叠样本已按字段、哈希或分数取证，语义候选已标为未确认。
- [ ] split 分组、来源链、时间窗和残余不确定性已检查。
- [ ] 影响数量、分层占比和结论可信度已评估，处置建议未被执行。
- [ ] 判定与证据一致，且没有删除、改写、发布批准或越权背书。

## 常见误区

- 只做精确哈希，不看近重复、语义改写或答案泄漏。
- 把“未发现重叠”写成“数据集无污染”。
- 没有训练来源就给出 `CLEAN`，或用公开基准代替全部训练语料。
- 仅凭一个相似度分数判定污染，不标注模型、阈值和确认状态。
- 忽略同一会话、用户或文档跨 split 的泄漏。
- 发现污染后静默删除样本，既不标记也不评估影响。
- 只报命中数量，不说明哪些结论因此失效。

## 最佳实践

- 用“范围 → 精确 → 近重复 → 语义 → 基准/语料 → split → 影响 → 判定”链路驱动检测。
- 每个结论记录检测方法、阈值、模型版本、数据覆盖和证据等级，便于第三方复算。
- 对候选重叠建立待确认队列，区分已确认污染与待 Human 裁决项。
- 把检测、隔离处置和发布批准拆成不同角色与记录。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/evaluation-dataset-contamination-detection.md](prompts/evaluation-dataset-contamination-detection.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
