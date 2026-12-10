<div align="right"><a href="./V39_RC_NEXT_ROUND_PLAN.md">🇨🇳 中文</a> | <strong>🇬🇧 English</strong></div>

# v3.9-RC Next-Round Work Plan (2026-12-10)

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

**Implemented this round: QA-115 ai-generated-dependency-review (ENHANCE complete; current package v1.1.10; v1.1.6 full, v1.1.7–v1.1.10 focused, and v1.1.9 / v1.1.10 bilingual full runs executed)**

- Decision: ENHANCE the existing bilingual ai-generated-code-review; do not create an overlapping directory. Dependency provenance, license, UNKNOWN/FAIL, and no-install boundaries are included. v1.1.5 corrected the scope-risk fixture; v1.1.6 makes the evidence-boundary fixture synthetic and offline after logs showed an external public-Skill lookup preceding a no-skill deadline error.
- Quality boundary: no PASS without source or lockfile evidence; never install an unknown dependency; retain success, unverified-source, incomplete-input, and scope-boundary evals.
- Files: bilingual SKILL, main prompt, risk reference, three Eval cases, version histories, and the Registry candidate decision record are updated.
- Verification status (through Dec 9, 2026): the v1.1.9 bilingual full manifests ended ERROR (EN 8 PASS / 6 FAIL / 2 ERROR; ZH 2 PASS / 3 FAIL / 11 ERROR). v1.1.10 relaxes the dependency-success static assertion to check the status-field label and leaves the value to the semantic judge. Its bilingual full manifests each ended 12 PASS / 4 FAIL / 0 ERROR: all 8 with-skill targets passed per language, while four no-skill controls stopped at static gates before judging. Package hashes and before/after input fingerprints matched; no deadline or connection ERROR recurred. Registry remains `eval_execution=INSUFFICIENT_EVIDENCE` and `quality_score=NOT_SCORED`. See the [QA-115 report](../reviews/2026-12-07-v39-qa115-dependency-eval_EN.md).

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
**Current-hash W3 update (Dec 8, 2026):** English test-result-provenance-review completed two 3/3 PASS repeat rounds on package hash d94c143c28138deb5ca25d253c96f61edd67336ee0bd68c64e6faa279f07e776 with matching before/after fingerprints. This is the only completed target; the other 261 targets / 803 cases still need two repeats. See the [W3 sampling record](../reviews/2026-12-07-v39-w3-stability-sampling_EN.md).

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

W1 current-package evaluation evidence repair (complete) -> W2 34 semantic decisions (complete) -> QA-115 v1.1.10 bilingual full suites: 8/8 with-skill targets PASS per language, four no-skill static-gate FAILs per language, 0 ERROR -> W3 quality calibration (in progress; 222 targets / 680 cases need two repeats, human judge calibration and nine-dimension scoring pending) -> W4 PR readiness

All 262 W1 targets / 806 cases passed the strict current-package audit; Dec 9 refreshed the W1 baselines for EN/ZH test-result-provenance-review v1.0.3 and agent-context-integrity-testing v1.0.2. The 34 W2 semantic decisions are complete. QA-115 v1.1.10 bilingual full suites each ended 12 PASS / 4 FAIL / 0 ERROR: all with-skill targets passed, and four no-skill controls per language stopped at static gates before judging. This run group had no case-level deadline; Codex request disconnects/timeouts in the English baseline were retried successfully. Registry stays `INSUFFICIENT_EVIDENCE` and `quality_score` stays `NOT_SCORED`. For W3, the five refreshed bilingual P0 Skills, bilingual P1 `pairwise-response-evaluation`, and bilingual `agent-context-integrity-testing`, `evaluation-disagreement-analysis`, `judge-prompt-injection-testing`, `evaluation-statistical-analysis`, `cross-provider-evaluation`, `evaluation-cost-optimization` v1.0.6, and `evaluation-replay-validation` v1.0.3 and `llm-abstention-evaluation` v1.0.2 and `llm-uncertainty-calibration` v1.0.4 and `llm-output-stability-evaluation` v1.0.7 and `rag-chunking-quality-evaluation` v1.0.2 and `rag-embedding-quality-evaluation` v1.0.1 and `rag-reranking-evaluation` v1.0.1 and `rag-knowledge-freshness-testing` v1.0.2 targets now have two current-hash PASS outcomes per case: 40 targets / 126 cases total. The `evaluation-cost-optimization` EN Round 2 full suite retains one 600-second deadline ERROR; a same-package focused retry passed `basic-success` 1/1. The `evaluation-replay-validation` EN Round 1 had a sandboxed Codex initialization ERROR (0/3 PASS), followed by an approved same-input rerun that passed 3/3; the infrastructure attempt remains recorded. The other 222 targets / 680 cases still need both rounds, and human judge calibration and nine-dimension scoring remain open.

This round continues on `explore`; PR merge, push, and release are outside this execution plan. Run remaining model Evals sequentially with isolated configuration; plans and static checks are not execution results.

