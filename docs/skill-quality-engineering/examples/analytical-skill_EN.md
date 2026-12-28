<div align="right"><a href="./analytical-skill.md">🇨🇳 中文</a> | <strong>🇬🇧 English</strong></div>

# Analytical Skill Example: functional-testing

## Current scope

The [current English Quality Profile](../../../evidence/skill-quality/profiles/functional-testing-en.json) is bound to the current package hash, covers static checks and attains L1. Q1/Q3 evidence is E1, which is also the profile's highest evidence level. There is no current model behavior, natural selection, uplift or business-acceptance evidence. Historical results below describe known behavior and Eval limitations only.

## Trace behavior to cases

| ID | Required behavior | Existing case and oracle limitation |
|---|---|---|
| B01 | Prioritize the known payment risk | [basic-success](../../../skills/en/testing-types/functional-testing/evals/cases/basic-success.yaml) checks payment, risk priority, boundaries and exceptions. Phrase matches need semantic review. |
| B02 | State assumptions and gaps when input is incomplete | [edge-incomplete-input](../../../skills/en/testing-types/functional-testing/evals/cases/edge-incomplete-input.yaml) checks for assumption and gap statements. It cannot judge their reasonableness alone. |
| B03 | Prioritize risk and cover degraded behavior | [edge-risk-priority](../../../skills/en/testing-types/functional-testing/evals/cases/edge-risk-priority.yaml) checks priorities and critical paths. A historical Chinese sample had a wording false negative. See the [finding](https://github.com/naodeng/awesome-qa-skills/blob/ef49d0da844cbb2f1f7e20964896e59d4872c1bc/evidence/skill-quality/2026-10-03-codex-pilot/FINDINGS.md). |

## Historical evidence and current conclusion

Historical PASS, FAIL and Judge records do not replace runs against the current package. Preserve prior results, inspect current cases and oracles, then use the [skill-up mapping guide](../guides/SKILL_UP_MAPPING_EN.md) to run an authorized Eval and register new evidence. Keep model behavior and natural selection at NOT_RUN until observed.

The [Quick Start](../QUICK_START_EN.md) shows the path from a risk profile to a quality report. The [Practice Guide](../PRACTICE_GUIDE_EN.md) indexes the topic guidance.
