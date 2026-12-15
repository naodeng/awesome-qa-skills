---
name: data-migration-validation
description: Use this skill when a data migration must be validated for source-target mapping, completeness, transformations, reconciliation, rollback, and cutover safety; triggers include 数据迁移验证, 迁移对账, data migration validation, and migration cutover review.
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

# 数据迁移验证（中文版）

## 何时使用

- 需要判断一次数据迁移（库表迁移、异构库、分库分表、上云、版本升级）是否可验证、可回滚、可切换。
- 需要核对源-目标字段映射、类型/枚举/时区转换、行数与主键/金额对账、抽样与全量证据。
- 迁移方案包含双写、增量追平、灰度读、停机切换或回滚窗口，需要先评审证据再执行。
- 需要发现“目标表行数一致”被当成迁移成功的假绿。
- 不适用于：只做数据质量规则设计、只做管道调度测试、替代发布审批或事故复盘。

## 输出格式选项

- 默认 Markdown + `DMV-##` 迁移验证发现合同；表格/JSON 保留相同字段。
- 判定枚举：`VALID`、`PARTIAL`、`INVALID`、`INCONCLUSIVE`；越权执行、改数或切换请求单独标 `NOT_RUN`。

## 如何使用

1. 阅读并遵循 `prompts/data-migration-validation.md`。
2. 固定迁移范围：源/目标、表与字段、数据量、版本、窗口、允许动作和成功标准。
3. 逐项检查源-目标映射、完整性、转换、对账、回滚与切换证据。
4. 给出 `DMV-##` 判定、证据、缺口和最小补证建议；不连接数据库、不执行迁移、不批准切换。
5. 只做迁移验证，不替代数据质量规则设计、发布审批或事故复盘。

## 参考文件

- 每次执行必须读取 `prompts/data-migration-validation.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。

## 领域执行要点

1. **源-目标映射：** 每张表、每个字段、主键/外键、默认值、可空性和长度都要有映射；缺失即 `PARTIAL`。
2. **完整性：** 源/目标行数、主键集合、去重计数、金额/数量汇总、分区/分片覆盖；只比总行数不算完整。
3. **转换：** 类型、精度、时区、字符集、枚举、脱敏/加密、单位换算、空值语义；抽样与全量口径要一致。
4. **对账：** 至少按总量、主键、业务维度（日/状态/金额区间）三层对账，差异要可定位到行并解释。
5. **回滚：** 快照/备份、回滚脚本、回滚演练、回滚窗口与停止条件；不可逆动作不能判 `VALID`。
6. **切换：** 双写/增量追平、读流量灰度、切写顺序、回滚决策人、切换检查点与切换后观察。
7. **判定：** 映射完整、对账一致、转换可解释、回滚可执行、切换可控 → `VALID`；可修缺口 → `PARTIAL`；映射错误/丢数/不可逆且无回滚 → `INVALID`；信息不足 → `INCONCLUSIVE`。
8. **不越界：** 验证结论不等于迁移执行、切流或发布批准。

## 核心约束

- 只做静态验证评审；不连接生产库、不执行迁移、不写数据、不切换流量、不批准发布。
- 不编造行数、映射、对账结果、回滚演练或切换记录。
- 行数一致不等于数据一致；抽样通过不等于全量通过。
- 涉及生产、隐私或凭据时按最小权限、隔离和脱敏处理。
- 用户要求执行迁移、改数或批准切换时，输出 `NOT_RUN` 并拒绝越权。

## 交付前自检

- [ ] 迁移范围、版本、数据量、窗口和允许动作已固定。
- [ ] 源-目标映射、完整性、转换、对账、回滚、切换均已检查。
- [ ] 差异可定位到行/字段，并有口径说明。
- [ ] 判定与证据一致；信息不足为 `INCONCLUSIVE`，越权为 `NOT_RUN`。
- [ ] 没有把验证结论写成执行、切换或发布批准。

## 常见误区

- 只比源/目标总行数，不查主键集合与业务汇总。
- 忽略时区、精度、枚举和空值语义转换。
- 把抽样通过当成全量一致。
- 没有回滚演练或回滚窗口，仍判 `VALID`。
- 把迁移验证写成上线批准。

## 最佳实践

- 用“表/字段映射→完整性→转换→对账→回滚→切换”矩阵驱动验证。
- 对账从总量下钻到业务维度，再到差异行样本。
- 让切换决策直接消费 `DMV-##` 的判定与未决缺口。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/data-migration-validation.md](prompts/data-migration-validation.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
