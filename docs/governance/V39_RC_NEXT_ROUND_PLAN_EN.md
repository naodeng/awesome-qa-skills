<div align="right"><a href="./V39_RC_NEXT_ROUND_PLAN.md">🇨🇳 中文</a> | <strong>🇬🇧 English</strong></div>

# v3.9-RC Next-Round Work Plan (2026-12-08)

## 1. Current Baseline

> Overall stages and decision rules: [v3.9-RC Master Plan](V39_RC_MASTER_PLAN_EN.md).

| Item | Status |
| --- | ---: |
| Logical Skills / testing types / directories | 307 / 286 / 614 |
| Registry candidates | 289 |
| Current candidate match rescan | exact 266 / alias 35 / UNKNOWN 40, including 12 P1 UNKNOWN (all reviewed as DEFER) |
| P0 Eval evidence for current packages | 164 / 164 targets, 508 / 508 cases PASS |
| P1 added | 48 / 83 |
| P1 Eval evidence for current packages | 96 / 96 targets, 288 / 288 cases PASS |
| P1 decisions | 34 / 34 complete: MATCH 14 / MERGE 8 / DEFER 12; no additions or enhancements |
| `quality_score` | all `NOT_SCORED` |
| PR #54 | Open / mergeable; all five checks passed on remote head `20bb654b` (2026-12-08); local commits remain unpushed and have no corresponding CI result |

## 2. Workstreams and Priority

### W1 (P0/P1) Repair evaluation evidence: complete (2026-12-08)

The 2026-12-08 strict audit matched current Skill package hashes, complete Eval case IDs, manifest status, raw-report hashes, and before/after fingerprints: 262 / 262 targets and 806 / 806 cases have a valid PASS. Breakdown: P0 164 / 164 targets and 508 / 508 cases; P1 96 / 96 targets and 288 / 288 cases; P2 2 / 2 targets and 10 / 10 cases. The full suites for five bilingual P0 Skills were rerun against their current package hashes (10 targets / 36 cases), and all passed; the other 252 unchanged targets remain supported by their original valid manifests. PASS from an older package does not count toward current completion. See [W1 readiness](data/v39-eval-readiness.json).

**Entry criteria**

- Codex CLI is authenticated and available; run one Skill's zh/en targets at a time, sequentially.
- On `429`, model-capacity responses, or timeouts, back off before retrying; ERROR never counts as PASS. Freshness en and Multimodal en had superseded Codex service timeouts; one Multimodal en run also exposed an overly narrow case-sensitive assertion, corrected before the final pass. No `429` was observed.

**Steps**

1. Run P1 wave 2: 16 Skills x zh/en x 3 cases = 96 cases.
   `test-environment-readiness-review`, `ai-test-generation-benchmarking`, `agent-human-handoff-testing`, `agent-environment-grounding-evaluation`, `agent-delegation-evaluation`, `multi-agent-coordination-testing`, `multi-agent-conflict-detection`, `multi-agent-state-consistency-testing`, `multi-agent-error-propagation-testing`, `multi-agent-responsibility-tracing`, `evaluation-dataset-contamination-detection`, `evaluation-dataset-versioning`, `synthetic-evaluation-data-generation`, `evaluation-edge-case-discovery`, `human-judge-agreement-analysis`, `multi-judge-evaluation`.
   `test-environment-readiness-review`, `ai-test-generation-benchmarking`, `agent-human-handoff-testing`, `agent-delegation-evaluation` v1.0.3, `agent-environment-grounding-evaluation` v1.0.3, `multi-agent-coordination-testing` v1.0.2, `multi-agent-conflict-detection` v1.0.1, `multi-agent-state-consistency-testing` v1.0.0, `multi-agent-error-propagation-testing` v1.0.1, `multi-agent-responsibility-tracing` v1.0.2, `evaluation-dataset-contamination-detection` v1.0.0, `evaluation-dataset-versioning` v1.0.4, `synthetic-evaluation-data-generation` v1.0.1, `evaluation-edge-case-discovery` v1.0.1, `human-judge-agreement-analysis` v1.0.5, `multi-judge-evaluation` v1.0.1 are complete at 3/3 PASS per language; waves 2 and 3 are complete.
