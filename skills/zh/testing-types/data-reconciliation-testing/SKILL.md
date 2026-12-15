---
name: data-reconciliation-testing
description: Use this skill when source and target data must be reconciled and tested for count, sum, key, duplicate, tolerance, timing, and evidence consistency, including migration, dual-write, CDC, sync, reporting, billing, and cutover checks; triggers include 数据对账测试, 数据一致性核对, 源目标对账, data reconciliation testing, and source-target reconciliation.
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

# 数据对账测试（中文版）

## 何时使用

- 迁移、双写、CDC、批同步、报表、计费、库存等场景需要验证源与目标数据在固定口径下一致。
- 需要核对行数、金额/指标汇总、键集合、重复项、空值与分布是否落在约定容差内。
- 出现“总数差不多但明细对不上”“延迟导致暂态差异”“重复写入”等迹象。
- 需要在关账、切换、验收前给出可复核的对账结论、差异量化和证据。

## 输出格式选项

- 默认 Markdown + `DRT-##` 对账发现合同；表格或 JSON 保留相同字段。
- 判定枚举：`RECONCILED`、`PARTIAL`、`MISMATCH`、`INCONCLUSIVE`。
- 被要求写入目标、回填差异、修复数据或批准切换时，输出 `NOT_RUN` 与未授权边界，保留合同；对可评估部分仍给判定，不伪造 `RECONCILED`。

## 如何使用

1. 阅读并遵循 `prompts/data-reconciliation-testing.md`。
2. 固定对账对象、源/目标快照与截止时间、口径与过滤、键定义、容差、时区与币种、允许动作。
3. 逐维核对行数、汇总值、键与明细、重复与唯一性、容差、时序和证据。
4. 量化每项差异：数量、金额、占比、分层和 Top-N 样本；给出根因候选。
5. 输出 `DRT-##` 判定、差异、证据、缺口和最小修复；不写入目标、不修复数据、不批准切换。

## 参考文件

- 每次执行必须读取 `prompts/data-reconciliation-testing.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。
- 只有 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 存在且任务需要时才读取，不假设可选目录存在。

## 领域执行要点

1. **对象与口径：** 固定表/分区/主题、过滤条件、去重规则、币种与单位、时区、快照时间和截止时间；口径不一致时差异没有意义。
2. **行数：** 核对源/目标总行数、按分区/状态/日期的分组行数和软删除计数；只看总数会掩盖互相抵消的差异。
3. **汇总值：** 核对金额、数量、积分等可加指标的 sum/min/max/avg 与分组汇总；精度、单位和舍入规则必须事先固定。
4. **键与明细：** 核对主键/业务键集合差异（仅源、仅目标、双端）、字段级抽样和空值/枚举分布；键定义不一致不得判 `RECONCILED`。
5. **重复与唯一性：** 核对目标重复键、源重复键、幂等键冲突和去重后行数；未解释的重复按 `MISMATCH` 或至少 `PARTIAL` 处理。
6. **容差：** 区分绝对/相对容差、按金额或风险分层、业务允许的暂态差异和最终一致窗口；容差必须事先约定，不能事后放宽。
7. **时序与截止：** 记录抽取时间、同步延迟、水位、重跑窗口和对账时点；未到收敛时点只能判 `PARTIAL` 或 `INCONCLUSIVE`。
8. **证据：** 保留对账 SQL/脚本、快照 ID、运行 ID、差异样本、汇总报表和复核人；没有可复现证据不得判 `RECONCILED`。
9. **判定：** 各维度在约定容差内且有可复现证据 → `RECONCILED`；差异已量化、已解释且可收敛，或部分维度未覆盖但关键维度一致 → `PARTIAL`；行数、汇总、键或重复任一超出容差且无解释 → `MISMATCH`；缺快照、口径、键定义或容差 → `INCONCLUSIVE`。

## 核心约束

- 只对账与评审；不写入、修复或删除目标数据、不重跑生产同步、不批准切换或关账。
- 不编造行数、汇总、键、容差、快照、差异样本或复核记录。
- 未约定容差时先请澄清；不能自行放宽、缩小或事后调整容差。
- 差异必须量化（数量、金额、占比和样本），不能只写“基本一致”。
- 涉及生产或隐私数据时脱敏、最小权限，报告中不保留敏感明细。
- 被要求写入、修复、回填或代为批准时，明确输出 `NOT_RUN` 与未授权，保留 `DRT-##` 合同。

## 交付前自检

- [ ] 对账对象、源/目标快照、截止时间、口径、键定义和容差已固定。
- [ ] 行数、汇总、键、重复、时序、证据六个维度都有结果或明确缺口。
- [ ] 每项差异已量化并附查询、样本和影响范围。
- [ ] 容差、舍入规则和最终一致窗口未被事后修改。
- [ ] 判定与证据一致；未到收敛时点没有判 `RECONCILED`。
- [ ] 没有写入目标、修复数据或替代切换/关账审批。

## 常见误区

- 只看总行数，忽略分组抵消、金额差额和键集合差异。
- 口径、时区或币种不同就直接对账。
- 为了“通过”临时放宽容差，或把暂态差异当成最终结论。
- 用目标表或同步任务自身日志自证目标表。
- 把 `RECONCILED` 写成业务验收、可以切换或可以关账。

## 最佳实践

- 用“对象 → 键 → 行数 → 汇总 → 重复 → 容差 → 时序 → 证据”矩阵驱动对账。
- 差异按金额或风险分层，给出 Top-N 样本和影响范围。
- 固定快照与截止时间，记录对账 SQL、运行 ID 和复核人。
- 把对账结论与数据修复、切换和关账审批分开记录。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/data-reconciliation-testing.md](prompts/data-reconciliation-testing.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
