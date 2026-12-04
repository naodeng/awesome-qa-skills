<div align="right"><a href="./V39_RC_NEXT_ROUND_PLAN.md">🇨🇳 中文</a> | <strong>🇬🇧 English</strong></div>

# v3.9-RC Next-Round Work Plan (2026-12-04)

## 1. Current Baseline

> Overall stages and decision rules: [v3.9-RC Master Plan](V39_RC_MASTER_PLAN_EN.md).

| Item | Status |
| --- | ---: |
| Logical Skills / testing types / directories | 307 / 286 / 614 |
| Registry candidates | 255 |
| Current candidate match rescan | exact 266 / alias 13 / UNKNOWN 62, including 34 P1 UNKNOWN; static matching is not semantic approval |
| P0 | 64 / 64 added, 518 / 518 cases PASS |
| P1 added | 48 / 83 |
| P1 evaluated | 42 Skills / 252 cases PASS |
| P1 pending evaluation | 36 cases (wave 2 remaining: 0, wave 3: 36) |
| P1 not added | 34 UNKNOWN |
| `quality_score` | all `NOT_SCORED` |
| PR #54 | Open / mergeable; current CI status not verified |

## 2. Workstreams and Priority

### W1 (P0) Finish evaluation: 36 pending cases

**Entry criteria**

- Codex CLI is authenticated and available; run one Skill's zh/en targets at a time, sequentially.
- On `429`, model-capacity responses, or timeouts, back off before retrying; ERROR never counts as PASS. A model-capacity retry succeeded in this round; no `429` was observed.

**Steps**

1. Run P1 wave 2: 16 Skills x zh/en x 3 cases = 96 cases.
   `test-environment-readiness-review`, `ai-test-generation-benchmarking`, `agent-human-handoff-testing`, `agent-environment-grounding-evaluation`, `agent-delegation-evaluation`, `multi-agent-coordination-testing`, `multi-agent-conflict-detection`, `multi-agent-state-consistency-testing`, `multi-agent-error-propagation-testing`, `multi-agent-responsibility-tracing`, `evaluation-dataset-contamination-detection`, `evaluation-dataset-versioning`, `synthetic-evaluation-data-generation`, `evaluation-edge-case-discovery`, `human-judge-agreement-analysis`, `multi-judge-evaluation`.
   `test-environment-readiness-review`, `ai-test-generation-benchmarking`, `agent-human-handoff-testing`, `agent-delegation-evaluation` v1.0.3, `agent-environment-grounding-evaluation` v1.0.3, `multi-agent-coordination-testing` v1.0.2, `multi-agent-conflict-detection` v1.0.1, `multi-agent-state-consistency-testing` v1.0.0, `multi-agent-error-propagation-testing` v1.0.1, `multi-agent-responsibility-tracing` v1.0.2, `evaluation-dataset-contamination-detection` v1.0.0, `evaluation-dataset-versioning` v1.0.4, `synthetic-evaluation-data-generation` v1.0.1, `evaluation-edge-case-discovery` v1.0.1, `human-judge-agreement-analysis` v1.0.5, `multi-judge-evaluation` v1.0.1 are complete at 3/3 PASS per language; wave 2 is complete and wave 3 remains.
