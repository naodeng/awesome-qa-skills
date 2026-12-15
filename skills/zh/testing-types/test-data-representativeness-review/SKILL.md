---
name: test-data-representativeness-review
description: Use this skill when test data must be reviewed for whether it represents the production population and business strata, covering population and sample match, stratification, edge coverage, distribution, bias, and evidence before results are trusted; triggers include 测试数据代表性评审, 测试数据代表性分析, test data representativeness review, and test data bias review.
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

# 测试数据代表性评审（中文版）

## 何时使用

- 需要判断测试数据是否代表真实业务总体与分层，而不只是“能跑通用例”。
- 需要评估分层覆盖、稀有与极端场景、分布偏差与采样偏差。
- 测试通过但担心样本偏向正常用户、单一地区、单一渠道或单一租户。
- 需要在发布、模型评测或数据迁移前给出数据代表性结论。

## 输出格式选项

- 默认 Markdown + `TDR-##` 测试数据代表性发现合同；表格或 JSON 保留相同字段。
- 判定枚举：`REPRESENTATIVE`、`PARTIAL`、`BIASED`、`INCONCLUSIVE`。
- 拒绝导出或改写生产数据、重新取样、生成数据或批准发布时输出 `NOT_RUN`，不得伪造判定。

## 如何使用

1. 阅读并遵循 `prompts/test-data-representativeness-review.md`。
2. 固定业务总体、样本来源与规模、分层维度、分布口径、数据版本与已有证据。
3. 建立“总体→分层→样本覆盖→分布对比→边界与稀有场景→偏差→证据”映射。
4. 检查总体与样本匹配、分层与子群覆盖、边界与稀有场景、分布偏移、采样与标注偏差。
5. 给出 `TDR-##` 判定、证据、缺口与最小补充建议；不取数、不改数据、不批准发布。
6. 只评审数据代表性，不替代数据质量规则设计、测试数据生成或测试结果有效性分析。

## 参考文件

- 每次执行必须读取 `prompts/test-data-representativeness-review.md`。
- 需要评测时读取 `evals/eval.yaml` 与 `evals/cases/` 下匹配用例。

## 领域执行要点

1. **总体与样本匹配：** 明确总体定义（用户、订单、设备、租户、地区、时间窗）与样本抽取方式；样本来源、时间窗或口径与总体不一致即缺口。
2. **分层：** 按业务关键维度分层：新老用户、付费等级、地区、渠道、设备、租户规模、异常账户；说明每层样本量与关键层是否覆盖。
3. **边界与稀有场景：** 上下界、跨零点、空值与超长值、零单、退款与拒付、并发与限流、离群值；只有正常样本时标缺口。
4. **分布：** 关键字段的分布与总体对比：量级、长尾、稀有类、缺失率、时间趋势；分布偏移要说明方向与影响。
5. **偏差：** 采样偏差、幸存者偏差、标注偏差、时点偏差、单一来源偏差；判断偏差是否改变结论方向。
6. **证据：** 抽样脚本与参数、总体统计、样本统计、版本与时间窗、对比方法与结论；无证据不能判 `REPRESENTATIVE`。
7. **判定：** 分层与分布匹配、边界覆盖且有证据 → `REPRESENTATIVE`；主体匹配但有可补缺口 → `PARTIAL`；样本系统性偏离总体或关键层缺失 → `BIASED`；缺总体、样本或分布证据 → `INCONCLUSIVE`。
8. **不越界：** 不导出或改写生产数据、不重新取样、不生成数据、不批准发布。

## 核心约束

- 只做只读评审；不导出、复制或改写生产数据，不重新取样。
- 不编造总体统计、样本统计、分布或偏差结论。
- 只有正常用户或单一路径样本时不得判 `REPRESENTATIVE`。
- 缺总体、样本来源或分布证据时判 `INCONCLUSIVE`，不得默认 `REPRESENTATIVE`。
- 样本涉及个人信息时按最小化与脱敏处理，不写入具体敏感值。
- 拒绝越权时输出 `NOT_RUN`，保留合同与 Human 边界。

## 交付前自检

- [ ] 总体定义、样本来源、分层维度、分布口径与数据版本已固定。
- [ ] 分层覆盖、边界与稀有场景、分布对比与偏差已逐项检查并给出证据。
- [ ] 偏差方向、影响与缺口已标出。
- [ ] 判定与证据一致，`BIASED` 指出具体偏离方向。
- [ ] 未取数、未改数据，`NOT_RUN` 与 Human 边界清楚。

## 常见误区

- 用例全通过就认为数据有代表性。
- 只统计样本量，不看分层与稀有场景。
- 用“生产数据的感觉”代替分布对比证据。
- 忽略时间窗与渠道偏差，把历史样本当当前总体。
- 把数据量足够当成代表性足够。

## 最佳实践

- 用“总体→分层→样本覆盖→分布对比→偏差→证据”矩阵逐层检查。
- 优先用总体统计与样本统计做同口径对比，缺总体时明确标不确定。
- 对关键分层给出最小补充样本建议，而不是要求全量数据。
- 把偏差方向与影响交回测试负责人和业务方决策。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/test-data-representativeness-review.md](prompts/test-data-representativeness-review.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
