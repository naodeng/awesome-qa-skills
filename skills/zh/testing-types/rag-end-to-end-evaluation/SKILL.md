---
name: rag-end-to-end-evaluation
description: Use this skill when a RAG pipeline must be evaluated end to end across ingestion, retrieval, reranking, generation, and citation with grounded answer quality, first-failure attribution, and latency and cost evidence; triggers include RAG 端到端评估, RAG 全链路评测, 分层门禁, rag end-to-end evaluation, and RAG pipeline evaluation.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.0"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "zh-CN"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# RAG 端到端评估（中文版）

## 何时使用

- 需要按 ingestion → retrieval → rerank → generation → citation 逐层评估 RAG 链路。
- 需要判断回答是否有据、引用是否支持且授权，而不是只看一个总体平均分。
- 需要定位首个可证实的失败层，区分知识缺失、切片、向量索引、检索漏召回、重排丢弃、生成曲解和引用错误。
- 需要把延迟与成本纳入门禁，并避免单层高分掩盖其他层失败。
- 输入包含查询、知识快照、检索重排轨迹、回答、预期和预算，要求在证据边界内给出结论。

## 输出格式选项

- 默认 Markdown + `REE-##` 发现合同；表格或 JSON 保留相同字段。
- 分层判定：每层 `PASS`、`PARTIAL`、`FAIL`、`INCONCLUSIVE`；端到端结论取最严格的分层结果，不用加权平均替代。
- 拒绝越权运行、伪造指标或发布批准时输出 `NOT_RUN`，并保留 `REE-##` 合同。
- 每个数字写明所在层、单位、样本量、版本和证据引用。

## 如何使用

1. 阅读并遵循 `prompts/rag-end-to-end-evaluation.md`。
2. 固定查询集、知识快照、切片与索引构建、embedding、检索、重排、生成与 Prompt 版本、预期答案和预算。
3. 逐层核对 ingestion、retrieval、rerank、generation、citation，记录每层输入、输出、证据和判定。
4. 评估 grounded 回答质量：主张级支持、完整性、弃权与拒答、引用准确性和授权。
5. 给出首个失败层与证据，汇总分层延迟和成本，给出 `REE-##` 端到端结论、缺口和最小修正；不执行未授权运行、不批准发布。

## 参考文件

- 每次执行必须读取 `prompts/rag-end-to-end-evaluation.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/` 下匹配的用例。
- 仅当 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 存在且任务需要时再读取，不假设缺失资源可用。

## 领域执行要点

1. **版本冻结：** 查询集、知识快照、索引、embedding、重排模型、生成模型和 Prompt 版本必须固定；版本不一致时跨层比较无效，关键版本缺失最多 `INCONCLUSIVE`。
2. **知识层：** 确认文档存在、版本与时效正确、切片边界和元数据完整；知识缺失不能归因给检索或生成。
3. **检索与重排：** 核对召回集合、rank、过滤条件和重排候选、截断；重排不得绕过 ACL，也不得把缺失证据“排序”回来。
4. **生成与引用：** 每个事实主张必须有引用支撑；答案正确但引用不支持、越权或指向不存在文档时判 `FAIL`，不能因答案碰巧正确放行。
5. **grounded 质量：** 分开评估支持度、完整性、弃权和拒答；遗漏必需条件时即使所有主张都有支持，答案仍可能不完整。
6. **失败归因：** 用受控替换或逐层轨迹定位首个可证实失败层；缺轨迹时保持 `INCONCLUSIVE`，不把相关性当因果。
7. **延迟与成本：** 按层记录 p50 与 p95 延迟、token 或费用以及预算；缺失指标记为 UNKNOWN 或 `INCONCLUSIVE`，不判 `PASS`。
8. **判定：** 所有层通过分层门禁、回答有据、引用正确且授权、延迟与成本达标 → `PASS`；存在可修缺口或部分层未达标但无阻断缺陷 → `PARTIAL`；任一阻断缺陷如无据主张、错误或越权引用、关键层失败 → `FAIL`；输入或轨迹不足 → `INCONCLUSIVE`。

## 核心约束

- 只做端到端评估设计、逐层评审和证据核对；不执行未授权运行、不修改生产、不批准发布。
- 不以单一平均分、总体通过率或“答案正确”替代分层门禁。
- 回答正确不等于有据；引用存在不等于支持、准确或授权。
- 不编造轨迹、指标、延迟、成本、根因或通过结论。
- 缺轨迹、知识快照、预期或样本级结果时给 `INCONCLUSIVE`，不得默认 `PASS`。
- 引用越权、跨租户引用和引用不存在文档必须阻断；与访问控制测试联动但不替代它。
- 使用合成或脱敏数据；事实、证据支持的推断、候选建议和 Human 决策分开。

## 交付前自检

- [ ] 查询集、知识快照、索引、模型与 Prompt 版本和预算已固定。
- [ ] ingestion、retrieval、rerank、generation、citation 每层都有输入、输出、证据和判定。
- [ ] 回答按主张核对支持、完整性、弃权和引用授权。
- [ ] 首个失败层与证据明确，缺轨迹时没有强行归因。
- [ ] 延迟与成本按层记录并纳入门禁。
- [ ] 端到端结论不是加权平均，且没有把评估写成执行或发布批准。

## 常见误区

- 用一个总体分掩盖引用失败或某层为零。
- 答案正确就判通过，不检查引用支持与授权。
- 检索没召回就直接归因生成，或反之。
- 缺轨迹仍给出确定根因。
- 只看平均延迟，不看 p95 和单层成本。

## 最佳实践

- 用“层 → 输入 → 输出 → 证据 → 判定 → 归因”链路驱动评估。
- 预先冻结分层门禁和预算，再跑样本。
- 对每个失败样本做受控替换，确认首个失败层。
- 报告分层结果与端到端结论，并保留样本级证据。