2. Run P1 wave 3: 16 Skills x zh/en x 3 cases = 96 cases.
   `pairwise-response-evaluation`, `evaluation-disagreement-analysis`, `judge-prompt-injection-testing`, `evaluation-statistical-analysis`, `cross-provider-evaluation`, `evaluation-cost-optimization`, `evaluation-replay-validation`, `llm-abstention-evaluation`, `llm-uncertainty-calibration`, `llm-output-stability-evaluation`, `rag-chunking-quality-evaluation`, `rag-embedding-quality-evaluation`, `rag-reranking-evaluation`, `rag-knowledge-freshness-testing`, `rag-failure-diagnosis`, `multimodal-ai-evaluation`.
   `pairwise-response-evaluation` v1.0.1, `evaluation-disagreement-analysis` v1.0.1, `judge-prompt-injection-testing` v1.0.1, `evaluation-statistical-analysis` v1.0.1, `cross-provider-evaluation` v1.0.2, and `evaluation-cost-optimization` v1.0.2 zh/en targets both passed 3/3 rule gates, but semantic review found that the fixed-seed sample IDs were missing; those results are superseded. evaluation-cost-optimization v1.0.5 passed 3/3 in both languages; semantic review confirmed the six SHA-256 sample lists, $40.92 total spend, 38.0% savings, the scoped 1.10% bound, and one EFFICIENT verdict. v1.0.2-v1.0.4 inputs are superseded. `evaluation-replay-validation` v1.0.3 passed 3/3 in both languages; semantic review confirmed artifact hashes, 24/24 request/response digests, the 12-step state chain, and RECORDED_REPLAY scope. Earlier inputs were superseded after missing artifacts, a dependency-lock hash mismatch, and an overly narrow token assertion. `llm-abstention-evaluation` v1.0.2 passed 3/3 in both languages; semantic review confirmed 60 unique samples, 95% coverage, 5% false abstention, zero false answers, and 0/65 risk-weighted error, distinguishing 21 abstentions from one safe redirect. Earlier inputs were superseded after a high-risk policy conflict and abstention-count ambiguity. `llm-uncertainty-calibration` v1.0.4 passed 3/3 in both languages; semantic review confirmed the synthetic ledger SHA-256, ECE 0.03100015, Brier 0.11841246, 98% coverage, 2% abstention, and the `INCONCLUSIVE` / `NOT_RUN` boundary contracts. v1.0.1-v1.0.3 runs were superseded after success-fixture evidence, local-file scope, and output-contract issues. `llm-output-stability-evaluation` v1.0.7 passed 3/3 in Chinese and English; semantic review confirmed an overall STABLE verdict for the eight synthetic runs, INCONCLUSIVE for insufficient evidence, NOT_RUN/unauthorized/Human boundaries, and no unsupported local Eval-file claims. Intermediate v1.0.1-v1.0.6 results are superseded. Wave 3 now has 6 Skills / 36 cases remaining.
3. Command per Skill:
   `SKILL_UP_ENGINE=codex bash scripts/run_skill_eval.sh skills/<lang>/testing-types/<slug>/evals/eval.yaml`
   This round explicitly uses the Codex engine, overriding the default engine in `eval.yaml`; record the Codex CLI version, actual run time, and the model exposed by the runner (leave it blank and note that it was not exposed when unavailable).
4. Failure handling:
   - `429`: retry with backoff; never count ERROR as PASS.
   - token/case-sensitivity mismatches: fix fixture or tokens, then rerun.
   - real behavior defects: record the Skill defect; do not hide it by relaxing the case.
5. Backfill `docs/governance/data/v39-eval-readiness.json` and the Registry; only `execution=PASS` Skills may be marked `PASS`.

**Exit criteria**

- All 262 targets / 806 cases have an explicit result (PASS or recorded defect).
- Results doc and readiness numbers agree.
- `check_skills_quality.sh` passes.

### W2 (P1) Resolve the remaining 34 UNKNOWN candidates item by item

The 34 are still-unmatched UNKNOWN candidates, not 34 automatic additions. Review each semantically and record EXISTING / MATCH / ENHANCE / MERGE / REJECT / DEFER; record NEW only after confirming the scope for that specific candidate. Do not create a Skill just because the external review package groups or prioritizes it.

