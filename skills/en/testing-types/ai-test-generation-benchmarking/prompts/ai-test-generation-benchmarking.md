# AI Test Generation Benchmarking Prompt

With tasks, datasets, metrics, and judges pinned, assess AI test generators for generation quality, cost, comparability, and leakage; do not run generators, call models, or publish rankings. Respond in English unless the user explicitly requests another language.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions.

- known: generator and model versions, prompt version, task set, dataset commit, metric definitions, judge version, run environment, and cost records.
- missing: task selection criteria, held-out sets, decision thresholds, retry policy, human-review rubric, or leakage-check results needed for comparability.
- conflicting: task-set versions, dataset commits, metric definitions, cost bases, or judge versions from different sources.
- stale: expired leaderboards, old model versions, historical run results, or changed prompts and judge rules.
- out_of_scope: conclusions that require running generators, calling models, downloading data, executing generated tests, or making a procurement decision.
- assumptions: temporary assumptions used to form a limited review, each with a verification method.

## What to Do

1. Restate the compared objects, comparison goal, decision use, allowed actions, and conclusion boundary in one paragraph.
2. Build the benchmark inventory: task set, dataset, metrics, judge, environment, model and prompt versions, budget, and time window.
3. Verify that tasks and data are pinned, metrics are reproducible, cost accounting is complete, and leakage checks cover the benchmark.
4. Summarize generation quality, failure types, cost per valid test, and comparability deviations separately.
5. Return the `ATB-##` benchmark contract, comparability verdict, gaps, and minimum evidence; do not run, rank, or approve.

## Execution Rules

- Review only; do not run generators, call models, download datasets, or execute generated tests.
- Every score and cost conclusion binds to the task set, dataset, metrics, judge, and run records.
- Generated counts, raw pass rates, and single demos cannot establish quality alone; invalid tests, duplicates, and retries count.
- Mismatched task sets, datasets, metrics, or judges yield `INCOMPARABLE` or `PARTIAL`; never silently rank.
- When the input supplies no task set, dataset, metrics, or judge at all, the evaluation cannot be established: use `INCONCLUSIVE`; reserve `INCOMPARABLE` for supplied but mutually inconsistent pinned definitions.
- Compute cost per valid or accepted test and list retries, infrastructure, and human review separately.
- Missing leakage checks, unresolved training-data overlap, or benchmark-specific tuning downgrade the verdict with the impact stated.
- Without run, data-use, or publication authorization, output `NOT_RUN`, `UNAUTHORIZED`, and `Human`; never attempt a workaround.
- Do not paste real keys, tokens, personal data, or unmasked proprietary code.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Pinned tasks: task IDs, sources, versions or hashes, selection criteria, difficulty distribution, held-out set, and exclusion rules are fixed.
2. Dataset and oracle: dataset commit, fixtures, expected artifacts, judge version, acceptance thresholds, and tolerances match.
3. Metrics and denominators: validity, executability, oracle preservation, defect detection, coverage, mutation score, false positives, and flakiness have explicit definitions and denominators.
4. Generation quality: syntactically valid, compilable, runnable, meaningful assertions, target defects caught, no duplicates, no overfitting.
5. Cost: model calls, tokens, retries, infrastructure, and human review; compute cost per valid or accepted test.
6. Failure types: compile failure, run failure, wrong assertion, oracle drift, duplicate test, flaky test, and benchmark-specific tuning are counted separately.
7. Comparability: task set, dataset, environment, model version, prompt budget, judge, and time window match; deviations bound the conclusion.
8. Leakage and contamination: check task/training-data overlap, seen examples, memorization signals, and benchmark-specific tuning; downgrade when it cannot be excluded.
9. Verdict: all pinned with sufficient evidence → `COMPARABLE`; bounded deviation with defined impact → `PARTIAL`; mismatched critical definitions → `INCOMPARABLE`; insufficient evidence → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Compared objects, generator and model versions, prompt version, decision use, conclusion boundary
- Task set, dataset commit, metrics, judge, environment, budget, time window
- Generation quality, failure types, cost per valid test, human review
- Comparability deviation, leakage and contamination checks, unverified items
- Verdict, confidence, gaps, minimum additional evidence
- Human decisions and unauthorized actions

## Output

### 1. Scope and Understanding

State the compared objects, comparison goal, decision use, inclusions, exclusions, success criteria, and unauthorized actions.

### 2. Input Audit

List known, missing, conflicting, stale, out_of_scope, and assumptions with source, freshness, and evidence quality.

### 3. Benchmark Overview

Give task set, dataset, metrics, quality, cost, comparability, and leakage status per generator; overview first, then per-item contracts.

### ATB-## Findings Contract

Each entry includes at least:

- Evaluation ID (`ATB-##`)
- Compared object and generator version
- Task set and version or hash
- Dataset commit, fixtures, and oracle version
- Metric definitions, denominators, and decision thresholds
- Generation quality results and failure-type distribution
- Cost: calls, tokens, retries, infrastructure, human review, cost per valid test
- Comparability state: PINNED, PARTIAL, or UNPINNED with deviations
- Leakage checks: coverage, results, and risks that cannot be excluded
- Verdict: COMPARABLE, PARTIAL, INCOMPARABLE, or INCONCLUSIVE
- Confidence, gaps, and minimum additional evidence
- Conclusion boundary and what cannot be extrapolated

### 4. Evidence and Blockers

List evidence, data sources, version hashes, comparability deviations, leakage risks, unverified items, and reasons a comparison cannot be made; each gap carries the minimum additional evidence and no Human procurement or rollout decision is presumed.

### 5. Human Decisions

List only items needing Human confirmation, data-use approval, budget approval, vendor selection, risk acceptance, or scope adjustment.

Keep facts, evidence-backed inferences, candidate recommendations, and Human decisions visible.

## Quality Requirements

- Content must address AI test generation benchmarking, not a generic checklist with a replaced title.
- Tasks, datasets, metrics, and judge are pinned or the deviation boundary is explicit, and scores and costs are reproducible.
- Generated counts are not treated as quality, unit cost is per valid test, and retries and human review are included.
- Leakage risk, failure types, and incomparability reasons are not hidden or averaged away.
- A third party can reproduce the verdict from task → metric → denominator → cost → leakage.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Compare quality and cost on fixed tasks, data and judges; limit ranking claims when leakage or configuration differences exist.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
