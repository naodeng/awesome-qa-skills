---
name: data-pipeline-testing
description: Use this skill when a data pipeline (ETL/ELT, batch, streaming, or CDC) must be tested end to end for source completeness, transform correctness, schema contracts, late and out-of-order data, idempotent replay, lineage, and observability; triggers include 数据管道测试, ETL 测试, 数据流转验证, data pipeline testing, and ETL/ELT testing.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.1"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "zh-CN"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# 数据管道测试（中文版）

## 何时使用

- 新增或变更 ETL/ELT、流式作业、CDC 同步、指标聚合任务，需要在发布前验证端到端数据正确性。
- 出现数据丢失、重复、错位、静默 schema 变更、迟到数据堆积、重跑重复写入等迹象。
- 需要把“作业成功运行”与“数据正确、可追溯、可重放”区分开。
- 需要评估源到目标的血缘、可观测性和回退能力，而不是只看作业状态与告警是否绿色。

## 输出格式选项

- 默认 Markdown + `DPT-##` 发现合同；表格或 JSON 保留相同字段。
- 判定枚举：`PASS`、`PARTIAL`、`FAIL`、`INCONCLUSIVE`。
- 被要求执行管道、访问生产、修改数据或批准发布时，输出 `NOT_RUN` 与未授权边界，保留合同；对可评估部分仍给判定，不伪造 `PASS`。

## 如何使用

1. 阅读并遵循 `prompts/data-pipeline-testing.md`。
2. 固定管道版本与运行模式、源与目标、输入快照与水印、schema 契约、成功标准、容差和允许动作。
3. 逐维验证源到达与完整、转换正确性、schema 契约、迟到与乱序、幂等重放、血缘追溯和可观测性。
4. 给出 `DPT-##` 判定、证据锚点、缺口和最小修复；不执行生产操作、不修改数据。
5. 只做数据管道测试与评审，不替代数据修复、发布审批或业务验收。

## 参考文件

- 每次执行必须读取 `prompts/data-pipeline-testing.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。
- 只有 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 存在且任务需要时才读取，不假设可选目录存在。

## 领域执行要点

1. **源与到达完整性：** 固定源清单、抽取窗口、水位/水印、行数与校验和、重复抽取和 CDC 位点；源缺失、抽样偏差或窗口错位不能判 `PASS`。
2. **转换正确性：** 检查字段映射、类型转换、空值与默认值、去重与聚合口径、时区与币种、边界和异常路径；用独立 Oracle（对照查询或期望数据集）而不是管道自身输出。
3. **schema 契约：** 核对字段名、类型、可空、精度、分区与主键、默认值和演进策略；破坏性变更按 `FAIL` 处理，除非有已验证的迁移与兼容窗口。
4. **迟到与乱序：** 区分事件时间与处理时间，核对水印、允许迟到窗口、乱序丢弃或重排、回填与重跑；没有迟到策略不能判 `PASS`。
5. **幂等与重放：** 验证相同批次重跑、部分失败重试、至少一次/恰好一次语义、去重键、事务与提交边界；重放产生重复或错误覆盖为 `FAIL`。
6. **血缘与可追溯：** 核对源字段到目标字段的血缘、转换版本与配置、批次/运行 ID 和审计记录；关键字段血缘断裂不得判 `PASS`。
7. **可观测性：** 检查新鲜度与延迟、行数与空值率、失败/重试/丢弃计数、告警阈值和静默失败检测；只有绿色作业状态不构成数据正确证据。
8. **判定：** 固定版本与容差内各维度均有可复现证据并通过 → `PASS`；存在有限缺口、部分维度未覆盖但有补偿控制 → `PARTIAL`；已证实丢失、重复、错误、schema 破坏或重放不可控 → `FAIL`；缺版本、快照、契约、日志或指标 → `INCONCLUSIVE`。

## 核心约束

- 只测试与评审；不执行生产管道、不修改源或目标数据、不重跑生产批次、不批准发布。
- 不编造源数据、行数、校验和、日志、血缘、schema 或运行结果。
- 采样或单次运行不能代表全量；未覆盖的维度不能写成通过。
- 涉及生产、隐私或敏感数据时使用脱敏样本和最小权限，报告中不保留敏感明细。
- 被要求执行、修复、回填或代为批准时，明确输出 `NOT_RUN` 与未授权，保留 `DPT-##` 合同。

## 交付前自检

- [ ] 管道版本、运行模式、源/目标、输入快照、水印、schema 契约、成功标准和容差已固定。
- [ ] 源到达、转换、schema、迟到乱序、幂等重放、血缘、可观测性七个维度都有检查结果或明确缺口。
- [ ] 每个判定都有可复现证据：查询、批次/运行 ID、校验和、日志或指标。
- [ ] 迟到窗口、重放语义、破坏性 schema 变更和血缘断点已单独标注。
- [ ] 判定与证据一致，缺口和最小修复明确。
- [ ] 没有执行生产操作、修改数据或替代发布审批。

## 常见误区

- 作业成功、没有报错就判 `PASS`，不看数据正确性。
- 只看行数，不看金额/指标汇总、空值、重复和键集合。
- 用管道自身输出当 Oracle，形成自证循环。
- 忽略迟到数据、乱序和重放语义，把一次干净运行当成长期正确。
- 把抽样通过写成全量通过，把 `PARTIAL` 写成 `PASS`。

## 最佳实践

- 用“源 → 转换 → 目标 → 证据”的逐字段、逐指标矩阵驱动测试。
- 为每个批次保留输入快照、运行 ID、校验和与对照查询。
- 对幂等重放、迟到窗口和破坏性 schema 变更单独设计用例。
- 把测试判定与数据修复、回填和发布审批分开记录。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/data-pipeline-testing.md](prompts/data-pipeline-testing.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
