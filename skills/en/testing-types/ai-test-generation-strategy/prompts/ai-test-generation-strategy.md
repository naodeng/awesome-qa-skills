# AI Test Generation Strategy Prompt

Before any case is generated, define an AI-assisted test generation strategy that is risk-driven, decidable, reviewable, cost-bounded, and has stopping conditions. Output the strategy and verdict only; generate no cases and execute nothing.

## Input

Start with an input audit that records known, missing, conflicting, stale, out_of_scope, and assumptions. Focus on requirement scope and version, risk inventory and grading, test budget, available generation levels, existing cases and assets, review roles, success criteria, and authorization boundaries.

## What to Do

1. Restate the goal, system scope, risk inventory, budget, success criteria, and unauthorized actions.
2. Build a risk-to-generation-level mapping and mark the verification levels missing for each high risk.
3. Define the oracle source, tolerance, and counterexample requirement for every generation batch.
4. Define diversity criteria, deduplication rules, the duplicate-rate ceiling, and the coverage-gap check.
5. Define human review points, sampling ratio, gate position, and reviewer roles.
6. Estimate generation, review, execution, and maintenance cost, with a budget ceiling and overrun handling.
7. Give decidable stopping conditions and the metrics that decide the next batch.
8. Return the `ATS-##` verdict, gaps, and smallest correction; generate nothing and execute nothing.

## Execution Rules

- Plan the strategy only; do not generate cases, write test code, call models, execute tests, or write to a repository.
- Every risk needs a generation level and priority; a missing mapping is `PARTIAL`, and a high risk left at a single low-coverage level is `UNSOUND`.
- A batch without an oracle source and tolerance is not decidable.
- A strategy without human review points, or whose review only looks at pass rate, cannot be `SOUND`.
- Cost must list generation, review, execution, and maintenance separately; "cost is acceptable" is not a cost estimate.
- Stopping conditions must be observable and re-checkable; "generated enough" is not a stopping condition.
- Never invent risk levels, coverage, defect counts, cost, or execution records; with insufficient evidence return `INCONCLUSIVE`.

## Domain Operations and Decisions

The following steps plan from supplied material only. They do not run the system under test and do not treat a strategy as execution evidence.

1. Scope and risk grading: impact, likelihood, detectability, compliance, and safety consequences, with P0/P1/P2/P3 or an equivalent scale.
2. Level selection: unit, API, contract, integration, UI, end-to-end, non-functional, exploratory; state the rationale and coverage boundary.
3. Oracle: independent specification, invariant, metamorphic relation, reference implementation, human judgment, with tolerance and counterexample requirements.
4. Diversity: equivalence classes, boundaries, state transitions, combinations, failure and exception paths, data shapes, roles and permissions; set a duplicate-rate ceiling.
5. Human review: review objects, sampling versus full review, gate position, reviewer roles, and rework handling.
6. Cost: generation, review, execution, maintenance, and opportunity cost; budget ceiling and overrun fallback.
7. Stopping conditions: risk coverage met, marginal gain below threshold, budget exhausted, duplicate rate exceeded, consecutive batches without new effective cases, an undecidable batch appearing.
8. Verdict: complete risk mapping, executable oracle and diversity, explicit review and cost, decidable stopping conditions → `SOUND`; fixable gaps → `PARTIAL`; high risk without a level, no oracle, or no review → `UNSOUND`; insufficient information → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Requirement scope, risk inventory and grading, test budget, success criteria
- Risk-to-generation-level/type mapping and coverage gaps
- Oracle source, tolerance, counterexample requirement
- Diversity criteria, deduplication rules, duplicate-rate ceiling
- Human review objects, sampling ratio, gate position, roles
- Generation, review, execution, and maintenance cost plus budget
- Stopping conditions, next-batch metrics, Human decisions

## Output

### 1. Goal and Scope

### 2. Input Audit

### 3. `ATS-##` AI Test Generation Strategy Finding Contract

Each entry includes at least: strategy ID, target risk and grade, generation level and type, volume and batch, oracle source and tolerance, diversity criteria, human review points, cost estimate, stopping condition, verdict, confidence, gaps, and smallest correction.

### 4. Cost, Stopping Conditions, and Review Gates

### 5. Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The strategy answers, under this budget and risk set, what to generate at which level, how to decide it, who reviews it, and when to stop.
- High risks are not hidden behind low-level or UI-only generation.
- Cost and stopping conditions are numbers or thresholds, not adjectives.
- A third party can re-check the verdict through risk, level, oracle, review, cost, and stopping conditions.
- The strategy is not cases, execution results, coverage evidence, or release approval.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Allocate generation scope and oracles by risk before setting budget and stop conditions; do not generate cases without rule sources.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
