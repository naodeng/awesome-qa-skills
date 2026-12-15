# Agent Reproducibility Evaluation Prompt

Assess whether an agent run can be reproduced under stated conditions; do not execute, rerun, or edit inputs.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the reproduction goal and use, run identity (run_id, model version, Prompt version, tool version, code commit), seed and sampling parameters, environment (image/dependencies/configuration), input set and version, repeat count and observation method, output equivalence criteria, and available logs, artifacts, and observations.

## What to Do

1. Restate the reproduction goal, allowed conditions, use boundary, and evidence sources.
2. Build a run-identity inventory and check whether each item is pinned, attributable, and replayable.
3. Check inputs, environment, seed/sampling, repeat count, and independence; flag unpinned conditions.
4. Compare repeated outputs/behavior against the pre-declared equivalence criteria; record variance and non-determinism sources.
5. Return the `ARE-##` verdict, evidence, variance, gaps, and minimum reproduction steps; do not execute, rerun, or edit inputs.

## Execution Rules

- Evaluate reproducibility only; do not execute, rerun the agent, edit inputs/configuration/logs, or approve release.
- Without run identity (model/Prompt/tool versions, seed, environment, inputs) or repeat evidence, `REPRODUCIBLE` does not hold; the ceiling is `INCONCLUSIVE`.
- Output equivalence criteria must be declared before results; any post-hoc change must be explicit and lower confidence.
- Variance needs repeat counts and quantitative metrics; never substitute one run or intuition.
- When refusing execution/rerun/release overreach, output `NOT_RUN` and keep the Human decision boundary; keep the `ARE-##` contract.
- Never invent run identity, seeds, repeat counts, variance, outputs, or equivalence results; mask sensitive data.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Run identity: run_id, task, model/Prompt/tool versions, commit, seed, sampling parameters, time window, collection source.
2. Environment pinning: image/dependency versions, configuration, permissions, external services, caching; unpinned items are variance sources.
3. Input pinning: input set, version, order, preprocessing; changed inputs are not a reproduction.
4. Repeat design: repeat count, independence, per-run seed, observation method, and whether retries change conditions.
5. Output equivalence: exact match, field-level, semantic equivalence, tolerance band, distribution metric; declare before use.
6. Variance: task-defined metrics with mean/distribution/dispersion/volatility; separate explainable variance from non-reproducible failure.
7. Non-determinism: model sampling, temperature/randomness, time, concurrency, external dependencies, tool-version drift, caching.
8. Verdict: pinned identity, sufficient repeats, variance within tolerance, outputs equivalent → `REPRODUCIBLE`; some conditions recoverable or local fluctuation but overall reproducible → `PARTIAL`; pinned conditions with repeats showing beyond-tolerance divergence → `NON_REPRODUCIBLE`; insufficient identity/repeat/equivalence evidence → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Reproduction goal, allowed conditions, use boundary, evidence sources
- Run identity: model/Prompt/tool versions, seed, environment, inputs, commit
- Repeat count, independence, observation and storage
- Output equivalence criteria (declared first), variance metrics and tolerance
- Non-determinism sources, non-reproducible evidence, gaps, minimum reproduction steps
- Verdict, confidence, `NOT_RUN`, and Human boundary

## Output

### 1. Goal and Scope

### 2. Input Audit

### 3. `ARE-##` Reproducibility Finding Contract

Each entry includes at least: finding ID, run identity, pinned conditions, repeats and seed, environment and inputs, output equivalence criteria, variance, non-determinism sources, verdict, confidence, gaps, and minimum reproduction steps.

### 4. Variance and Non-reproducible Evidence

### 5. Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The evaluation answers "can this run be reproduced under the stated conditions".
- Reproducibility is not task success, trajectory trust, or authorization to execute.
- Missing run identity, insufficient repeats, undeclared or post-hoc equivalence criteria are explicit.
- Conclusions are re-checkable by a third party from the same condition list and equivalence criteria.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Check model, prompt, tool versions and randomness settings; report reproducibility limits when conditions are not pinned.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