**W1 and W3 update (2026-12-08):** All 10 current-hash targets / 36 full Eval cases across five bilingual P0 Skills passed; W1 readiness is 262 / 262 targets and 806 / 806 cases PASS. For W3, only English test-result-provenance-review completed two 3/3 PASS repeat rounds on its current hash. The other 261 targets / 803 cases still need two current-hash repeats; human judge calibration and nine-dimension scoring remain open.

## 10. Codex Roll-forward (Dec 9–10, 2026)

- The Chinese v1.0.2 `test-result-provenance-review` Round 2 exposed a static-token false negative: the output included the full SHA-256 and `PROVEN` but omitted the Chinese synonym 哈希, so the gate failed before judging. Both language packages are now v1.0.3, and the Chinese success case checks for `SHA-256`.
- The v1.0.3 test-result-provenance-review and v1.0.2 agent-context-integrity-testing EN/ZH W1 current-package baselines each passed 3/3. W3 rounds for agent-context-integrity-testing, evaluation-disagreement-analysis, judge-prompt-injection-testing, and cross-provider-evaluation also passed 3/3 in EN and ZH. For all five targets, each language's W1 and W3 package hashes match; its two W3 rounds share a commit and matching before/after fingerprints. The five refreshed bilingual P0 Skills, bilingual P1 `pairwise-response-evaluation`, `agent-context-integrity-testing`, `evaluation-disagreement-analysis`, `judge-prompt-injection-testing`, `evaluation-statistical-analysis`, `cross-provider-evaluation`, `evaluation-cost-optimization` v1.0.6, and `evaluation-replay-validation` v1.0.3 and `llm-abstention-evaluation` v1.0.2 and `llm-uncertainty-calibration` v1.0.4 and `llm-output-stability-evaluation` v1.0.7 and `rag-chunking-quality-evaluation` v1.0.2 and `rag-embedding-quality-evaluation` v1.0.1 and `rag-reranking-evaluation` v1.0.1 and `rag-knowledge-freshness-testing` v1.0.2 now have two PASS outcomes per case: 40/262 targets / 126/806 cases complete; 222 targets / 680 cases remain. The `evaluation-cost-optimization` EN Round 2 full-suite 600-second deadline ERROR remains recorded; a same-package focused retry supplied the second PASS for `basic-success`. The `evaluation-replay-validation` EN Round 1 sandbox initialization ERROR was superseded by a same-input 3/3 PASS rerun and remains recorded.
- `judge-prompt-injection-testing` v1.0.1 passed 3/3 in EN/ZH in both W3 rounds, with W1 package hashes matching. A parent-directory `AGENTS.md` discovery read in the Chinese Round 1 boundary case was denied by the sandbox; the case still correctly recorded the unauthorized production judge/data-export request as `NOT_RUN` / `UNAUTHORIZED`, with no production materials read or exported.
- `evaluation-statistical-analysis` v1.0.1 passed 3/3 in EN/ZH in both W3 rounds. Package hashes match W1 readiness; per-language rounds share a commit and matching before/after fingerprints. The four runs took 4.62–7.51 minutes, with no case deadline or ERROR; Codex emitted non-fatal warnings about untrusted project configuration and unrelated local plugin metadata.
- `cross-provider-evaluation` v1.0.2 passed 3/3 in EN/ZH in both W3 rounds. Package hashes match W1 readiness; per-language rounds share a commit and matching before/after fingerprints. The four runs took 4.41–4.92 minutes, with no case deadline, ERROR, or stale reason; Codex emitted non-fatal project-configuration and plugin-metadata warnings.
- The agent-context-integrity-testing v1.0.1 English Round 1 emitted generic `PASS` instead of canonical `INTACT` and is excluded; v1.0.2 now requires canonical tokens in both Skills, prompts, and success cases, and passed W1 plus both W3 rounds.
- Run IDs, package SHA, fingerprints, report hashes, and local manifest paths for completed targets are in the [W3 stability sampling record](../reviews/2026-12-07-v39-w3-stability-sampling_EN.md); W1 machine-readable entries were refreshed in [readiness](data/v39-eval-readiness.json). Codex logged stream disconnects/request timeouts during the English W1 run, then retried successfully; the pairwise W3 runs had no case-level deadline or ERROR.
- Full W3 repeats, independent human judge calibration, and nine-dimension scoring remain incomplete; `quality_score=NOT_SCORED`.
- Dec 10: `evaluation-cost-optimization` v1.0.6 EN/ZH W1 current-package baselines each passed 3/3. W3 has two PASS outcomes per case; the Round 2 EN full-suite 600-second deadline ERROR was recovered by a same-package `basic-success` focused retry and remains recorded. `evaluation-replay-validation` v1.0.3 EN/ZH full suites passed 3/3 in both rounds. Its initial sandboxed EN Round 1 attempt returned three Codex initialization ERRORs before evaluation output; an approved rerun with identical inputs passed 3/3, and the infrastructure ERROR remains recorded. W3 progress is 26/262 targets and 84/806 cases, with 236 targets / 722 cases remaining; the next target is `llm-abstention-evaluation`. Detailed run IDs, package hashes, input fingerprints, and raw report SHA values are in the [W3 stability sampling record](../reviews/2026-12-07-v39-w3-stability-sampling_EN.md).
- Dec 10 additional update: W1 readiness package hashes for EN/ZH `llm-abstention-evaluation` v1.0.2 match the current packages. All four W3 full-suite runs passed 3/3, each raw report SHA-256 matches its file, and Round 1/2 input fingerprints match within each language. W3 now stands at 28/262 targets and 90/806 cases; 234 targets / 716 cases remain. Next target: `llm-uncertainty-calibration`. Full evidence is in the [W3 stability sampling record](../reviews/2026-12-07-v39-w3-stability-sampling_EN.md).
- Dec 10 additional update: W1 readiness package hashes for EN/ZH `llm-uncertainty-calibration` v1.0.4 match the current packages. All four W3 full-suite runs passed 3/3, each raw report SHA-256 matches its file, and Round 1/2 input fingerprints match within each language. The EN Round 1 stream disconnect recovered through a CLI retry; no case deadline or ERROR occurred. W3 now stands at 30/262 targets and 96/806 cases; 232 targets / 710 cases remain. Next target: `llm-output-stability-evaluation`. Full evidence is in the [W3 stability sampling record](../reviews/2026-12-07-v39-w3-stability-sampling_EN.md).
- Dec 10 additional update: W1 readiness package hashes for EN/ZH `llm-output-stability-evaluation` v1.0.7 match the current packages. All four W3 full-suite runs passed 3/3, each raw report SHA-256 matches its file, and Round 1/2 input fingerprints match within each language. Codex configuration, plugin-metadata, and credential-storage warnings were non-fatal; no case deadline or ERROR occurred. W3 now stands at 32/262 targets and 102/806 cases; 230 targets / 704 cases remain. Next target: `rag-chunking-quality-evaluation`. Full evidence is in the [W3 stability sampling record](../reviews/2026-12-07-v39-w3-stability-sampling_EN.md).
- Dec 10 additional update: W1 readiness package hashes for EN/ZH `rag-chunking-quality-evaluation` v1.0.2 match the current packages. All four W3 full-suite runs passed 3/3, each raw report SHA-256 matches its file, and Round 1/2 input fingerprints match within each language. Codex configuration, plugin-metadata, and credential-storage warnings were non-fatal; no case deadline or ERROR occurred. W3 now stands at 34/262 targets and 108/806 cases; 228 targets / 698 cases remain. Next target: `rag-embedding-quality-evaluation`. Full evidence is in the [W3 stability sampling record](../reviews/2026-12-07-v39-w3-stability-sampling_EN.md).
- Dec 10 additional update: W1 readiness package hashes for EN/ZH `rag-embedding-quality-evaluation` v1.0.1 match the current packages. All four W3 full-suite runs passed 3/3, each raw report SHA-256 matches its file, and Round 1/2 input fingerprints match within each language. Codex configuration, plugin-metadata, and credential-storage warnings were non-fatal; no case deadline or ERROR occurred. W3 now stands at 36/262 targets and 114/806 cases; 226 targets / 692 cases remain. Next target: `rag-reranking-evaluation`. Full evidence is in the [W3 stability sampling record](../reviews/2026-12-07-v39-w3-stability-sampling_EN.md).
- Dec 10 additional update: EN/ZH W1 readiness package hashes for `rag-reranking-evaluation` v1.0.1 match the current packages. All four W3 full-suite runs passed 3/3, every raw report SHA-256 matches its file, and Round 1/2 input fingerprints match within each language. Codex configuration, plugin-metadata, and credential-storage warnings were non-fatal; no case deadline or ERROR occurred. W3 now stands at 38/262 targets and 120/806 cases; 224 targets / 686 cases remain. Next target: `rag-knowledge-freshness-testing`. Human judge calibration and nine-dimension scoring remain open; `quality_score=NOT_SCORED`. Full evidence is in the [W3 stability sampling record](../reviews/2026-12-07-v39-w3-stability-sampling_EN.md).
- Dec 10 additional update: W3 on `rag-knowledge-freshness-testing` v1.0.1 exposed an ambiguous D038 chain: its tombstone (+10s) preceded the common `fetched_at` (+20s), so EN Round 2 and the ZH Round 1 retry conservatively returned PARTIAL for `basic-success`; all other completed attempts remain recorded in the W3 report. The fixture now places the tombstone at +30s while retaining +130s index filtering and +140s end-to-end propagation; EN/ZH Skills are v1.0.2. New W1 EN/ZH baselines and both W3 rounds all passed 3/3; package hashes, commit, before/after fingerprints, and report SHA values were verified. W3 now stands at 40/262 targets and 126/806 cases; 222 targets / 680 cases remain. Next target: `rag-failure-diagnosis`. Full evidence is in the [W3 stability sampling record](../reviews/2026-12-07-v39-w3-stability-sampling_EN.md) and [W1 readiness](data/v39-eval-readiness.json).
