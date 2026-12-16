<div align="right"><strong>🇨🇳 中文</strong> | <a href="./EVIDENCE_LIFECYCLE_EN.md">🇬🇧 English</a></div>

# 证据生命周期

证据必须绑定包哈希、范围、语言、运行配置和来源文件哈希。保留原始运行、报告、失败和中断。摘要或评审记录不得覆盖原始事实。

## 何时重验

- Skill 内容或 Eval 改变时，旧包的行为结论不自动适用于新包。
- 运行配置、模型或宿主变化时，重新判断兼容和行为证据的适用范围。
- 判定规则或 Judge Rubric 改变时，标记受影响结论并复核必要用例。
- 不受变更影响的静态结论可以继承，但须绑定旧证据和说明未变区域与复核范围。

## 如何继承

为新包创建新的评审记录，在 `inheritance` 中提供旧包哈希、旧来源、变更区域、继承理由和重验范围。旧记录只读保留。校验器核对新旧包身份和来源哈希，评审者决定继承是否合理。

## 如何表达状态

证据缺失时使用 NOT_RUN、BLOCKED、UNASSESSED 或 INSUFFICIENT_EVIDENCE。失效或不可比的历史结果仍可作为历史记录，不能支撑当前包的 PASS 声明。哈希证明文件未变化，不能单独证明内容正确。

参考[模型的证据边界](../SKILL_QUALITY_EVALUATION_MODEL.md#6-evidence-levels)和[质量档案指南](./CLAIM_EVIDENCE_MAPPING.md)。
