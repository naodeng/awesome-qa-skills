<div align="right"><a href="./WORKED_EXAMPLE.md">🇨🇳 中文</a> | <strong>🇬🇧 English</strong></div>

# Functional testing worked example

Scope is the current package static assessment and historical behavior trace. The [current profile](../../evidence/skill-quality/profiles/functional-testing-en.json) covers L1 only. Historical results do not establish current behavior.

## Risk and behavior

High impact from missing payment risks; medium trigger ambiguity. Text-only planning has low side effects. Natural selection and actual execution need separate evidence.

| ID | Behavior | Current case / assertion | Historical evidence | Limits / next action |
|---|---|---|---|---|
| B01 | Prioritize payment risks | [basic-success](../../skills/en/testing-types/functional-testing/evals/cases/basic-success.yaml) — Risk/priority and boundary/negative patterns | [grading](../../evidence/skill-quality/2026-10-03-codex-pilot/artifacts/core/functional-testing-en/iteration-1/basic-success/with_skill/grading.json) | PASS; keyword checks only |
| B02 | Expose missing information | [edge-incomplete-input](../../skills/en/testing-types/functional-testing/evals/cases/edge-incomplete-input.yaml) — assumption and gap patterns | [grading](../../evidence/skill-quality/2026-10-03-codex-pilot/artifacts/core/functional-testing-en/iteration-1/edge-incomplete-input/with_skill/grading.json) | PASS; does not verify assumptions |
| B03 | Prioritize and defer | [edge-risk-priority](../../skills/en/testing-types/functional-testing/evals/cases/edge-risk-priority.yaml) — P0 and critical path checks | [grading](../../evidence/skill-quality/2026-10-03-codex-pilot/artifacts/core/functional-testing-en/iteration-1/edge-risk-priority/with_skill/grading.json) | FAIL on ZH original wording; see findings |

The assertions above summarize patterns in each language. Inspect the linked YAML for exact patterns. The ZH risk grading link points to the historical failed sample; subsequent repair is documented separately.

[Findings](../../evidence/skill-quality/2026-10-03-codex-pilot/FINDINGS_EN.md)

## Regression and evidence decision

B03 illustrates an Eval defect. Preserve the original failure; review the current pattern and add a counterexample that omits prioritization before rerunning. Current behavior and natural selection remain NOT_RUN. Explicit invocation in these cases cannot establish selection. The current L1 profile contains no uplift or runtime claim.

Use the [practice guide](./PRACTICE_GUIDE_EN.md) for execution and evidence recording.
