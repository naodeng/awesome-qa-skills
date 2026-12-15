<div align="right"><a href="./V39_RC_MASTER_PLAN.md">🇨🇳 中文</a> | <strong>🇬🇧 English</strong></div>

# v3.9-RC master plan

**December 15, 2026 · Release on hold.** [PR #54](https://github.com/naodeng/awesome-qa-skills/pull/54) targets `main` from `explore`. See the [current closeout](V39_RC_NEXT_ROUND_PLAN_EN.md) and [follow-up plan](V39_RC_FOLLOWUP_PLAN_EN.md) for remaining work.

**W1 update, December 15.** Both v1.0.4 success cases omitted the required verdict/control pair. The offline fixture now names the Skill and output format without supplying the answer. Codex (`gpt-6-luna`) passed all four v1.0.5 cases once per language, including the exact success marker. Current W1 suites cover 2/262 targets and 8/812 cases. The remaining 260 targets lack current full suites. [Audit](data/v39-w1-scope-audit.json) covers 264 historical manifests across 262 targets, including two split runs per language for QA-076. Six case IDs were added and none removed. W3 remains paused.

## Scope and decisions

The [Registry](skill-governance-registry.yaml) contains 307 canonical Skills, including 286 testing types, across 614 language packages. Its 289 candidate records and the 341 entries in the [source reconciliation](data/v39-candidate-reconciliation.json) have different scopes. The December 7 name scan found 266 exact matches, 35 aliases and 40 unknowns. A name match alone cannot approve a new Skill. Review existing capabilities first and record the decision before expanding scope.

| Milestone | Status | Evidence or exit condition |
| --- | --- | --- |
| M0 Governance | Partial | M0-01/02/04/05/06/07 recorded. M0-03 remains open. See the [M0 evidence follow-up](../reviews/2026-12-15-v39-m0-evidence-followup_EN.md). |
| M1–M4 Capability delivery | Complete | Initial testing capabilities, evidence and repair, evaluation engineering, Agent/LLM/RAG packages and Evals. See [version history](SKILL_VERSION_HISTORY_EN.md). |
| M5 Candidate review and W1 | Partial | P1 added 48 of 83. QA-115 was [integrated](../reviews/2026-12-07-v39-qa115-dependency-eval_EN.md). The [remaining 34 decisions](../reviews/2026-12-05-v39-rc-p1-unknown-semantic-review_EN.md) comprise 14 MATCH, 8 MERGE and 12 DEFER. W1 still needs current evidence. |
| M6 Quality calibration | Open | Static scoring and self-attested calibration are recorded. Current-package coverage is incomplete. |
| M7 Release | Pending | Verify checks and review on the latest head, then record merge, release notes and rollback point. |

## How to read the evidence

- **Design quality.** All 307 lower EN/ZH static totals are 80–95. All remain `PARTIALLY_SCORED` without a formal band. See the [contract](QUALITY_SCORE_EVAL_CONTRACT_EN.md), [scores](../reviews/2026-12-14-v39-quality-score-final_EN.md) and [five-pair follow-up](../reviews/2026-12-15-v39-canonical-score-followup_EN.md).
- **Historical execution.** [W1 readiness](data/v39-eval-readiness.json) records 804 PASS and two FAIL across 806 cases. The separate [W3 audit](../reviews/2026-12-07-v39-w3-stability-sampling_EN.md) found 692 PASS-only IDs, 113 FAIL-only IDs and one conflict. Both outcomes for EN `production-trace-to-eval/basic-success` remain visible because the input fingerprints differ.
- **Current packages.** None of the 262 readiness hashes match after edits. Those directories now declare 812 cases. Six new cases across three bilingual pairs explain the difference. The ten [focused checks](../reviews/2026-12-15-v39-canonical-focused-eval.json) passed once each. They do not establish full-suite coverage or stability.
- **Human calibration.** The [signed submission](../reviews/2026-12-15-v39-judge-human-submission_EN.md) meets the thresholds on self-attestation for 60 case IDs and 61 outputs. Agreement was 57/61, κ 0.8691 and boundary agreement 20/20. All labels and reasons match the prior Agent sheet. Initial blinding could not be independently verified. These figures apply only to the frozen sample.

## Historical records

Use the [pre-consolidation master plan](https://github.com/naodeng/awesome-qa-skills/blob/e06bb96a4a1b006914c824195385940f3ff47fc0/docs/governance/V39_RC_MASTER_PLAN_EN.md) for dated decisions and the [W3 run log](../reviews/2026-12-07-v39-w3-stability-sampling_EN.md) for individual attempts. Earlier two-round counts are historical. One valid terminal result per case is sufficient for coverage.
