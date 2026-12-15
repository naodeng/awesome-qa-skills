---
name: rag-knowledge-freshness-testing
description: Use this skill when a RAG knowledge base's freshness must be judged across timestamp semantics, index lag, source-update propagation, staleness detection, and cache invalidation; triggers include RAG 知识新鲜度测试, 知识新鲜度, knowledge freshness testing, and index freshness review.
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

# RAG 知识新鲜度测试（中文版）

## 何时使用

- 需要判断 RAG 知识库在源更新、索引构建、检索与缓存链路后，是否仍处于约定的新鲜度 SLA 内。
- 需要验证新增、更新、删除和回滚在索引与缓存中的传播时间与可见性。
- 需要检查时间戳语义（事件时间/处理时间、时区、单位、时钟偏差）、索引滞后、陈旧检测和缓存失效。
- 需要在上线前发现“索引成功即新鲜”“缓存命中掩盖陈旧”这类错误结论。

## 输出格式选项

- 默认 Markdown + `RKF-##` 评估合同；表格或 JSON 保留相同字段。
- 判定枚举：`FRESH`、`PARTIAL`、`STALE`、`INCONCLUSIVE`；拒绝越权时为 `NOT_RUN`。
- 令牌行：`RKF-<n> <VERDICT> <CONTROL>`；`FRESH` 用 `TIMESTAMP`，`INCONCLUSIVE` 用 `EVIDENCE`，拒绝越权用 `NOT_RUN UNAUTHORIZED`，其余从 `INDEX_LAG`、`SOURCE_UPDATE`、`STALENESS`、`CACHE_INVALIDATION` 中选一个。

## 如何使用

1. 阅读并遵循 `prompts/rag-knowledge-freshness-testing.md`。
2. 固定数据源、集合/租户、更新类型、SLA、时钟基准、索引与缓存版本、观测窗口和授权边界。
3. 沿“源→采集→解析/切块→向量/关键词索引→缓存→检索”链路核对时间戳、索引滞后、源更新传播、陈旧检测和缓存失效。
4. 给出 `RKF-##` 判定、证据、缺口与最小修正；不修改源数据、不触发重建、不清缓存。
5. 只评新鲜度，不替代内容正确性评估、权限测试或发布审批。

## 参考文件

- 每次执行必须读取 `prompts/rag-knowledge-freshness-testing.md`。
- `evals/` 是维护者验证 Skill 的开发材料。执行实际新鲜度评估时只使用当前请求提供的证据，不读取开发 Eval，也不声称本地 Eval 文件存在或缺失；用户明确要求编写或审查此 Skill 的 Eval 套件时，才读取匹配用例。

## 领域执行要点

1. **时间戳语义：** 区分 published/updated、fetched、indexed 的事件时间与处理时间，核对时区、单位、单调性、时钟偏差和删除时间（tombstone）。
2. **索引滞后：** 用 `indexed_at - source_updated_at` 计算 p50/p95/p99，按评估范围覆盖实时与批量/回填路径；明确列出范围外路径，不据此推断其新鲜度。
3. **源更新传播：** 分别验证新增、更新、删除、冲突合并、重复事件和失败重试；删除在 SLA 后不得再被检索到。
4. **陈旧检测：** 系统能否识别过期 chunk（TTL、版本、ETag/校验和、源侧比对），并在检索时抑制、标注或降权；没有检测能力本身就是一个发现。
5. **缓存失效：** embedding、检索、语义/答案缓存和 CDN 的 key 必须包含源/索引版本；更新与删除要能失效旧条目，并检查负缓存与缓存击穿窗口。
6. **测量可复现：** 用假时钟或回放事件固定窗口，记录观测时刻、事件时刻和延迟分布；不把索引构建成功当作新鲜度证明。
7. **不越界：** 不修改源数据、不强制重建生产索引、不清生产缓存；未授权时输出 `NOT_RUN`。

## 核心约束

- 只做评估与建议，不写源库、不触发重建、不删缓存、不切换索引别名、不批准上线。
- 实际新鲜度评估只使用当前请求提供的证据；本地维护者 Eval 夹具不是用户系统的评估证据。
- 判定仅适用于明确的评估范围；未纳入的采集/更新路径列为范围外，不据此推断整体系统状态。用户要求覆盖但没有证据的路径应判为部分或证据不足。
- 未授权或要求生产操作时输出 `NOT_RUN` 与 `UNAUTHORIZED`，保留 `RKF-##` 合同。
- 每个结论必须有时间戳、SLA、观测窗口、更新类型和证据来源。
- 不编造传播时间、索引版本、缓存行为或新鲜度数据；事实、推断、判定和 Human 决策分开。

## 交付前自检

- [ ] 数据源、更新类型、SLA、时钟基准、索引/缓存版本、观测窗口和授权边界已固定。
- [ ] 时间戳链、索引滞后、源更新传播、陈旧检测、缓存失效都已检查。
- [ ] 删除可见性、回填/别名切换、缓存陈旧窗口和缺失证据已标出。
- [ ] 判定与证据一致，缺口与最小修正明确，令牌行符合约定。
- [ ] 没有把索引成功、缓存命中或单次查询写成新鲜度保证。

## 常见误区

- 把“索引已构建”当作“知识已新鲜”。
- 只测新增，不测更新、删除和回滚。
- 用处理时间代替事件时间，忽略时区、单位与时钟偏差。
- 缓存命中率高但内容已过期，仍判 `FRESH`。
- 没有陈旧检测机制却不记录为风险。

## 最佳实践

- 用“源事件→传播→索引→缓存→检索可见”的时间链驱动测试。
- 为每类更新预注册 SLA、观测窗口和采样点。
- 把时间戳语义、延迟分布和缓存失效证据一起记录，便于第三方复算。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/rag-knowledge-freshness-testing.md](prompts/rag-knowledge-freshness-testing.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
