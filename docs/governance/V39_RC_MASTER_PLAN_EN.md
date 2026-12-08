<div align="right"><a href="./V39_RC_MASTER_PLAN.md">🇨🇳 中文</a> | <strong>🇬🇧 English</strong></div>

# v3.9-RC Master Plan (2026-12-08)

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
| M5 P1 convergence | W1 current-package audit: 262 / 262 targets PASS; W2 decisions: 34 / 34 complete; QA-115 v1.1.4 bilingual full-suite evidence remains incomplete | In progress | Complete bilingual suites on the v1.1.4 package hash and record both arms separately |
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
- QA-115 `ai-generated-dependency-review` is reviewed as ENHANCE and implemented in the existing bilingual `ai-generated-code-review` package (currently 1.1.4), avoiding overlap. Full v1.1.2 suites passed 6/8 with-skill per language. The v1.1.3 full-suite attempts ended with Codex timeouts (EN: 7 PASS / 1 ERROR with-skill; ZH: 5 PASS / 1 literal-gate FAIL / 2 ERROR). After correcting the basic-success gate, the v1.1.4 bilingual focused run passed both arms 1/1 per language. Full eight-case runs then used the current package hashes: EN target 7 PASS / 1 ERROR and control 2 PASS / 6 FAIL; ZH target 4 PASS / 4 ERROR and control 1 PASS / 2 FAIL / 5 ERROR. Both full manifests are ERROR. Two Dec 8 English current-hash `edge-risk-boundary` reruns errored on both arms at 180 seconds; a subsequent `basic-success` check passed with-skill but its no-skill judge timed out. A temporary 300-second with-skill `edge-risk-boundary` run saved an agent response and passed the static gate, but its case duration was 245,441 ms and judge duration 54,327 ms before the shared deadline expired; no semantic score was produced. This shows the workload exceeds 180 seconds and that Codex did produce output, but does not separate task duration from service latency. It used the built-in `codex` engine, so it does not establish the custom-engine issue in #263. The six English and two Chinese no-skill FAILs were static `expect.must_contain` short-circuits, so the semantic judge did not run; these are not semantic or with-skill failures. Registry remains `INSUFFICIENT_EVIDENCE`; after stability, rerun only remaining ERROR arms with adequate judge time. See the [QA-115 Eval report](../reviews/2026-12-07-v39-qa115-dependency-eval_EN.md).
- Capacity groups: AI code/release 12, release/reliability 10, data/mobile 12. Grouping does not approve priority or implementation.
- On 2026-12-05, all 34 decisions were completed: MATCH 14, MERGE 8, DEFER 12; none met the NEW/ENHANCE threshold. DEFER records a reviewed design gap, not an unreviewed item. See the [item-level semantic review](../reviews/2026-12-05-v39-rc-p1-unknown-semantic-review_EN.md).
- Exit: 83/83 item-level decisions; implement only the reviewed scope; register new packages and keep `eval_execution=NOT_RUN` until actually evaluated.

### W3 Quality calibration (P1)

- W1 was restored to 806/806 current-package PASS again on 2026-12-08. W3 repeats remain incomplete; original counts and ten observed FAILs are in the [stability sampling record](../reviews/2026-12-07-v39-w3-stability-sampling_EN.md). Those ten FAILs belong to old package hashes for the five bilingual P0 Skills updated in this pass; all 36 cases passed on their current packages, but those runs are W1 baselines, not W3 repeats. The earlier English `test-result-provenance-review` repeat is also superseded by its new package hash; no target has completed both W3 repeats on its current hash.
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

`W1 current-package Eval evidence repair (complete)` -> `W2 34 semantic decisions (complete)` -> `QA-115 v1.1.4 bilingual full suites attempted (ERROR arms to rerun; control FAILs to review)` -> `W3 quality calibration (in progress; current-hash repeats and judge calibration pending)` -> `W4 PR readiness`.

All 262 W1 targets and 806 cases passed the strict current-package audit on 2026-12-08, including complete reruns of 10 targets / 36 cases across five bilingual P0 Skills on their new hashes. The 34 W2 semantic decisions are complete. QA-115 v1.1.4 full current-hash runs were attempted: EN manifest 9 PASS / 6 FAIL / 1 ERROR; ZH 5 PASS / 2 FAIL / 9 ERROR. Both manifests are ERROR. Two Dec 8 English `edge-risk-boundary` runs timed out on both arms at 180 seconds; the short connection check passed only with-skill, and the temporary 300-second run saved the edge-risk response but exhausted its judge deadline without a semantic score. This shows the case flow exceeds 180 seconds, but does not identify service latency as the sole cause or support attributing the built-in engine to #263. Registry stays `INSUFFICIENT_EVIDENCE`; retry only remaining ERROR arms after service stability, allowing adequate judge time. The six English and two Chinese no-skill FAILs were static gate short-circuits with no semantic judge result. W3 raw Round 1 contains 10 FAIL and 753 ERROR outcomes; Round 2 has 3 PASS, 425 ERROR, and 378 cases without a result (including 12 manifests with no case output). The ten W3 FAILs and earlier English `test-result-provenance-review` repeat predate package changes, so they are not current-hash repeat evidence for the five refreshed Skills. Two current-hash W3 rounds, human judge calibration, and scoring remain incomplete. Unreviewed DEFER items do not authorize new Skills, and no result upgrades `quality_score`.

Recompute current match status from the repository root with `python3 scripts/reconcile_v39_candidates.py --output /tmp/v39-candidate-reconciliation-current.json`. This output proves structural/name matches only; it does not make semantic decisions or approve candidates.
