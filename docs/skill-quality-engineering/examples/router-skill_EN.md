<div align="right"><a href="./router-skill.md">🇨🇳 中文</a> | <strong>🇬🇧 English</strong></div>

# Router Skill Example

This example covers the `discover-testing` route contract.

| Behavior ID | Case | Oracle | Evidence boundary |
|---|---|---|---|
| R01 | route-new-feature-quality | new-feature-quality with requirements-analysis primary | Text JSON proves the output contract only |
| R02 | route-api-delivery | Compare expected primary, optional and allowed set | Selection requires a structured trace |
| R03 | route-performance-decision | Check performance routing and boundaries | Missing selection events are BLOCKED |

The [case](../../../skills/en/testing-workflows/discover-testing/evals/cases/route-new-feature-quality.yaml) uses a [grader](../../../skills/en/testing-workflows/discover-testing/evals/graders/route-new-feature-quality.py) for output and handoff. Compare skill.selection and selected_skills under the [canonical contract](../../governance/SKILL_EVALUATION_CONTRACT_EN.md).

The [Router Pilot](../../governance/SKILL_EVALUATION_CONTRACT_EN.md#pilot-contracts) covers structure and offline contracts. Natural selection is BLOCKED without host events. Handoff recommendations cannot establish downstream execution.
