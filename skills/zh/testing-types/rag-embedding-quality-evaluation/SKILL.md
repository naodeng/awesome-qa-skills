---
name: rag-embedding-quality-evaluation
description: Use this skill when a RAG embedding model or vector index must be evaluated for semantic retrieval quality, domain fit, multilingual behavior, dimension and version compatibility, and evaluation-set validity; triggers include RAG 嵌入质量评估, 嵌入质量评审, embedding quality evaluation, and embedding model selection review.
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

# RAG 嵌入质量评估（中文版）

## 何时使用

- 需要判断 embedding 模型、版本、维度、归一化和距离度量能否支撑语义检索。
- 领域术语、内部缩写、代码、表格或多语言场景需要证据化评估，而不是只看公共榜单。
- 需要比较 base 模型、微调模型、不同供应商或升级版本，并判断评测集是否足以支撑结论。
- 需要区分“向量已写入索引”与“嵌入质量能支撑召回、排序和权限过滤”。

## 输出格式选项

- 默认 Markdown + `REQ-##` 评估合同；表格或 JSON 保留相同字段。
- 判定枚举：`EFFECTIVE`、`PARTIAL`、`INEFFECTIVE`、`INCONCLUSIVE`。
- 拒绝越权训练、索引变更或发布时输出 `NOT_RUN`，同时保留 `REQ-##` 合同。

## 如何使用

1. 阅读并遵循 `prompts/rag-embedding-quality-evaluation.md`。
2. 固定模型标识（名称、版本、revision 或哈希）、维度、归一化、距离度量、索引类型、切分版本、查询集与标注、过滤规则和 top-k。
3. 检查语义召回、领域适配、多语言分段、维度与版本兼容、评测集有效性以及索引一致性。
4. 给出 `REQ-##` 判定、证据、缺口和最小修正；不训练、不微调、不重建生产索引、不切换模型。
5. 只评审嵌入质量，不替代检索测试、端到端答案评估、成本延迟决策或发布审批。

## 参考文件

- 每次执行必须读取 `prompts/rag-embedding-quality-evaluation.md`。
- `evals/` 是维护者验证 Skill 的开发材料；执行实际嵌入评估时只使用当前请求提供的证据，不读取开发 Eval，也不声称本地 Eval 文件存在或缺失。用户明确要求编写或审查该 Skill 的 Eval 时，才读取对应用例。

## 领域执行要点

1. **语义召回：** 固定查询与相关性标注，报告 recall@k、MRR 或 nDCG 代理；覆盖同义改写、缩写、否定和硬负例；区分未召回与排序靠后。
2. **领域适配：** 行业术语、产品名、内部缩写、代码和表格；base、微调与领域模型的比较必须使用领域评测集，不能用户外榜单代替。
3. **多语言：** 语料与查询语言分布；单语、跨语言和混合语言场景；分词与归一化（CJK、大小写、Unicode）；按语言分别报告，不合并掩盖单语言失败。
4. **维度与版本：** 模型名、版本、revision、维度、归一化、距离度量和量化方式；维度或度量变化必须重建索引并重新嵌入；升级要在同查询、同标注下对比。
5. **评测集：** 查询构造、相关性标注、标注者一致性、dev 与 holdout 划分、意图与硬负例覆盖、训练泄漏、样本量和置信区间；基线必须版本化。
6. **索引一致性：** embedding 与索引 schema、归一化、metric 对齐；混用不同模型或维度的向量会产生不可比距离；检查缺失、陈旧和重复向量。
7. **安全与合规：** 嵌入可能携带敏感信息；租户或 ACL 过滤在向量检索层仍必须生效；供应商数据使用与驻留条件要确认。
8. **判定：** 版本化评测集与 holdout、语义召回达标、分段无隐藏失败、维度与度量一致、升级可复现 → `EFFECTIVE`；局部缺口可修 → `PARTIAL`；系统性不达标、标注泄漏或索引不一致 → `INEFFECTIVE`；关键材料不足 → `INCONCLUSIVE`。

## 核心约束

- 只评估嵌入质量；不训练、不微调、不重建生产索引、不切换模型、不批准发布。
- 不编造评测集、标注、指标、维度、版本、索引状态或供应商条件。
- 只使用当前请求提供的证据；本地开发 Eval 夹具不是实际评估证据。
- 公共榜单、单条样例和静态配置不能代替领域评测执行证据。
- 嵌入相似度不是答案正确性；检索命中也不等于生成忠实。
- 涉及用户数据、多租户或生产环境时使用脱敏查询和最小权限。

## 交付前自检

- [ ] 模型标识、维度、归一化、距离度量、索引版本、查询集与标注、过滤规则和 top-k 已固定。
- [ ] 语义召回、领域适配、多语言、维度版本、评测集和索引一致性都已核验并记录证据。
- [ ] 标注泄漏、单语言失败、维度或度量不一致、缺失向量已标出。
- [ ] 判定与证据一致，缺口和最小修正明确。
- [ ] 没有把嵌入评估写成模型训练、索引重建或发布结论。

## 常见误区

- 只看模型名称、参数规模或公共榜单排名，不看领域评测集结果。
- 用整体平均分掩盖单语言、单租户或单文档类型的失败。
- 混用不同模型或维度的向量，却继续比较相似度分数。
- 把训练或调参用过的查询当作 holdout，夸大泛化能力。

## 最佳实践

- 用“模型身份 → 评测集有效性 → 分段指标 → 索引一致性 → 升级回归”矩阵驱动评估。
- 固定查询集、标注版本、归一化和度量，并记录 baseline 与置信区间。
- 对硬负例、跨语言和领域术语单独抽样，不以单一总分下结论。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/rag-embedding-quality-evaluation.md](prompts/rag-embedding-quality-evaluation.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
