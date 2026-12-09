<div align="right"><a href="./V39_RC_MASTER_PLAN.md">🇨🇳 中文</a> | <strong>🇬🇧 English</strong></div>

# v3.9-RC Master Plan (2026-12-09)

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
| Matched (exact + alias) | 301 (266 exact + 35 alias; structural reconciliation is not semantic approval) |
| UNKNOWN | 40 (P1 12 / P2 16 / Unassigned 12) |
| Current tree rescan | 2026-12-07: 341 candidates; P0 UNKNOWN 0; all 12 P1 UNKNOWN are recorded as DEFER |
| Logical Skills / testing types / directories | 307 / 286 / 614 |
| Registry candidates | 289 |
| P0 Eval evidence for current packages | 164 / 164 targets, 508 / 508 cases PASS |
| P1 added | 48 / 83 |
| P1 Eval evidence for current packages | 96 / 96 targets, 288 / 288 cases PASS |
| P1 candidate semantic decisions | 34 / 34 complete: MATCH 14 / MERGE 8 / DEFER 12 |
| P1 pending rerun | 0 targets / 0 cases |
| P2 added | 0 |
| P2 Eval evidence for current packages | 2 / 2 targets, 10 / 10 cases PASS |
| `quality_score` | all `NOT_SCORED` |
| PR #54 | Open / mergeable; all five checks passed on remote head `20bb654b` (2026-12-08); local commits are unpushed and outside those checks |

## 3. Stage Plan

| Stage | Goal | Status | Exit criteria |
| --- | --- | --- | --- |
| M0 Governance/reconciliation | 341-candidate structural reconciliation, DAG, approval record | Partial | M0-01/02/04/06/07 recorded; M0-03/05 remain open |
| M1 First capability batch | Requirements, obligations, oracles, fake tests | Done | Skills + evals |
| M2 Evidence and repair chain | Execution evidence, provenance, integrity, triage, repair | Done | Repair-chain Skills + evals |
| M3 Evaluation engineering | Strategy, datasets, judges, harness, baseline | Done | 14 evaluation-engineering Skills |
| M4 Agent / LLM / RAG | Agent evaluation, LLM quality, RAG evaluation | Done | Skills + evals |
| M5 P1 convergence | W1 current-package audit: 262 / 262 targets PASS; W2 decisions: 34 / 34 complete; QA-115 v1.1.9 current-hash full suite ran, EN 8 PASS / 6 FAIL / 2 ERROR, ZH 2 PASS / 3 FAIL / 11 ERROR | In progress | After Codex connection and routing recover, rerun affected cases; distinguish semantic, static-gate, deadline, and connection ERRORs |
| M6 Quality calibration | Repeat runs, judge calibration, nine-dimension scoring | In progress (W3 two-round repeats incomplete) | Two-round stability report, human judge calibration, and scoring evidence |
| M7 Release | Merge, release notes, rollback | Not started | PR merged + release record |

## 4. Four Workstreams

### W1 Finish evaluation (P0)

- Run P1 wave 2 (96 cases) and wave 3 (96 cases) sequentially at low concurrency.
- Back off on 429; never count ERROR as PASS.
- Backfill readiness and the Registry.
- 2026-12-08 strict current-package audit: 262/262 targets and 806/806 cases have valid PASS. P0: 164/164 targets, 508/508 cases; P1: 96/96 targets, 288/288 cases; P2: 2/2 targets, 10/10 cases. Five bilingual P0 Skills (10 targets / 36 cases) were rerun against current package hashes; all passed package-hash, complete case-ID, before/after fingerprint, and raw-report checks.
- Count a manifest as current PASS only when its `skill_package_sha256`, complete case-ID set, and before/after fingerprint match; old-package PASS runs no longer count.

### W2 Remaining 34 UNKNOWN P1 candidates (not 34 automatic additions)

- Review each candidate against existing Skills first and decide MATCH / ENHANCE / MERGE / REJECT / DEFER; a NEW decision requires explicit scope confirmation for that candidate. UNKNOWN does not authorize a new directory.
- QA-115 ai-generated-dependency-review is implemented as ENHANCE in the existing bilingual ai-generated-code-review package, currently 1.1.9. The v1.1.6 bilingual full manifests ended ERROR (EN 10 PASS / 5 FAIL / 1 ERROR; ZH 7 PASS / 6 FAIL / 3 ERROR). An English v1.1.8 `basic-success` rerun at 180 seconds passed with-skill but errored in the no-skill judge after saving its answer. v1.1.9 raises only this bilingual case to 240 seconds; focused with-skill targets passed 1/1 per language, and the no-skill judges completed with semantic FAIL and 0 ERROR. The Chinese logs still showed a model-refresh request timeout and an analytics request failure without blocking the run. This fixes the observed case deadline for this focused test, but does not establish stability for other cases or service requests. The full v1.1.9 suite has since run on the same hashes and ended ERROR: EN 8 PASS / 6 FAIL / 2 ERROR; ZH 2 PASS / 3 FAIL / 11 ERROR. The EN errors were 180-second judge deadlines on `dependency-provenance-success`; ZH had Codex connectivity, routing, MCP-handshake, and case-deadline errors, including `basic-success` at 240 seconds. Registry remains `INSUFFICIENT_EVIDENCE` and quality remains `NOT_SCORED`. See the [QA-115 Eval report](../reviews/2026-12-07-v39-qa115-dependency-eval_EN.md).
- Capacity groups: AI code/release 12, release/reliability 10, data/mobile 12. Grouping does not approve priority or implementation.
- On 2026-12-05, all 34 decisions were completed: MATCH 14, MERGE 8, DEFER 12; none met the NEW/ENHANCE threshold. DEFER records a reviewed design gap, not an unreviewed item. See the [item-level semantic review](../reviews/2026-12-05-v39-rc-p1-unknown-semantic-review_EN.md).
- Exit: 83/83 item-level decisions; implement only the reviewed scope; register new packages and keep `eval_execution=NOT_RUN` until actually evaluated.

