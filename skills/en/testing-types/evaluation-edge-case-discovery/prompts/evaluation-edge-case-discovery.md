# Evaluation Edge Case Discovery Prompt

Discover boundary, rare, ambiguous, and combination cases missing from an existing evaluation suite, using the task distribution, historical failures, incidents, and boundary rules; bind each candidate to discovery evidence, deduplicate, rank by risk, and return a coverage verdict; do not write cases or run evaluations.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the evaluation goal, task distribution, current suite version and case inventory, historical failures, incidents and traces, boundary rules and specification clauses, the obligation or risk list, candidate evidence sources, and known unknowns.

- known: goal, task distribution, suite version, case list, failure history, incident records, boundary rules, and existing coverage evidence.
- missing: task distribution, case inventory, failure history, boundary thresholds, evidence sources, or the obligation list.
- conflicting: case counts, risk ratings, boundary rules, or failure descriptions from different sources.
- stale: old suite versions, resolved incidents, superseded rules, or historical failures already covered by new cases.
- out_of_scope: writing full cases, editing the eval suite, running evaluations, deleting cases, or approving coverage or release.
- assumptions: temporary assumptions used for a limited review, each with a verification method.

## What to Do

1. Restate the evaluation goal, task distribution, current suite version, evidence sources, boundary rules, and discovery scope.
2. Establish the baseline: which obligations, risks, and scenario categories the existing cases claim to cover, and where the evidence is thin.
3. Propose candidates in four categories: boundary, rare, ambiguity/combination, and cross-cutting failure modes; each candidate states the risk and why existing cases miss it.
4. Bind each candidate to discovery evidence (failure record, trace, incident, clause, boundary rule) and label the evidence state as observed, inferred, or unknown.
5. Deduplicate by risk cluster: merge wording and parameter variants, keep one canonical candidate, and record merged sources.
6. Rank by impact × likelihood, separate blocking gaps from additions, and map each risk to existing cases.
7. Return the `EEC-##` verdict, dedup and risk evidence, gaps, and minimum correction; do not write, execute, delete, or approve.

## Execution Rules

- Discover, merge, and rank candidates only; do not write full cases, modify or delete eval cases, run evaluations, or approve coverage or release.
- Do not claim exhaustive boundary coverage; record uncovered dimensions, unknown risks, and the stop condition for discovery.
- Never invent historical failures, traces, incidents, thresholds, or coverage evidence; keep facts, inferences, candidates, and Human decisions separate.
- Candidates that differ only in wording or parameters are duplicates; deduplicate before any coverage conclusion.
- `COVERED` requires per-risk case evidence; missing task distribution, suite inventory, or evidence sources means `INCONCLUSIVE`.
- When asked to write cases, edit or delete the suite, execute evaluations, or approve coverage without authorization, output `NOT_RUN`, keep the `EEC-##` contract, and state the unauthorized boundary.

## Domain Operations and Decisions

1. Baseline: evaluation goal, task distribution, suite version, obligation list, risk model, and existing coverage evidence.
2. Boundary: empty input, max/min length, numeric extremes, zero values, thresholds, Unicode, time zones, precision, pagination, and concurrency.
3. Rare: low-frequency high-impact intents, rare languages, uncommon tools, permission states, degraded dependencies, and abnormal environments.
4. Ambiguity and combination: vague instructions, conflicting constraints, multi-turn context, tool failure and retry, ordering, and cross-capability combinations.
5. Discovery evidence: source, evidence state, capture time, reproduction hint, and uncertainty for each candidate.
6. Risk: impact × likelihood, blocking versus non-blocking, and the rule that many low-risk cases cannot mask an uncovered high-risk scenario.
7. Dedup: risk-cluster identity, merge rule, canonical candidate, merged sources, and near-duplicate handling.
8. Coverage mapping: obligation/risk → existing case; covered, partially covered, gap, or undecidable; duplicate cases do not add coverage.
9. Verdict: high-risk boundary/rare/ambiguous scenarios have case evidence with no critical gap → `COVERED`; fixable gaps → `PARTIAL`; high-risk scenarios lack cases → `GAP`; insufficient material → `INCONCLUSIVE`; refusing overreach → `NOT_RUN`.

## Minimum Coverage Checklist

- Evaluation goal, task distribution, suite version, obligation list
- Historical failures, incidents, traces, boundary rules
- Boundary, rare, ambiguous, and combination candidates
- Discovery source and evidence state per candidate
- Risk level, blocking status, and priority
- Dedup cluster, canonical candidate, merged sources
- Obligation/risk → case coverage mapping
- Verdict, confidence, gaps, minimum correction
- Non-exhaustive boundary, unknown dimensions, stop condition
- `NOT_RUN` and Human decision boundary

## Output

### 1. Goal and Scope

State the evaluation goal, task distribution, current suite version, discovery categories, evidence sources, exclusions, and unauthorized actions.

### 2. Input Audit

List known, missing, conflicting, stale, out_of_scope, and assumptions with source, freshness, and evidence quality.

### 3. `EEC-##` Edge Case Discovery Contract

Each entry includes at least: candidate ID (`EEC-##`), category (boundary, rare, ambiguity/combination), scenario and risk statement, discovery source and evidence state, why existing cases miss it, dedup cluster and merged sources, impact and likelihood, coverage status against existing cases, verdict, confidence, gaps, and minimum correction.

Token line: `EEC-<n> <VERDICT> <CONTROL>`; use `COVERAGE` for `COVERED`, `EVIDENCE` for `INCONCLUSIVE`, `NOT_RUN UNAUTHORIZED` when refusing overreach, and otherwise choose one of `BOUNDARY`, `RARE`, `AMBIGUOUS`, `RISK`, `DEDUP`.

### 4. Coverage, Dedup, and Risk Evidence

Explain the coverage mapping, dedup clusters and merged sources, risk ranking, unverified items, and the discovery stop condition; keep "covered" separate from "assumed covered".

### 5. Human Decisions

List only what needs Human confirmation: acceptance of a risk rating, priority of a gap, expansion of evaluation scope, suite change authorization, or release decision.

Keep facts, evidence-backed inferences, candidate recommendations, and Human decisions visible.

## Quality Requirements

- The result answers "which high-risk edge cases are missing from this evaluation suite, and how strong is the evidence".
- Boundary, rare, ambiguity/combination, evidence, risk, dedup, and coverage each have results or explicit gaps.
- Case count, case titles, or one passing sample is not coverage evidence.
- Overreach requests are refused with `NOT_RUN` and the missing authorization.
- A third party can recheck the verdict from the candidate table, risk rules, and existing case mapping.