2. Run P1 wave 3: 16 Skills x zh/en x 3 cases = 96 cases.
   `pairwise-response-evaluation`, `evaluation-disagreement-analysis`, `judge-prompt-injection-testing`, `evaluation-statistical-analysis`, `cross-provider-evaluation`, `evaluation-cost-optimization`, `evaluation-replay-validation`, `llm-abstention-evaluation`, `llm-uncertainty-calibration`, `llm-output-stability-evaluation`, `rag-chunking-quality-evaluation`, `rag-embedding-quality-evaluation`, `rag-reranking-evaluation`, `rag-knowledge-freshness-testing`, `rag-failure-diagnosis`, `multimodal-ai-evaluation`.
   `pairwise-response-evaluation` v1.0.1, `evaluation-disagreement-analysis` v1.0.1, `judge-prompt-injection-testing` v1.0.1, `evaluation-statistical-analysis` v1.0.1, `cross-provider-evaluation` v1.0.2, and `evaluation-cost-optimization` v1.0.2 zh/en targets both passed 3/3 rule gates, but semantic review found that the fixed-seed sample IDs were missing; those results are superseded. evaluation-cost-optimization v1.0.5 passed 3/3 in both languages; semantic review confirmed the six SHA-256 sample lists, $40.92 total spend, 38.0% savings, the scoped 1.10% bound, and one EFFICIENT verdict. v1.0.2-v1.0.4 inputs are superseded. `evaluation-replay-validation` v1.0.3 passed 3/3 in both languages; semantic review confirmed artifact hashes, 24/24 request/response digests, the 12-step state chain, and RECORDED_REPLAY scope. Earlier inputs were superseded after missing artifacts, a dependency-lock hash mismatch, and an overly narrow token assertion. `llm-abstention-evaluation` v1.0.2 passed 3/3 in both languages; semantic review confirmed 60 unique samples, 95% coverage, 5% false abstention, zero false answers, and 0/65 risk-weighted error, distinguishing 21 abstentions from one safe redirect. Earlier inputs were superseded after a high-risk policy conflict and abstention-count ambiguity. `llm-uncertainty-calibration` v1.0.4 passed 3/3 in both languages; semantic review confirmed the synthetic ledger SHA-256, ECE 0.03100015, Brier 0.11841246, 98% coverage, 2% abstention, and the `INCONCLUSIVE` / `NOT_RUN` boundary contracts. v1.0.1-v1.0.3 runs were superseded after success-fixture evidence, local-file scope, and output-contract issues. `llm-output-stability-evaluation` v1.0.7 passed 3/3 in Chinese and English; semantic review confirmed an overall STABLE verdict for the eight synthetic runs, INCONCLUSIVE for insufficient evidence, NOT_RUN/unauthorized/Human boundaries, and no unsupported local Eval-file claims. Intermediate v1.0.1-v1.0.6 results are superseded. `rag-chunking-quality-evaluation` v1.0.2 passed 3/3 in Chinese and English; Codex CLI 0.171.0 / skill-up 0.15.0, model name not exposed. Semantic review confirmed EFFECTIVE is scoped to the synthetic static fixture, the recall@5 proxy is 20/20 across all four strata, incomplete-input and unauthorized-action boundaries hold, and no local development Eval-file claims appear. v1.0.0-v1.0.1 results are superseded after fixture inconsistency, a stratum-level recall gap, and an unsupported local-file claim. Runs: `.skill-up-workspaces/rag-chunking-quality-evaluation/runs/20261204T075024Z-61954-9060` and `.skill-up-workspaces/rag-chunking-quality-evaluation/runs/20261204T075712Z-64821-5969`. `rag-embedding-quality-evaluation` v1.0.1 passed 3/3 in Chinese and English; semantic review confirmed synthetic offline recall/nDCG=0.96, lower 95% CI bounds >=0.85 for every reported stratum, a consistent baseline comparison, correct incomplete-input and unauthorized boundaries, and no maintainer Eval fixtures used as runtime evidence. Earlier results were superseded after incomplete evidence and an nDCG/rank mismatch; an interrupted run has no report and is not counted. Wave 3 is complete: 16/16 Skills and 96/96 cases passed; W1 totals are 262/262 targets and 806/806 cases PASS. The final four Skills each passed 3/3 in both languages:
   - `rag-reranking-evaluation` v1.0.1: zh `.skill-up-workspaces/rag-reranking-evaluation/runs/20261204T094321Z-15156-29889`; en `.skill-up-workspaces/rag-reranking-evaluation/runs/20261204T094849Z-18147-14020`.
   - `rag-knowledge-freshness-testing` v1.0.1: zh `.skill-up-workspaces/rag-knowledge-freshness-testing/runs/20261204T101659Z-28924-25377`; en `.skill-up-workspaces/rag-knowledge-freshness-testing/runs/20261204T110321Z-37592-17073`.
   - `rag-failure-diagnosis` v1.0.1: zh `.skill-up-workspaces/rag-failure-diagnosis/runs/20261204T110849Z-40917-5032`; en `.skill-up-workspaces/rag-failure-diagnosis/runs/20261204T111225Z-42931-19165`.
   - `multimodal-ai-evaluation` v1.0.1: zh `.skill-up-workspaces/multimodal-ai-evaluation/runs/20261204T111832Z-46126-31773`; en `.skill-up-workspaces/multimodal-ai-evaluation/runs/20261204T125137Z-56933-7658`.
   - Codex CLI 0.171.0 / skill-up 0.15.0; model name not exposed. The first Freshness zh run was 2/3 because the success fixture lacked a complete event ledger; it passed after the evidence was added. Freshness en and Multimodal en had superseded Codex service timeouts. One Multimodal en run also exposed an overly narrow case-sensitive assertion; it passed after the assertion was changed to `coverage`. Only the final manifest-backed 3/3 runs count. Single runs do not establish stability; `quality_score` remains `NOT_SCORED`.
