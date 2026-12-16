<div align="right"><a href="./CURRENT_EVIDENCE_REVIEW.md">🇨🇳 中文</a> | <strong>🇬🇧 English</strong></div>

# Pilot Evidence Applicability Review

Date 2026-12-16. Current workspace file hashes were compared with the [2026-10-03 source manifest](../../evidence/skill-quality/2026-10-03-codex-pilot/source-manifest.json). Changed counts include missing files. Added files are counted within each package, excluding .DS_Store and __pycache__.

| Skill | ZH changed / added | EN changed / added |
|---|---:|---:|
| functional-testing | 10 / 3 | 5 / 3 |
| testability-analysis | 3 / 2 | 2 / 2 |
| performance-testing | 7 / 3 | 5 / 3 |
| skill-evaluation | 3 / 3 | 2 / 3 |
| skill-change-verification | 4 / 2 | 3 / 2 |

All ten language packages changed, including their entrypoints and eval.yaml. Historical PASS results cannot directly establish current behavior. The manifest describes the archived snapshot. Some historical calls lack per-call file identity, so byte identity cannot be established for each run.

## Current checks

- PASS: six bilingual skill-up configurations for functional-testing, ui-test-playwright and discover-testing.
- PASS: 12 local trace and Eval grader unit tests. These cover offline logic.
- NOT_RUN: current model behavior, natural selection, target browser, cross-Agent, uplift and project acceptance.
- NOT_RUN: the SQEM Pilot criterion requiring agreement between two independent reviewers applying the same evidence. There is only one static review per language in this update, which does not establish inter-reviewer agreement.
- UNASSESSED: formal current level and release decision.

## Next scope

Revalidate explicit behavior and natural selection for changed entrypoints and Eval definitions. Verify executable artifacts and browser behavior in an authorized test target. Router evidence requires structured selection events from the host. Select difficult tasks for paired comparison after confirming budget, model environment and human Judge reviewer. Record BLOCKED when a target or event is unavailable.

Before marking the Pilot method acceptance complete, have two independent reviewers apply the same decision rules to the same profile and record levels, blockers and unresolved disagreements.

The [Practice Guide](./PRACTICE_GUIDE_EN.md) contains the audit-snapshot command. Historical reports and original states remain unchanged.
