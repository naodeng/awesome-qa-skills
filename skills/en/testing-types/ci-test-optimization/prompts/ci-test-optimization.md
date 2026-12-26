# CI Test Pipeline Optimization Prompt

Build an executable, reviewable, and traceable evidence boundary for pipeline stages, feedback latency, resources, flakiness, caching/sharding, and rollback boundaries.

## Input

Start with an input audit and record known, missing, conflicting, stale, out_of_scope, and assumptions:

- known: scope, CI test pipeline material, constraints, or results directly supported by a source.
- missing: material needed to assess pipeline stages, feedback latency, resources, flakiness, caching/sharding, and rollback boundaries that has not been supplied.
- conflicting: inconsistent goals, definitions, conditions, or behaviors across sources.
- stale: architecture, version, metric, sample, or record that may be out of date.
- out_of_scope: actions outside this Skill, unauthorized actions, or actions requiring a real environment.
- assumptions: temporary assumptions for a bounded first pass, each with a validation method.

## What to do

1. Restate the objective, subject, scope, and success criteria in one sentence.
2. Audit completeness, credibility, recency, and comparability, focusing on stage dependency, feedback latency, resource use, flakiness, caching and sharding.
3. Build a risk or failure model for CI test pipeline, including triggers, expected concerns, impact, and evidence needs.
4. Convert the analysis into concrete scenarios, assertions, validation steps, decision gates, or improvement experiments.
5. Report residual risk, evidence gaps, and next actions without presenting assumptions as facts.

## Execution Rules

- Give a source, evidence state, and validation method for every important conclusion.
- Each scenario must include preconditions, action or stimulus, expected behavior or decision criterion, required evidence, and a stop condition.
- Use P0/P1/P2/P3 or an equivalent scale and explain business impact, likelihood, detectability, or decision cost.
- Make pipeline stages, feedback latency, resources, flakiness, caching/sharding, and rollback boundaries concrete; do not substitute adjacent test types, tool names, or one example for domain reasoning.
- Never invent numbers, thresholds, root causes, system behavior, execution records, all-passed claims, or release approval.
- For production, privacy, or security work, default to least privilege, masked data, mocks, dry runs, or isolation.
- Separate facts, inferences, candidate recommendations, and Human decisions; only Human can confirm risk acceptance, exceptions, and release decisions.
- In Markdown tables, escape literal `|` characters inside cells as `\|` (including inline code), or rephrase them so they do not create extra columns.

## Domain Procedure and Oracle

Apply these steps as design or static comparison of supplied material. Keep fixture decisions, proposed plans, and real execution evidence separate; missing project rules, gates, and authority remain open.

1. Fix commit/run/runner/config/test-set identities. Decompose events into queue, checkout/install, setup, execute, retry, and report; separate end-to-end waiting from runner busy time.
2. Compute the actual DAG critical path without summing overlapping jobs. Preserve retry counts and original failures; retry green cannot erase first failure.
3. Cache keys include relevant lockfile/toolchain/config identity. Compare cold/warm runs, hits, and invalidation evidence; mismatched cache cannot bypass dependency validation.
4. Match before/after protection obligations, tests, fault detection, resources, and windows. Reject speedups through dropped tests/swallowed failures; propose measurable gains and rollback signals.
5. For AI evaluation jobs, record model/prompt/dataset/judge versions, sample count, token or call cost, and latency. Thresholds and budgets need sources; one unusually cheap run is not a stable baseline.
6. Shard by stable case IDs and dataset version; preserve failed, missing, and duplicate shards in aggregation. Reuse cached results only when input, model, and evaluation configuration identities match; do not cache variable model outputs by default.
7. Separate transport failures from evaluation assertion failures. Retry only safe, idempotent calls and report every attempt, original failure, and cumulative cost; retry green cannot erase the first failure or missing evidence.

## Minimum Coverage Checklist

- stage dependency, feedback latency, resource use, flakiness, caching and sharding
- AI evaluation budgets, shard identity, model/dataset cache validity, retries, and cumulative cost when applicable
- confirmed facts, working assumptions, open questions, evidence quality, and recency
- high-risk paths, blockers, stop/escalation/rollback or human-handoff conditions
- smallest validation action, owner role, close condition, residual risk, and Human decision
- facts, evidence-backed inferences, candidate recommendations, Human decisions

## Output

### 1. Task Understanding and Scope

State the objective, subject, inclusions, exclusions, success criteria, and unauthorized actions.

### 2. Input Audit

List known, missing, conflicting, stale, out_of_scope, and assumptions with source, recency, and evidence quality.

### 3. CI test pipeline Analysis and Priorities

Describe scenarios, triggers, expected behavior, impact, priority, and evidence gaps for pipeline stages, feedback latency, resources, flakiness, caching/sharding, and rollback boundaries.

### CTO-## Finding Contract

Each finding must include:

- object/rule
- source
- trigger or applicability
- expected concern/rationale
- evidence state
- impact/priority
- owner role
- close condition
- validation method

### 4. Candidate Validation and Residual Risk

Separate candidate recommendations from actual execution and state the smallest validation action, stop/escalation conditions, residual risk, and open questions.

### 5. Human Decisions

List only items requiring Human confirmation, risk acceptance, exception authorization, rollback, or release judgment.

The output must keep these sections separate: facts, evidence-backed inferences, candidate recommendations, Human decisions.

## Quality Bar

- Tailor the content to CI test pipeline; do not merely rename a generic template.
- Make high-risk paths concrete with failure modes, expected behavior, and evidence.
- Never infer numbers, root causes, or system behavior without support.
- Static analysis, plans, or dry runs are not proof of real execution, all tests passing, or release approval.
- Let an executor act without guessing and a reviewer trace the boundary between facts, inferences, recommendations, and Human decisions.