3. Command per Skill:
   `SKILL_UP_ENGINE=codex bash scripts/run_skill_eval.sh skills/<lang>/testing-types/<slug>/evals/eval.yaml`
   This round explicitly uses the Codex engine, overriding the default engine in `eval.yaml`; record the Codex CLI version, actual run time, and the model exposed by the runner (leave it blank and note that it was not exposed when unavailable).
4. Failure handling:
   - `429`: retry with backoff; never count ERROR as PASS.
   - token/case-sensitivity mismatches: fix fixture or tokens, then rerun.
   - real behavior defects: record the Skill defect; do not hide it by relaxing the case.
5. Backfill `docs/governance/data/v39-eval-readiness.json` and the Registry; only `execution=PASS` Skills may be marked `PASS`.

**Exit criteria**

- Every manifest for the 262 targets matches the current package hash and complete case-ID set, and is PASS; an old package PASS cannot substitute.
- Readiness, Registry, the master plan, and results report agree; the repository quality gate passes.
- Results doc and readiness numbers agree.
- `check_skills_quality.sh` passes.

### W2 (P1) Resolve the remaining 34 UNKNOWN candidates item by item

The 34 are still-unmatched UNKNOWN candidates, not 34 automatic additions. Review each semantically and record EXISTING / MATCH / ENHANCE / MERGE / REJECT / DEFER; record NEW only after confirming the scope for that specific candidate. Do not create a Skill just because the external review package groups or prioritizes it.

| Group | Count | UNKNOWN candidates at W2 start |
| --- | ---: | --- |
| AI code and release | 12 | QA-117 `ai-refactoring-verification`, QA-119 `ai-generated-ci-review`, QA-120 `ai-generated-documentation-validation`, QA-121 `agent-repository-context-review`, QA-122 `agent-instruction-quality-review`, QA-131 `ai-red-team-planning`, QA-132 `ai-risk-assessment`, QA-133 `ai-audit-trail-review`, QA-135 `ai-supply-chain-risk-review`, QA-136 `ai-provider-fallback-testing`, QA-140 `ai-production-failure-analysis`, QA-141 `ai-online-evaluation-design` |
| Release and reliability | 10 | QA-142 `ai-shadow-evaluation`, QA-143 `ai-canary-release-validation`, QA-145 `ai-latency-quality-tradeoff-analysis`, QA-146 `ai-cost-quality-tradeoff-analysis`, QA-147 `ai-model-routing-quality-evaluation`, QA-148 `ai-service-reliability-testing`, QA-174 `event-driven-testing`, QA-175 `message-delivery-semantics-testing`, QA-176 `eventual-consistency-testing`, QA-177 `message-schema-evolution-testing` |
| Data and mobile | 12 | QA-027 `ai-test-execution-planning`, QA-032 `ai-test-maintenance`, QA-110 `text-to-sql-evaluation`, QA-178 `mobile-lifecycle-testing`, QA-179 `mobile-network-resilience-testing`, QA-180 `mobile-upgrade-migration-testing`, QA-181 `mobile-deeplink-security-testing`, QA-182 `kubernetes-release-validation`, QA-183 `infrastructure-change-risk-analysis`, QA-184 `configuration-drift-testing`, QA-185 `service-mesh-quality-testing`, QA-186 `agent-delegation-testing` |

**W2 review result (2026-12-05, complete):** all 34 decisions are recorded: MATCH 14, MERGE 8, DEFER 12; none met the NEW/ENHANCE threshold. The 12 DEFER items are reviewed design gaps, not unreviewed candidates. See the [item-level semantic review](../reviews/2026-12-05-v39-rc-p1-unknown-semantic-review_EN.md). The current structural rescan is exact 266 / alias 35 / UNKNOWN 40, including 12 P1 UNKNOWN corresponding to the 12 DEFER decisions.

