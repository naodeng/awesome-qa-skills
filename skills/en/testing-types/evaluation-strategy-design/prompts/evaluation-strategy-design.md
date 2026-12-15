# Evaluation Strategy Design Prompt

Design a risk-layered, budget-feasible, stoppable, and reviewable evaluation strategy; do not run evaluation, edit the target, or approve release.

## Input

Start with an input audit recording known, missing, conflicting, stale, out_of_scope, and assumptions:

- known: task risk and failure cost, evaluation goal and success criteria, budget (time/cost/samples), existing baseline and version, environment and authorization, available deterministic checks, model evaluation capability, and human review capacity.
- missing: risk tier, goal, budget, baseline, thresholds, sample size, authorization scope, or stop conditions.
- conflicting: goal versus budget, baseline versus current environment, or risk tier versus evidence strength.
- stale: expired baseline, old metric definitions, or evaluation records that do not match the current commit/model/prompt.
- out_of_scope: running evaluation, editing the target, accessing production data, accepting risk, or approving release.
- assumptions: assumptions used to produce a bounded strategy, each with a verification method.

## What to Do

1. Restate in one sentence the evaluation goal, task risk, failure cost, budget, and baseline version.
2. Identify high-risk surfaces (permissions, deletion, release, money, privacy, external writes) and low-risk surfaces (summaries, rewrites, suggestions, classification hints).
3. Select evidence types per risk layer with rationale: deterministic assertions, model evaluation, human review.
4. Define thresholds, sample size and sampling method, stop conditions, escalation conditions, owners, and deliverables.
5. Return the `EVS-##` contract, gaps, and minimum corrections; do not run evaluation or approve release.

## Execution Rules

- High-risk permission operations need deterministic assertions or reviewable objective evidence; subjective scoring cannot be the only gate, and a subjective-only strategy is `UNSOUND`.
- Low-risk summaries may sample human review, but the sampling frame, ratio, reviewer qualification, and full-review trigger must be explicit.
- Model evaluation must state the rubric, calibration source, error cost, and abstention rule; an uncalibrated judge cannot gate high-risk work.
- Never invent a missing budget or baseline; mark `INCONCLUSIVE` or give a degraded plan with residual risk.
- Design only; do not run evaluation, edit the target, or approve release or risk acceptance.
- Keep facts, assumptions, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Risk tiers: rank by impact (data, permissions, money, compliance, security) and reversibility; irreversible high risk comes first.
2. Goal mapping: map each evaluation goal to evidence types, thresholds, and stop conditions.
3. Layering: deterministic assertion layer, model evaluation layer, and human review layer; state order, dependencies, and parallel independence.
4. Budget: time, cost, and sample caps; degraded plan, retained items, and residual risk when the budget is short.
5. Baseline: version, metric definitions, environment, and dataset split; without a baseline, declare it and bound conclusions.
6. Stop and escalation: stop on high-risk failure, quality stop, budget stop, and the Human escalation path.
7. Verdict:
   - Complete layers, evidence strength matching risk, feasible budget, reviewable baseline, explicit stop conditions → `SOUND`.
   - Fixable gaps (for example sampling ratio, threshold, or owner undefined) that do not weaken high-risk gates → `PARTIAL`.
   - Subjective-only scoring for high-risk permission operations, missing deterministic evidence, missing stop conditions, infeasible budget, or overreach → `UNSOUND`.
   - Missing task risk, evaluation goal, budget, or baseline, so soundness cannot be judged → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Task risk, failure cost, evaluation goal, and success criteria
- Budget (time/cost/samples) and execution constraints
- Baseline and version, metric definitions, environment, and split
- Evidence layers: deterministic assertions, model evaluation, human review
- Deterministic evidence and rejection rule for high-risk permission operations
- Thresholds, sampling method, stop conditions, escalation path, owner, and deliverables
- Verdict, confidence, gaps, limitations, and minimum corrections

## Output

### 1. Goal and Risk

State the evaluation goal, task risk tier, failure cost, budget cap, and baseline version; list unauthorized actions.

### 2. Input Audit

List known, missing, conflicting, stale, out_of_scope, and assumptions with source, freshness, and evidence quality.

### EVS-## Findings Contract

Each evaluation strategy must include:

- Strategy ID (`EVS-##`)
- Evaluation goal and success criteria
- Task risk tier and failure cost
- Evidence layers: deterministic assertions / model evaluation / human review, with applicability conditions
- Thresholds, sample size, sampling method, and reviewer
- Budget cap and degraded plan when the budget is short
- Baseline and version, metric definitions
- Stop conditions and escalation path
- Verdict (`SOUND` / `PARTIAL` / `UNSOUND` / `INCONCLUSIVE`) and confidence
- Gaps, limitations, and minimum corrections

### 3. Layers and Stop Conditions

List evidence, thresholds, sample sizes, and stop conditions per risk layer; state layer dependencies and parallel independence.

### 4. Risk and Rollback

List subjective-score reliance, budget shortfall, baseline absence, data or privacy risk, and rollback options.

### 5. Human Decisions

Keep facts, assumptions, verdicts, and pending decisions visible; release approval and risk acceptance belong to a Human.

## Quality Requirements

- The strategy answers "what evidence, how much, when to stop, and who decides".
- High-risk permission operations do not use subjective scoring as the only gate.
- Low-risk sampling has an executable ratio and a full-review trigger.
- Evaluation results, baselines, and budgets are never invented; the strategy does not replace execution or release approval.
- A third party can reproduce the conclusion through risk → evidence → threshold → stop condition.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Choose deterministic checks, model review or human review by failure impact and budget; list uncovered risks and stop conditions.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
