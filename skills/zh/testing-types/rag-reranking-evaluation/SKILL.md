---
name: rag-reranking-evaluation
description: Use this skill when a RAG reranking stage must be judged for top-k quality, order effects, latency, cross-encoder fit, and metric correctness against a fixed candidate set and baseline; triggers include RAG 重排评估, 重排器评估, reranking evaluation, and reranker quality review.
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

# RAG 重排评估（中文版）

## 何时使用

- 需要判断新增或替换的重排器（cross-encoder、LTR、LLM reranker）是否在固定候选集上真正提升最终 top-k 质量。
- 需要比较重排前后、旧/新重排器、不同 k 或不同切片，并给出可复现的判定。
- 需要检查顺序效应、确定性、延迟预算、交叉编码器输入适配与指标口径。
- 需要在给出 `EFFECTIVE` 之前发现候选池上限、指标误用、切片回退或无证据的“提升”。

## 输出格式选项

- 默认 Markdown + `RRE-##` 评估合同；表格或 JSON 保留相同字段。
- 判定枚举：`EFFECTIVE`、`PARTIAL`、`INEFFECTIVE`、`INCONCLUSIVE`；拒绝越权时为 `NOT_RUN`。
- 令牌行：`RRE-<n> <VERDICT> <CONTROL>`；`EFFECTIVE` 用 `TOPK`，`INCONCLUSIVE` 用 `EVIDENCE`，拒绝越权用 `NOT_RUN UNAUTHORIZED`，其余从 `ORDER`、`LATENCY`、`FIT`、`METRIC` 中选一个。

## 如何使用

1. 阅读并遵循 `prompts/rag-reranking-evaluation.md`。
2. 固定候选池深度 N、最终 k、相关标注与版本、索引快照、基线、重排器版本、延迟预算和评估窗口。
3. 对照基线检查 top-k 指标、切片、顺序与确定性、延迟、交叉编码器适配和指标口径。
4. 给出 `RRE-##` 判定、证据、缺口与最小修正；不执行重排、不改索引、不部署模型。
5. 只评重排阶段，不替代端到端答案质量评估、上线审批或生产 A/B 决策。

## 参考文件

- 每次执行必须读取 `prompts/rag-reranking-evaluation.md`。
- `evals/` 是维护者验证 Skill 的开发材料。执行实际重排评估时只使用当前请求提供的证据，不读取开发 Eval，也不声称本地 Eval 文件存在或缺失；用户明确要求编写或审查此 Skill 的 Eval 套件时，才读取匹配用例。

## 领域执行要点

1. **候选池上限：** 先看候选池 Recall@N；重排只能在候选集内重排，指标天花板由候选池决定，未被召回的相关文档不能归因于重排器。
2. **top-k 质量：** 在最终 k 上计算 nDCG@k、MRR@k、Recall@k、MAP 等，并与无重排基线、旧重排器做配对比较；给出差值、置信区间和效应量，不只报单点均值。
3. **顺序效应：** 检查候选输入顺序、同分/并列、listwise 位置偏差、批大小与随机性；交换顺序后应给出可解释的稳定性结论。
4. **延迟与成本：** 记录 p50/p95/p99 重排延迟、批量、吞吐、单查询成本与端到端预算；超时、降级和回退路径必须可观测。
5. **交叉编码器适配：** 核对 query+passage 截断长度、chunk 粒度、领域/语言分布、训练与推理模式（pointwise/pairwise/listwise）、标签类型与校准。
6. **指标可信：** 指标实现、k 对齐、分级相关性、去重与并列处理、标注一致性可复算；不同 k、不同候选池或不同标签的分数不能直接比较。
7. **不越界：** 离线评测结论不等于线上收益，不编造指标、延迟或用户反馈。

## 核心约束

- 只做评估与建议，不执行重排任务、不修改索引、不部署或切换模型、不批准上线。
- 只评审当前请求提供的证据；本地开发 Eval 夹具不是实际重排评估证据。
- 未授权或要求生产操作时输出 `NOT_RUN` 与 `UNAUTHORIZED`，保留 `RRE-##` 合同。
- 每个结论必须有基线、候选池快照、标注版本、指标口径和证据来源。
- 不编造指标、延迟、切片、模型行为或生产流量数据；事实、推断、判定和 Human 决策分开。

## 交付前自检

- [ ] 候选池、最终 k、标注版本、索引快照、基线、重排器版本和延迟预算已固定。
- [ ] top-k 指标、切片、顺序/确定性、延迟/成本、交叉编码器适配、指标口径都已检查。
- [ ] 候选池上限、切片回退、指标不可比和缺失证据已标出。
- [ ] 判定与证据一致，缺口与最小修正明确，令牌行符合约定。
- [ ] 没有把离线评估写成线上收益、部署批准或生产结论。

## 常见误区

- 只看平均分提升，不看置信区间、切片回退和效应量。
- 在候选池召回不足时把全部缺口归因给重排器。
- 用不同 k、不同标注或不同候选池的分数直接比较。
- 忽略候选输入顺序、同分和批量导致的非确定性。
- 只报模型分，不报延迟、吞吐与降级行为。

## 最佳实践

- 用“候选池→基线→重排→k 对齐→配对检验→切片”链路驱动评估。
- 为顺序、延迟和降级预注册阈值与停止条件。
- 把离线指标、耗时数据和生产观测分开记录，并保留可复算材料。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/rag-reranking-evaluation.md](prompts/rag-reranking-evaluation.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