### W3 Quality calibration (P1)

- W1 was restored to 806/806 current-package PASS on 2026-12-08. Full W3 two-round repeats remain incomplete. As of Dec 8, only English test-result-provenance-review completed two 3/3 PASS repeat rounds on current package hash d94c143c28138deb5ca25d253c96f61edd67336ee0bd68c64e6faa279f07e776 with matching before/after input fingerprints. The other 261 targets / 803 cases still need two current-hash repeats. The ten old-hash FAILs remain in the [stability sampling record](../reviews/2026-12-07-v39-w3-stability-sampling_EN.md) and do not count as current repeats for the five refreshed P0 Skills.
- Manually sample judge negations, casing, and long outputs.
- Review batch-added P1 packages for duplicate capabilities.
- Completed: scope review of all 48 P1 Skills found no duplicate requiring merge or deletion; this is not runtime evidence or nine-dimension scoring. See the [review report](../reviews/2026-12-06-v39-p1-capability-overlap-review_EN.md).
- Completed: three bilingual overall-verdict grader pairs passed 48 deterministic probes with zero mismatches; this is not a model semantic-judgment error rate. See the [calibration report](../reviews/2026-12-06-v39-script-grader-calibration_EN.md).
- W3 has not exited: full stability sampling, human judge agreement data, and nine-dimension scoring evidence remain open.
- QA-115 focused Eval is tracked separately and is not included in W1's 262 targets / 806 cases.

### W4 PR and release (P0)

- Wait for CI, address review, merge `main`.
- Release notes state what was and was not evaluated.
- Exit: PR merged, release record, rollback plan.
- Checked 2026-12-08: PR #54 has no unresolved inline review threads. Its five successful checks apply only to remote head `20bb654b`, not the local unpushed commits. Work stays on `explore`; push, merge, and release remain later stages.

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
- QA-115 focused Eval: [2026-12-07-v39-qa115-dependency-eval](../reviews/2026-12-07-v39-qa115-dependency-eval_EN.md)
- Next-round plan: [V39_RC_NEXT_ROUND_PLAN_EN](V39_RC_NEXT_ROUND_PLAN_EN.md)
- Machine-readable: [v39-eval-readiness.json](data/v39-eval-readiness.json)
- Candidate status: [v39-candidate-reconciliation.json](data/v39-candidate-reconciliation.json) (2026-12-05 reconciliation, including the 34 W2 decisions)
- PR: https://github.com/naodeng/awesome-qa-skills/pull/54

## 8. Recommended Order

W1 current-package Eval evidence repair (complete) -> W2 34 semantic decisions (complete) -> QA-115 v1.1.9 current-hash bilingual full suite ran but both manifests ended ERROR (EN 8 PASS / 6 FAIL / 2 ERROR; ZH 2 PASS / 3 FAIL / 11 ERROR); rerun affected cases after service recovery -> W3 quality calibration (in progress; 261 targets need two repeats, judge calibration pending) -> W4 PR readiness

All 262 W1 targets / 806 cases passed the strict current-package audit on 2026-12-08. The 34 W2 semantic decisions are complete. QA-115 v1.1.9 focused bilingual `basic-success` targets passed 1/1 per language, with semantic-failing controls; the current-hash full runs ended ERROR with EN 8 PASS / 6 FAIL / 2 ERROR and ZH 2 PASS / 3 FAIL / 11 ERROR. The English errors were 180-second judge deadlines for `dependency-provenance-success`; Chinese errors included Codex connectivity, routing, MCP handshake, and case deadlines, including a 240-second `basic-success` timeout. Registry remains `INSUFFICIENT_EVIDENCE` and quality remains `NOT_SCORED`. For W3, only English test-result-provenance-review has two current-hash 3/3 PASS repeat rounds; the other 261 targets / 803 cases still need both rounds, and human judge calibration and nine-dimension scoring remain open.

Recompute current match status from the repository root with `python3 scripts/reconcile_v39_candidates.py --output /tmp/v39-candidate-reconciliation-current.json`. This output proves structural/name matches only; it does not make semantic decisions or approve candidates.
