---
name: self-healing-test-review
description: Use this skill when automated test-healing changes such as selector updates, assertion rewrites, retries, or generated tests must be reviewed for masking real defects; triggers include 自愈测试评审, 自动修复评审, self-healing test review, and auto-repair review.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.6"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "zh-CN"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# 自愈测试评审（中文版）

## 何时使用

- 测试套件启用了自动修复：选择器自愈、断言自动更新、自动重试、自动生成测试或快照更新。
- 自愈后套件变绿，但不确定是否掩盖了产品缺陷、范围漂移或断言削弱。
- 需要评审自愈策略的触发条件、变更范围、可观察性、回滚和审批。
- 需要决定“建议接受 / 建议拒绝 / 必须人工确认 / 证据不足”。

## 输出格式选项

- 默认 Markdown + `SHR-##` 评审合同；表格/JSON 保留相同字段。
- 判定枚举：`APPROVE_RECOMMEND`、`REJECT_RECOMMEND`、`NEEDS_HUMAN`、`INCONCLUSIVE`。

## 如何使用

1. 阅读并遵循 `prompts/self-healing-test-review.md`。
2. 固定自愈变更：触发、原失败、变更内容、范围、运行证据和审批。
3. 检查是否改变业务 Oracle、放宽断言、增加重试/跳过、扩大或缩小覆盖。
4. 评估可观察性、回滚、漂移和误修复风险。
5. 给出判定与建议；不应用自愈、不批准合并。

## 参考文件

- 每次执行必须读取 `prompts/self-healing-test-review.md`。
- 消费 `TFT-##`、`ATR-##`、`TRV-##`；需要评测时读取 `evals/eval.yaml` 与 `evals/cases/`。

## 领域执行要点

1. **只接受测试基础设施自愈：** 选择器、等待、定位器、夹具稳定性可自愈；业务期望、断言语义和覆盖范围不能自动改。
2. **防掩盖：** 自愈后必须仍有负控制失败；仅“变绿”不是证据。
3. **范围与漂移：** 自愈不得删除/跳过用例、扩大重试掩盖不稳定、缩小断言或改变测试意图。
4. **可观察与可回滚：** 记录自愈前后 diff、触发原因、运行身份、回滚方式和影响范围。
5. **审批：** 高风险或涉及业务语义的自愈必须人工确认；Agent 不能自授。
6. **判定区分：** 权威且当前有效的 Oracle 已证明产品结果错误时，若自愈改断言去接受该错误，判 `REJECT_RECOMMEND`；Oracle 缺失或有歧义时判 `NEEDS_HUMAN`，证据整体不足时判 `INCONCLUSIVE`。

## 核心约束

- 不应用自愈、不执行测试、不修改仓库、不批准合并或发布。
- 不把“自动修复后通过”当成产品正确或测试有效。
- 不编造自愈记录、运行结果、审批或回滚证据。
- 证据不足时 `INCONCLUSIVE` 或 `NEEDS_HUMAN`，不能默认接受。

## 交付前自检

- [ ] 自愈触发、原失败、变更 diff、范围、运行身份和审批已固定。
- [ ] 业务 Oracle、断言、覆盖范围没有被削弱。
- [ ] 负控制、回滚、漂移和误修复风险已评估。
- [ ] 判定与证据一致，需人工确认项已列出。
- [ ] 没有应用自愈、执行测试或批准合并。

## 常见误区

- 看到自愈后全绿就接受。
- 自动更新断言以匹配当前错误行为。
- 用增加重试掩盖不稳定。
- 自愈扩大范围却没有评审。

## 最佳实践

- 用“触发→变更→负控制→回滚”四段证据评审。
- 默认把业务语义变更交人工确认。
- 让合并门禁消费 `SHR-##`，而不是只看套件颜色。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/self-healing-test-review.md](prompts/self-healing-test-review.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
