<div align="right"><strong>🇨🇳 中文</strong> | <a href="./LEVEL_ACCEPTANCE_EN.md">🇬🇧 English</a></div>

# 等级验收

等级按 L1 到 L4 累计。记录具体 Skill 包哈希、语言、声明范围和证据来源。目标等级代表评测计划，已达等级代表评审认可的证据。

| 必需检查 | L1 | L2 | L3 | L4 |
|---|---|---|---|---|
| 规范与包完整性 | 必需 | 继承 | 继承 | 继承 |
| 设计评审与行为契约 | — | 必需 | 继承 | 继承 |
| 成功与信息不完整行为 | — | 必需 | 继承 | 继承 |
| 负向与边界行为 | — | 适用时必需 | 继承 | 继承 |
| 已知失败回归 | — | 已知失败时 | 关键套件 | 历史证据 |
| Runtime 与关键行为重复运行 | — | 按范围 | 必需 | 继承 |
| Benchmark 与兼容性 | — | — | 对应声明时必需 | 继承 |
| 多环境与项目验收 | — | — | — | 必需 |
| 长期证据 | — | — | — | 必需 |

适用的必需项有 FAIL、BLOCKED 或 NOT_RUN 时，不授予相应等级。不适用项需使用 `status: NOT_RUN`、`applicability: not_applicable` 并写明 `reason`；适用项使用 `applicability: required` 并提供通过证据。没有充分证据时保留较低等级或标记 UNASSESSED。等级不是发布批准。

```yaml
negative:
  status: NOT_RUN
  applicability: not_applicable
  reason: "本范围没有相邻能力或负向触发风险"
  evidence_ids: []
```

评审记录用 `requirements` 为每项关联检查状态和证据 ID。校验器核对累计要求、包身份、范围与证据引用。静态检查通过不能证明 Agent 行为。

详见[模型中的等级与证据定义](../SKILL_QUALITY_EVALUATION_MODEL.md#5-skill-test-levels)和[质量档案模板](../templates/SKILL_QUALITY_PROFILE_TEMPLATE_ZH.md)。
