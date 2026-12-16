<div align="right"><strong>🇨🇳 中文</strong> | <a href="./CLAIM_EVIDENCE_MAPPING_EN.md">🇬🇧 English</a></div>

# 声明与证据映射

每条 PASS 声明都要绑定相同范围内的包版本、已评审来源和对应检查。自动校验覆盖身份、哈希、引用和状态。评审者仍需确认原始产物确实支持结论。

| 声明 | 最低证据 |
|---|---|
| 符合规范 | 静态规范与包检查 |
| 行为在指定任务有效 | 实际输出和合适的独立判定依据 |
| 自然选择正确 | 未指定 Skill 的自然请求和受支持的结构化 Selection Trace |
| 支持指定宿主或模型 | 对应配置的 Runtime 运行 |
| 提供增量价值 | 同任务受控的有 Skill / 无 Skill 对比 |
| 行为稳定 | 重复运行，报告有效样本、失败和中断 |
| 通过项目验收 | 获授权项目证据和责任人验收 |

| 质量域 | 必需评审检查 |
|---|---|
| Q1 | specification |
| Q2 | design_review |
| Q3 | package |
| Q4 | behavior_observed |
| Q5 | controlled_uplift |
| Q6 | runtime_compatibility |
| Q7 | evidence_traceability |

证据层级按声明和范围记录。静态校验、配置校验、运行 Eval、宿主 Trace、真实项目证据各自能证明的内容不同。引用只允许仓库相对路径和来源哈希。包版本改变后，重新评估旧证据适用性。

格式见[证据报告模板](../templates/SKILL_EVIDENCE_REPORT_TEMPLATE_ZH.md)，声明规则见[评测模型](../SKILL_QUALITY_EVALUATION_MODEL.md#13-quality-claim-gate)。
