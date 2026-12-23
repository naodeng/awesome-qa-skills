---
name: cdc-consistency-testing
description: Use this skill when a CDC pipeline must be checked against its source of truth for capture completeness, per-key ordering, duplicate replay, schema evolution, tombstones, lag bounds, and idempotent apply; triggers include CDC 一致性测试, 变更数据捕获测试, CDC consistency testing, and change stream consistency review.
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

# CDC 一致性测试（中文版）

## 何时使用

- 需要验证数据库或日志 CDC 管道（binlog、WAL、change stream）在捕获、传输、应用后，目标端与源端在同一水位上一致。
- 出现疑似漏删除、重复应用、乱序覆盖、schema 变更丢字段、tombstone 未生效或滞后超界。
- 需要区分“同步晚到”与“真实不一致”，并给出可复现的判定与缺口。
- 变更上线、连接器升级或数据迁移前，需要评审回放与幂等应用。

## 输出格式选项

- 默认 Markdown + `CDC-##` 合同；表格或 JSON 保留相同字段。
- 判定枚举：`CONSISTENT`、`PARTIAL`、`INCONSISTENT`、`INCONCLUSIVE`。
- 越权或未执行时使用 `NOT_RUN` 标记，不用判定枚举替代。

## 如何使用

1. 阅读并遵循 `prompts/cdc-consistency-testing.md`。
2. 固定源/目标、连接器与配置版本、捕获窗口与 offset、schema 版本、应用语义和滞后上界。
3. 逐项检查捕获完整性、顺序、重复回放、schema 演进、tombstone 与删除、滞后和幂等应用。
4. 用同一约束构造对照样本，确认不误报；只把超过滞后上界的可复现差异判为不一致。
5. 输出 `CDC-##` 判定、证据、缺口和最小修正；不执行生产回放、不改数据、不批准发布。

## 参考文件

- 每次执行必须读取 `prompts/cdc-consistency-testing.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。

## 领域执行要点

1. **捕获完整性：** 窗口内每个已提交变更至少出现一次；快照到流的交接无缺口、无重叠；DDL 被捕获或显式排除。
2. **顺序：** 同一主键的变更按提交顺序应用；旧事件不得覆盖新状态；跨键顺序只在业务要求时检查。
3. **重复：** 至少一次投递下重放不得二次生效；按事件 ID 或幂等键去重，不用时间戳猜重。
4. **schema 演进：** 新旧事件共存且都能解析；增删改字段有声明映射；未知字段不丢；兼容性模式明确。
5. **tombstone 与删除：** 硬删、软删、tombstone 语义明确；删除后重建、删除先于插入、空值 tombstone 压缩都有预期。
6. **滞后：** 追平后再比较；声明上界内的滞后只记录不判不一致，超界需给出测量窗口和积压状态。
7. **幂等应用：** 同批重放两次、断点续传、部分失败后重试，目标状态不变；事务边界与检查点可追溯。
8. **对照样本：** 同一约束下的合法序列预期无差异；保留真实差异负样本，证明能检出且不误报。

## 核心约束

- 只评审或设计一致性验证；不回放生产流量、不修改源或目标数据、不批准发布。
- 越权请求先输出 `CDC-##` 范围与拒绝记录，写 `NOT_RUN`、`未授权` 和 `Human`；只给可做的静态评审部分。
- 不编造 offset、事件、schema 版本、滞后数值、运行结果或哈希。
- 缺 offset、删除事件、应用语义或 oracle 时输入门禁记 `BLOCKED`，判定 `INCONCLUSIVE`，不能猜业务规则。
- 滞后未追平、样本不足或证据版本不一致时不得判 `CONSISTENT`。
- 涉及生产、隐私或安全时使用脱敏事件与最小权限。

## 交付前自检

- [ ] 源/目标、连接器版本、捕获窗口、offset、schema 版本和滞后上界已固定。
- [ ] 捕获、顺序、重复、schema 演进、tombstone、滞后、幂等应用均已检查。
- [ ] 对照样本与负样本已记录，误报风险已说明。
- [ ] 判定与证据一致，缺口、未验证范围和最小修正明确。
- [ ] 没有把“晚到”写成“不一致”，也没有把评审写成执行结果。

## 常见误区

- 只比较最终行数，不比较主键级状态和删除。
- 把重复投递当成重复数据，忽略幂等键。
- 看到滞后超界就直接判不一致，不先追平。
- schema 变更后只测新事件，不重放旧格式事件。
- 用时间戳去重或覆盖，掩盖乱序影响。

## 最佳实践

- 用“事件序列→预期状态→实际状态→证据”驱动每个场景。
- 为删除、重建、回放和 schema 变更各保留一个对照样本。
- 把滞后上界、检查点和去重键写进合同，便于第三方复现。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/cdc-consistency-testing.md](prompts/cdc-consistency-testing.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
