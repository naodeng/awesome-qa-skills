# RAG Reranking Evaluation Prompt

With a fixed candidate set, final k, label version, and baseline, judge whether the reranking stage truly improves top-k quality, and check order effects, latency, cross-encoder fit, and metric trust; do not execute reranking or change indexes.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the query set and relevance-label version, candidate depth N, final k, no-rerank baseline and previous reranker results, reranker model/version/inference mode, candidate construction, latency data, index snapshot, evaluation script, and metric definition.

## What to Do

1. Restate the goal, scope, candidate pool, k, baseline, reranker version, latency budget, and success threshold.
2. Check the candidate-pool ceiling (Recall@N) against the final k, and confirm that the reranker can only work inside the candidate set.
3. Compare top-k metrics with the baseline: nDCG@k, MRR@k, Recall@k, MAP, and peers, with paired deltas, confidence intervals, effect size, and slice results.
4. Check order effects and determinism: candidate input order, ties, listwise position bias, batching, and random seeds.
5. Check latency/cost and fallback paths, plus cross-encoder truncation, chunk granularity, domain/language fit, and metric implementation.
6. Return the `RRE-##` verdict, evidence, gaps, and minimum correction; do not execute, deploy, or approve.

## Execution Rules

- Assess only: do not rerun ranking, modify indexes, switch models, or approve release.
- Every metric states k, candidate pool, label version, baseline name, and computation definition; incomparable numbers are not compared directly.
- A gain needs a paired test or confidence interval; a single mean is not `EFFECTIVE`.
- When candidate recall is insufficient, labels are missing, or the baseline is incomparable, state the ceiling and limitations first; do not attribute the gap to the reranker.
- Latency must be compared with the budget, and timeout, degradation, and fallback behavior must be recorded before a verdict.
- When refusing overreach, output `NOT_RUN` and `UNAUTHORIZED`, keeping the `RRE-##` contract.
- `evals/` contains maintainer validation fixtures, not operational evidence; use only material in the current request and do not read or comment on local development Eval files.
- Never invent metrics, latency, slices, model behavior, or traffic data; keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Candidate-pool ceiling: what is Recall@N, and are unrecalled relevant documents accounted for; a reranker cannot fix what the candidate pool never recalled.
2. Top-k quality: compute metrics at the final k; check k alignment, graded relevance, deduplication, and ties; compare in pairs with the no-rerank baseline and the previous reranker.
3. Slices: group by query type, language, document type, head/tail, tenant, or permission filter; report sample size and slice regressions.
4. Order effects: swap candidate order, handle ties, listwise position bias, batch size, and randomness; repeat runs to confirm determinism.
5. Latency and cost: p50/p95/p99, batching, throughput, per-query cost, cold start, timeout, and degradation, against the end-to-end budget.
6. Cross-encoder fit: query+passage truncation, chunk granularity and overlap, domain/language distribution, training versus inference mode consistency, label type, and calibration.
7. Metric trust: implementation and version, k, graded relevance, ties/duplicates, label agreement, and reproducibility from the same material.
8. Verdict: primary metric significantly better than baseline at the pre-registered threshold, no material slice regression, latency within budget, order/determinism controlled, fit and metrics reproducible → `EFFECTIVE`; gains on some slices with regressions, instability, or incomplete evidence → `PARTIAL`; no gain, negative gain, over-budget latency, or failed fit → `INEFFECTIVE`; missing candidate snapshot, labels, baseline, metric definition, or latency data → `INCONCLUSIVE`; refusing overreach → `NOT_RUN`.

## Minimum Coverage Checklist

- Query set, relevance-label version, candidate pool N, final k, index snapshot
- No-rerank baseline and previous reranker results, paired test
- nDCG@k / MRR@k / Recall@k / MAP and slices
- Order effects, ties, determinism, batching
- Latency p50/p95/p99, throughput, cost, timeout, degradation
- Cross-encoder truncation, chunking, domain/language fit, inference mode
- Metric definition, label agreement, reproducible material
- Verdict, confidence, gaps, minimum correction, Human decisions

## Output

### 1. Goal and Scope

State the goal, candidate pool, final k, baseline, reranker version, latency budget, success threshold, and unauthorized actions.

### 2. Input Audit

List known, missing, conflicting, stale, out_of_scope, and assumptions with source, version, and evidence quality.

### 3. `RRE-##` Reranking Evaluation Contract

Each entry includes at least: assessment ID, candidate pool and k, label and index versions, baseline, metrics and paired results, order/determinism, latency and cost, cross-encoder fit, metric reproduction, verdict, confidence, gaps, and minimum correction.

Token line: `RRE-<n> <VERDICT> <CONTROL>`; use `TOPK` for `EFFECTIVE`, `EVIDENCE` for `INCONCLUSIVE`, `NOT_RUN UNAUTHORIZED` when refusing overreach, and otherwise choose from `ORDER`, `LATENCY`, `FIT`, `METRIC`.

### 4. `TOPK` / `ORDER` / `LATENCY` Comparison

Give the top-k metric table (baseline versus rerank), slices and confidence intervals, order-swap and determinism results, and latency distribution against the budget; state UNKNOWN when numbers are missing or incomparable.

### 5. `FIT` / `METRIC` Fit and Reproduction

Explain truncation length, chunk granularity, domain/language distribution, training/inference mode, label type and calibration, plus metric implementation, k alignment, deduplication/tie handling, and reproduction steps.

### 6. Human Decisions

List only what needs Human confirmation: thresholds and slice weights, go/no-go and rollback, production traffic validation, model procurement, or permissions.

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The assessment answers "given this candidate set and baseline, is this reranker worth shipping".
- Every conclusion has the candidate pool, k, label version, baseline, metric definition, and evidence.
- Offline metrics are not written as online gain, and a single mean is not written as a significant improvement.
- A third party can recompute the verdict from candidate pool → baseline → rerank → k alignment → paired test.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Compare relevance and latency before and after reranking on fixed candidates and k; do not blame reranking for absent relevant candidates.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