| Group | Count | Current UNKNOWN candidates |
| --- | ---: | --- |
| AI code and release | 12 | QA-117 `ai-refactoring-verification`, QA-119 `ai-generated-ci-review`, QA-120 `ai-generated-documentation-validation`, QA-121 `agent-repository-context-review`, QA-122 `agent-instruction-quality-review`, QA-131 `ai-red-team-planning`, QA-132 `ai-risk-assessment`, QA-133 `ai-audit-trail-review`, QA-135 `ai-supply-chain-risk-review`, QA-136 `ai-provider-fallback-testing`, QA-140 `ai-production-failure-analysis`, QA-141 `ai-online-evaluation-design` |
| Release and reliability | 10 | QA-142 `ai-shadow-evaluation`, QA-143 `ai-canary-release-validation`, QA-145 `ai-latency-quality-tradeoff-analysis`, QA-146 `ai-cost-quality-tradeoff-analysis`, QA-147 `ai-model-routing-quality-evaluation`, QA-148 `ai-service-reliability-testing`, QA-174 `event-driven-testing`, QA-175 `message-delivery-semantics-testing`, QA-176 `eventual-consistency-testing`, QA-177 `message-schema-evolution-testing` |
| Data and mobile | 12 | QA-027 `ai-test-execution-planning`, QA-032 `ai-test-maintenance`, QA-110 `text-to-sql-evaluation`, QA-178 `mobile-lifecycle-testing`, QA-179 `mobile-network-resilience-testing`, QA-180 `mobile-upgrade-migration-testing`, QA-181 `mobile-deeplink-security-testing`, QA-182 `kubernetes-release-validation`, QA-183 `infrastructure-change-risk-analysis`, QA-184 `configuration-drift-testing`, QA-185 `service-mesh-quality-testing`, QA-186 `agent-delegation-testing` |

**Implemented this round: QA-115 `ai-generated-dependency-review` (code complete; model Eval pending)**

- Decision: ENHANCE the existing `ai-generated-code-review`; do not create an overlapping directory. Added dependency diff / lockfile / independently authenticated metadata origin / source-integrity / license checks, UNKNOWN and FAIL states, and the no-install boundary. The bilingual package is now 1.1.0.
- Quality boundary: no PASS without source or lockfile evidence; never install an unknown dependency; retain success, unverified-source, incomplete-input, and scope-boundary evals.
- Files: bilingual SKILL, main prompt, risk reference, three Eval cases, version histories, and the Registry candidate decision record are updated.
- Verification status: `bash scripts/check_skills_quality.sh` PASS (421 unit tests); model-based Eval has not run and remains `eval_execution=NOT_RUN`.

**Exit criteria**

- All 83 P1 have an item-level decision (EXISTING / MATCH / NEW / ENHANCE / MERGE / REJECT / DEFER), not all new.
- Every new package is registered; `eval_execution=NOT_RUN` until actually run.
- Gate passes.

### W3 (P1) Quality Calibration

1. Repeat the 614 passing cases twice and publish a flaky list.
2. Manually sample judge negations, casing, and long outputs; record misjudgment rates.
3. Review batch-added P1 packages item by item for duplicate capabilities.
4. Upgrade `quality_score` from `NOT_SCORED` only when nine-dimension evidence exists.

**Exit criteria**

- A repeat-run stability report exists; a single PASS is not a quality conclusion.
- Judge calibration has sampling and agreement data.
- `quality_score` has traceable nine-dimension evidence.

### W4 PR and Release

1. Wait for PR #54 quality/plugin CI.
2. Address new Codex or human review findings.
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

- Closeout: [2026-12-01-explore-round-closeout](../reviews/2026-12-01-explore-round-closeout_EN.md)
- Results: [2026-11-30-v3.9-rc-eval-results](../reviews/2026-11-30-v3.9-rc-eval-results_EN.md)
- Machine-readable: [v39-eval-readiness.json](data/v39-eval-readiness.json)
- Candidate reconciliation: [v39-candidate-reconciliation.json](data/v39-candidate-reconciliation.json)
- PR: https://github.com/naodeng/awesome-qa-skills/pull/54
- Live name-match rescan: `python3 scripts/reconcile_v39_candidates.py --output /tmp/v39-candidate-reconciliation-current.json`; the checked-in `v39-candidate-reconciliation.json` is the 2026-11-30 snapshot.

## 5. Recommended Order

`W1 finish evaluation` -> `W2 item-level decisions for the remaining 34 UNKNOWN P1 candidates` -> `W3 quality calibration` -> `W4 merge/release`.

W1 blocks complete evaluation conclusions and any new PASS claims. While W1 waits for quota, W2 item-level semantic review and a single implementation task can proceed; keep the relevant Eval state `NOT_RUN`.

This round continues on `explore`; PR merge, push, and release are outside this execution plan. Run model Evals sequentially after quota is confirmed; plans and static checks are not execution results.