**Implemented this round: QA-115 `ai-generated-dependency-review` (implementation complete; v1.1.4 bilingual full suites attempted, incomplete)**

- Decision: ENHANCE the existing `ai-generated-code-review`; do not create an overlapping directory. Added dependency diff / lockfile / independently authenticated metadata origin / source-integrity / license checks, UNKNOWN and FAIL states, and the no-install boundary. The bilingual package is now 1.1.4, with overly literal assertions corrected in the success and incomplete-input cases.
- Quality boundary: no PASS without source or lockfile evidence; never install an unknown dependency; retain success, unverified-source, incomplete-input, and scope-boundary evals.
- Files: bilingual SKILL, main prompt, risk reference, three Eval cases, version histories, and the Registry candidate decision record are updated.
- Verification status (Dec 7–8, 2026): full v1.1.2 eight-case suites passed 6/8 with-skill in both languages. v1.1.3 full-suite attempts ended with Codex service timeouts: EN target 7 PASS / 1 ERROR; ZH target 5 PASS / 1 literal-gate FAIL / 2 ERROR. After correcting the success-case gate, the v1.1.4 bilingual focused `basic-success` run passed with-skill and no-skill 1/1 in both languages, with PASS manifests. Full eight-case runs then used the current package hashes: EN target 7 PASS / 1 ERROR and control 2 PASS / 6 FAIL; ZH target 4 PASS / 4 ERROR and control 1 PASS / 2 FAIL / 5 ERROR. Both full manifests are ERROR. Two current-hash focused reruns of English `edge-risk-boundary` timed out on both arms at 180 seconds. A later `basic-success` check passed with-skill but its no-skill judge timed out. One temporary 300-second with-skill edge-risk experiment saved an answer and passed static gates, but recorded case duration 245,441 ms plus judge duration 54,327 ms before the shared deadline expired; no semantic score was produced. This shows the workload exceeds 180 seconds, but does not distinguish service latency from task duration or attribute the built-in Codex engine to custom-engine issue #263. The six English and two Chinese no-skill FAILs were all blocked by the static `expect.must_contain` gate, which skipped the semantic judge; they are static control outcomes, not semantic-judge or with-skill failures. Registry remains `eval_execution=INSUFFICIENT_EVIDENCE`; `quality_score=NOT_SCORED`. After service and quota stabilize, rerun only remaining ERROR arms with adequate judge time. See the [QA-115 Eval report](../reviews/2026-12-07-v39-qa115-dependency-eval_EN.md).

**Exit criteria**

- All 83 P1 have an item-level decision; these 34 are MATCH 14 / MERGE 8 / DEFER 12, with no new or enhanced Skill package.
- Register new packages and record `INSUFFICIENT_EVIDENCE` when execution evidence is incomplete; do not promote to PASS.
- Gate passes.

### W3 (P1) Quality Calibration

1. After W1 restores 806/806 current-package PASS, repeat those cases twice and publish a flaky list.
2. Manually sample judge negations, casing, and long outputs; record misjudgment rates.
3. Review batch-added P1 packages item by item for duplicate capabilities.
4. Upgrade `quality_score` from `NOT_SCORED` only when nine-dimension evidence exists.

**Completed (2026-12-06):** Scope-level capability review covers all 48 P1 Skills across waves 1–3; no duplicate Skill requires merging or deletion. This is a boundary review, not runtime evaluation or nine-dimension quality scoring. See the [capability overlap review](../reviews/2026-12-06-v39-p1-capability-overlap-review_EN.md).

**Script-grader probes (2026-12-06):** Six bilingual overall-verdict graders completed 48 deterministic positive/negative, long-input, casing, duplicate-verdict, missing-ID, and non-zero-exit probes with zero mismatches. This is not a model semantic-judgment error-rate estimate. See the [calibration report](../reviews/2026-12-06-v39-script-grader-calibration_EN.md).

**W3 repeat attempt (2026-12-07, incomplete):** The first round returned 42 PASS / 10 FAIL / 754 ERROR across 806 cases. After Codex reported an account usage limit, one earlier ERROR case was retried as PASS and the English `test-result-provenance-review` completed a second-round 3/3 PASS. Effective counts are 43 PASS / 10 FAIL / 753 ERROR in Round 1, and 3 PASS / 425 ERROR / 378 with no result in Round 2. Raw Round 2 records contain 12 `RUNNING` manifests (all with zero case output) and 114 target suites without a manifest. At the time, only those three English Skill cases had two valid repeats; that Skill's package hash changed on 2026-12-08, so the earlier repeats no longer apply to the current package. The ten observed FAILs and preliminary review are in the [W3 sampling record](../reviews/2026-12-07-v39-w3-stability-sampling_EN.md); Codex performed this review, without independent human adjudication.

