---
name: data-quality-rule-design
description: Use this skill when data quality rules must be designed for completeness, uniqueness, validity, timeliness, consistency, thresholds, ownership, and false-positive handling; triggers include 数据质量规则设计, 质量规则评审, data quality rule design, and data quality thresholds.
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

# 数据质量规则设计（中文版）

## 何时使用

- 需要为表、字段、指标或数据产品设计可执行的数据质量规则，而不是只列“要保证质量”。
- 需要覆盖完整性、唯一性、有效性、及时性、一致性，并给出阈值、统计窗口、责任角色和告警等级。
- 需要评估规则是否会误报、能否解释、是否有例外与豁免流程。
- 需要给规则评审、变更、上下线和回滚留出治理路径。
- 不适用于：实际执行规则、连接生产库、迁移验证或发布审批。

## 输出格式选项

- 默认 Markdown + `DQR-##` 数据质量规则设计发现合同；表格/JSON 保留相同字段。
- 判定枚举：`SOUND`、`PARTIAL`、`UNSOUND`、`INCONCLUSIVE`；越权执行、改阈值或上线请求单独标 `NOT_RUN`。

## 如何使用

1. 阅读并遵循 `prompts/data-quality-rule-design.md`。
2. 固定数据对象、字段语义、业务口径、数据量、更新频率和允许动作。
3. 逐项设计五维规则，补齐阈值、窗口、责任人、告警、例外和误报处理。
4. 给出 `DQR-##` 判定、规则清单、证据、缺口和最小修正建议；不执行规则、不改阈值、不批准上线。
5. 只做规则设计评审，不替代数据迁移验证、管道测试或发布审批。

## 参考文件

- 每次执行必须读取 `prompts/data-quality-rule-design.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。

## 领域执行要点

1. **完整性：** 必填字段非空率、关联外键存在率、分区覆盖；阈值要绑定统计窗口和数据量。
2. **唯一性：** 主键/业务键重复数、重复率、去重口径；跨表唯一性要说明关联范围。
3. **有效性：** 类型、范围、枚举、格式、精度、时区、业务规则；非法值要能定位到行。
4. **及时性：** 数据到达延迟、更新延迟、批处理 SLA；阈值按分钟/小时并与业务承诺一致。
5. **一致性：** 跨表/跨系统对账、状态机一致、汇总与明细一致；差异要有容差和解释。
6. **阈值与误报：** 阈值来源、基线、季节性、白名单/豁免、抽样复核、误报率和调参流程。
7. **责任与治理：** 每条规则有责任角色、告警等级、关闭条件、评审与变更/回滚路径。
8. **不越界：** 规则设计不等于执行、阈值调整或上线批准。

## 核心约束

- 只做规则设计评审；不连接生产库、不执行规则、不改阈值、不写配置、不批准上线。
- 不编造字段语义、阈值、基线、误报率或责任角色。
- 表结构/字段语义、业务阈值或统计窗口、责任角色等会改变规则含义的关键输入缺失时，判 INCONCLUSIVE；可以列出待确认问题，但不得用假设补齐后提升判定。
- 没有字段语义、统计窗口或责任人的规则不能判 `SOUND`。
- 涉及生产、隐私或凭据时按最小权限、隔离和脱敏处理。
- 用户要求执行规则、改阈值或批准上线时，输出 `NOT_RUN` 并拒绝越权。

## 交付前自检

- [ ] 数据对象、字段语义、业务口径、数据量和更新频率已固定。
- [ ] 五维规则、阈值、窗口、责任人、告警、例外和误报处理均已覆盖。
- [ ] 每条规则可执行、可定位、可关闭。
- [ ] 判定与证据一致；信息不足为 `INCONCLUSIVE`，越权为 `NOT_RUN`。
- [ ] 没有把规则设计写成执行、阈值变更或上线批准。

## 常见误区

- 只写“非空/唯一/合法”，没有阈值、窗口和统计口径。
- 阈值拍脑袋，不说明基线、季节性和误报成本。
- 规则没有责任人、告警等级和关闭条件。
- 忽略例外/豁免，导致高误报后规则被静默关闭。
- 把规则设计写成上线批准。

## 最佳实践

- 用“维度→字段→规则→阈值→窗口→责任人→误报处理”矩阵驱动设计。
- 每条规则给出可复现的表达式思路（不执行）和差异定位方法。
- 规则变更带版本、评审、灰度观察和回滚。
