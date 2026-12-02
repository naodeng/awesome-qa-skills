<div align="right"><a href="./V39_RC_MASTER_PLAN.md">🇨🇳 中文</a> | <strong>🇬🇧 English</strong></div>

# v3.9-RC Master Plan (2026-12-02)

## 1. Objective

Converge the 341 candidates through reconciliation, review, add/enhance, evaluation, and scoring into a releasable quality capability, instead of unbounded Skill growth.

Definition of done:

1. Every candidate has a final decision: EXACT / ALIAS / NEW / ENHANCE / MERGE / REJECT / DEFER.
2. Every added or enhanced Skill has runnable evals, registration, and version records.
3. Evaluation results agree with `v39-eval-readiness.json`; unexecuted work is never marked PASS.
4. `quality_score` has nine-dimension evidence and is no longer `NOT_SCORED`.
5. The PR is merged with release notes and a rollback boundary.

## 2. Current Baseline

| Item | Status |
| --- | ---: |
| Candidates | 341 |
| Matched (exact + alias) | 278 |
| UNKNOWN | 63 (P1 35 / P2 16 / Unassigned 12) |
| Logical Skills / testing types / directories | 307 / 286 / 614 |
| Registry candidates | 254 |
| P0 | 64 / 64 added, 518 / 518 cases PASS |
| P1 added | 48 / 83 |
| P1 evaluated | 16 Skills / 96 cases PASS |
| P1 pending evaluation | 192 cases |
| P2 added | 0 |
| `quality_score` | all `NOT_SCORED` |
| PR #54 | conflicts resolved, CI pending |

## 3. Stage Plan

| Stage | Goal | Status | Exit criteria |
| --- | --- | --- | --- |
| M0 Governance/reconciliation | 341-candidate six-dimension reconciliation, DAG, approvals | Done | Reconciliation doc, M0 closeout, acyclic DAG |
| M1 First capability batch | Requirements, obligations, oracles, fake tests | Done | Skills + evals |
| M2 Evidence and repair chain | Execution evidence, provenance, integrity, triage, repair | Done | Repair-chain Skills + evals |
| M3 Evaluation engineering | Strategy, datasets, judges, harness, baseline | Done | 14 evaluation-engineering Skills |
| M4 Agent / LLM / RAG | Agent evaluation, LLM quality, RAG evaluation | Done | Skills + evals |
| M5 P1 expansion | Remaining 35 P1 Skills and 192 pending cases | In progress | P1 83/83 decided; 806 cases resolved |
| M6 Quality calibration | Repeat runs, judge calibration, nine-dimension scoring | Not started | Stability report + scoring evidence |
| M7 Release | Merge, release notes, rollback | Not started | PR merged + release record |

## 4. Four Workstreams

### W1 Finish evaluation (P0)

- Run P1 wave 2 (96 cases) and wave 3 (96 cases) sequentially at low concurrency.
- Back off on 429; never count ERROR as PASS.
- Backfill readiness and the Registry.
- Exit: all 262 targets / 806 cases have an explicit result.

### W2 Remaining 35 P1 Skills (P1)

- MATCH/NEW semantic review first, then add or enhance.
- Three groups: AI code/release 13, release/reliability 9, data/mobile 13.
- Exit: 83/83 final decisions; every added package registered; `eval_execution=NOT_RUN` until actually run.

### W3 Quality calibration (P1)

- Repeat the 614 passing cases twice and publish a flaky list.
- Manually sample judge negations, casing, and long outputs.
- Review batch-added P1 packages for duplicate capabilities.
- Exit: stability report, judge agreement data, nine-dimension scoring evidence.

### W4 PR and release (P0)

- Wait for CI, address review, merge `main`.
- Release notes state what was and was not evaluated.
- Exit: PR merged, release record, rollback plan.

## 5. Decision Rules

1. **MATCH-first**: check existing Skills before creating a new directory.
2. **No evidence, no PASS**: a Skill absent from readiness must not be marked `eval_execution=PASS`.
3. **Batch is not completion**: parallel-generated P1 packages require item-level semantic review.
4. **Single run is not stability**: do not upgrade `quality_score` before repeat runs and judge calibration.
5. **Scope freeze**: no further unreviewed expansion before M5 completes.

## 6. Dependencies and Risks

| Risk | Impact | Mitigation |
| --- | --- | --- |
| Provider rate limit | interrupted evaluation | sequential/low concurrency, backoff, keep ERROR records |
| Batch-added quality | duplicates and shallow content | W2 review, W3 sampling |
| Rule-based judge | false positives/negatives | stable tokens + fixtures + calibration |
| Large PR | hard review | explain by W1-W4 batches with evidence links |
| Insufficient scoring evidence | cannot release | do not merge before nine-dimension evidence |

## 7. Evidence Entry Points

- Closeout: [2026-12-01-explore-round-closeout](../reviews/2026-12-01-explore-round-closeout_EN.md)
- Candidate reconciliation: [2026-11-30-v3.9-rc-candidate-reconciliation](../reviews/2026-11-30-v3.9-rc-candidate-reconciliation_EN.md)
- M0 closeout: [2026-11-30-v3.9-rc-m0-closeout](../reviews/2026-11-30-v3.9-rc-m0-closeout_EN.md)
- Eval results: [2026-11-30-v3.9-rc-eval-results](../reviews/2026-11-30-v3.9-rc-eval-results_EN.md)
- Next-round plan: [V39_RC_NEXT_ROUND_PLAN_EN](V39_RC_NEXT_ROUND_PLAN_EN.md)
- Machine-readable: [v39-eval-readiness.json](data/v39-eval-readiness.json)
- Candidate status: [v39-candidate-reconciliation.json](data/v39-candidate-reconciliation.json)
- PR: https://github.com/naodeng/awesome-qa-skills/pull/54

## 8. Recommended Order

`W1 finish evaluation` -> `W2 remaining 35 P1` -> `W3 quality calibration` -> `W4 merge/release`.

W1 is the only current blocker to trustworthy evaluation conclusions; do not expand PASS claims before it is done.