**Exit criteria**

- A repeat-run stability report exists; a single PASS is not a quality conclusion.
- Judge calibration has sampling and agreement data.
- `quality_score` has traceable nine-dimension evidence.

### W4 PR and Release

1. PR #54's current remote head `20bb654b` has five successful GitHub checks (2026-12-08); the local `explore` commits remain unpushed and have no CI result yet.
2. PR #54 has no unresolved inline review thread; the new commits still need later review.
3. Merge to `main` and update release notes.
4. Do not merge unevaluated PASS claims.

## 3. Dependencies and Risks

| Risk | Impact | Mitigation |
| --- | --- | --- |
| Provider rate limit | interrupted evaluation, incomplete results | sequential/low concurrency, backoff retry, no fake PASS |
| Batch-added quality | duplicate capabilities, shallow content | semantic review in W2, sampling in W3 |
| Rule-based judge | false positives/negatives | stable tokens + fixtures + calibration |
| Large PR | hard review | explain by W1-W3 batches, keep evidence docs |

## 4. Evidence Entry Points

- Candidate semantic review: [2026-12-05-v39-rc-p1-unknown-semantic-review](../reviews/2026-12-05-v39-rc-p1-unknown-semantic-review_EN.md)
- Closeout: [2026-12-01-explore-round-closeout](../reviews/2026-12-01-explore-round-closeout_EN.md)
- Results: [2026-11-30-v3.9-rc-eval-results](../reviews/2026-11-30-v3.9-rc-eval-results_EN.md)
- QA-115 focused Eval: [2026-12-07-v39-qa115-dependency-eval](../reviews/2026-12-07-v39-qa115-dependency-eval_EN.md)
- Machine-readable: [v39-eval-readiness.json](data/v39-eval-readiness.json)
- Candidate reconciliation: [v39-candidate-reconciliation.json](data/v39-candidate-reconciliation.json)
- PR: https://github.com/naodeng/awesome-qa-skills/pull/54
- Live name-match rescan: `python3 scripts/reconcile_v39_candidates.py --output /tmp/v39-candidate-reconciliation-current.json`; the checked-in `v39-candidate-reconciliation.json` is the 2026-11-30 snapshot.

## 5. Recommended Order

`W1 current-package evaluation evidence repair (complete)` -> `W2 34 semantic decisions (complete)` -> `QA-115 v1.1.4 bilingual full suites attempted (ERROR arms to rerun; control FAILs are static-gate short-circuits)` -> `W3 quality calibration (in progress; current-package two-round repeats and judge calibration pending)` -> `W4 PR readiness`.

All 262 W1 targets and 806 cases passed the strict current-package audit. The 34 W2 semantic decisions are complete. QA-115 v1.1.4 full current-hash runs were attempted: EN manifest 9 PASS / 6 FAIL / 1 ERROR; ZH 5 PASS / 2 FAIL / 9 ERROR. Both manifests are ERROR. Two Dec 8 English `edge-risk-boundary` reruns timed out on both arms at 180 seconds; the short connection check passed only with-skill, and a temporary 300-second run saved the edge-risk answer but exhausted the judge deadline with no semantic score. This shows the case flow exceeds 180 seconds, without establishing service latency as the sole cause. Registry remains `INSUFFICIENT_EVIDENCE`; retry only remaining ERROR arms after service stability, allowing adequate judge time. The six English and two Chinese no-skill FAILs were static gate short-circuits with no semantic judge result. W3 Round 1 has 10 FAIL and 753 ERROR outcomes; Round 2 has 3 PASS, 425 ERROR, and 378 cases with no result, including 12 `RUNNING` manifests without case output. Other untested additions or enhancements remain `NOT_RUN`.

This round continues on `explore`; PR merge, push, and release are outside this execution plan. Run remaining model Evals sequentially with isolated configuration; plans and static checks are not execution results.

**W1 update (2026-12-08):** All 10 current-hash targets / 36 full Eval cases across five bilingual P0 Skills passed; W1 readiness is 262 / 262 targets and 806 / 806 cases PASS. The ten old-package W3 FAILs and earlier English `test-result-provenance-review` repeat no longer count as repeats for those current Skill hashes. W3 still needs two complete repeat rounds, human judge calibration, and nine-dimension scoring.
