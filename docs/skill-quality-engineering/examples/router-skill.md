<div align="right"><strong>🇨🇳 中文</strong> | <a href="./router-skill_EN.md">🇬🇧 English</a></div>

# Router Skill 案例

范围为 `discover-testing` 的路由契约。

| 行为 ID | 用例 | 判定 | 证据边界 |
|---|---|---|---|
| R01 | route-new-feature-quality | route 为 new-feature-quality，主能力 requirements-analysis | 文本 JSON 仅证明输出契约 |
| R02 | route-api-delivery | 对照预期主辅与允许集合 | 结构化选择需独立 trace |
| R03 | route-performance-decision | 核对性能路由及边界 | 缺失选择事件为 BLOCKED |

[用例](../../../skills/zh/testing-workflows/discover-testing/evals/cases/route-new-feature-quality.yaml)使用[grader](../../../skills/zh/testing-workflows/discover-testing/evals/graders/route-new-feature-quality.py)检查输出及交接。真实选择须按[主契约](../../governance/SKILL_EVALUATION_CONTRACT.md)比对 skill.selection 和 selected_skills。

[Router Pilot](../../governance/SKILL_EVALUATION_CONTRACT.md#pilot-contracts)仅提供结构与离线契约范围。缺少宿主事件时自然选择为 BLOCKED。交接建议无法证明下游 Skill 已执行。
