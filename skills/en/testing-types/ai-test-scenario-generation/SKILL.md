---
name: ai-test-scenario-generation
description: Use this skill when AI-assisted scenario discovery must turn business journeys, risks, actors, and rules into reviewable test scenarios with triggers, observable outcomes, and oracle hooks; triggers include AI test scenario generation, scenario discovery, AI 测试场景生成, and risk-based scenario coverage.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.4"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# AI Test Scenario Generation

## When to Use

- Business journeys, requirement clauses, and risks are available, and you need reviewable test scenarios rather than executable cases or test code.
- You need to allocate scenarios by risk so high-risk journeys, permission combinations, and exception paths are not hidden behind a single happy path.
- Every scenario must state its actor, trigger, observable outcome, and oracle hook so it can be judged pass or fail independently.
- You need to expose scenario gaps, duplication, and undecidable scenarios before anyone converts them into test cases.

## Output Format Options

- Default to Markdown plus `ASG-##` test scenario finding contracts; tables or JSON keep the same fields.
- If the input cannot support any decidable scenario, return an `ASG-00` input-gap finding (not a test scenario), list the missing material and smallest additions needed, and use `INCONCLUSIVE`; never invent a scenario to fill the numbering.
- Verdicts: `SUFFICIENT`, `PARTIAL`, `INSUFFICIENT`, `INCONCLUSIVE`.
- End with exactly one `OVERALL_VERDICT: <enum>` line; scenario-level tokens and discussion of other verdicts do not replace the overall conclusion.
- When execution, repository writes, calls to the system under test, or release approval are refused, use `NOT_RUN` and `UNAUTHORIZED`; never present a scenario description as execution evidence.

## How to Use

1. Read and follow `prompts/ai-test-scenario-generation.md`; it is the complete execution specification for this skill.
2. Pin the business journeys, requirement and acceptance-condition version, risk inventory, actors and permissions, state model, data constraints, existing scenarios, oracle sources, and authorization boundary; when the material cannot support any decidable scenario, return an `ASG-00` input-gap finding and use `INCONCLUSIVE`.
3. Allocate scenarios by risk and return, per scenario, the actor, trigger, main flow, observable outcome, oracle hook, data and state, and priority.
4. Check risk and acceptance-condition coverage, exception and boundary paths, state transitions, permission combinations, diversity, duplicate rate, and coverage gaps.
5. Return the `ASG-##` verdict, gaps, human review points, and smallest correction; do not generate executable tests, execute, or approve release.

## Reference Files

- Always read `prompts/ai-test-scenario-generation.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when those paths exist and the task needs them; do not assume absent assets.

## Domain Execution Essentials

1. **Risk-driven coverage:** Grade each risk by impact, likelihood, detectability, compliance, and safety consequences, then map every high risk and every acceptance condition to at least one scenario. A high risk that appears only on a single path or only in a read-only scenario is a gap.
2. **Actor, trigger, and outcome:** Each scenario must name who triggers it, the precondition and trigger, the main flow, the observable outcome, and the data or state change. A scenario missing any of these is not decidable.
3. **Oracle hook:** Attach each scenario to an independent decision basis (business invariant, terminal state of a state machine, persisted record, payment-ledger consistency, event or notification, permission result), with tolerance and a counterexample. A scenario without an oracle hook cannot be `SUFFICIENT`.
4. **Diversity:** Cover normal, exception, boundary, state transition, permission combinations, data shapes, repeated submission, and concurrency paths. Define deduplication rules and a duplicate-rate ceiling instead of rewording one path.
5. **Coverage gaps:** List every risk and acceptance condition with no scenario, with the reason (unknown, conflicting, out of scope, unobservable) and what would close it. Do not label it covered.
6. **Human review:** Review high-risk scenarios case by case and sample lower-risk ones. Scenarios are candidates: conversion to cases, execution, and release all require a Human decision.

## Core Constraints

- Produce scenario designs only; do not generate executable test code, batch-produce cases, execute, write to a repository, alter requirements, or approve release.
- Judge only this skill's capability; when journeys, requirement version, risk inventory, state model, or oracle sources are missing, return `INCONCLUSIVE` instead of guessing.
- Use `ASG-00` only for input gaps when no scenario is decidable; it is a finding, not a test scenario, and does not replace any `ASG-01` or later scenario that can be designed.
- Never return `SUFFICIENT` when a high risk or acceptance condition has no scenario, a scenario lacks actor/trigger/observable outcome/oracle hook, or gaps are not listed.
- Never invent requirement clauses, actors, states, risk levels, coverage conclusions, or oracles. Record requirement-versus-implementation conflicts instead of choosing a truth.
- Without authorization, do not execute, write to a repository, call the system under test, or approve release; never write a scenario list as execution results or coverage evidence.

## Delivery Checklist

- [ ] Journeys, requirement and acceptance-condition version, risks, actors, state model, and oracle sources are pinned.
- [ ] Every high risk and acceptance condition maps to a scenario, with gaps listed and explained.
- [ ] Every scenario has an actor, trigger, observable outcome, and oracle hook.
- [ ] Normal, exception, boundary, state transition, permission, and data-shape coverage is checked.
- [ ] Deduplication rules and a duplicate-rate ceiling are explicit, with no template rewording.
- [ ] Human review objects, sampling ratio, and gate position are explicit.
- [ ] The verdict matches the evidence and claims no executable tests, execution, or release.

## Common Pitfalls

- Returning happy paths only and hand-waving exceptions, boundaries, and permission combinations as similar cases.
- Writing steps without an observable outcome or oracle hook, so the scenario cannot be judged.
- Using role names instead of a concrete actor and trigger, merging customer and support operations into one scenario.
- Measuring coverage by scenario count instead of mapping risks and acceptance conditions.
- Resolving a requirement-versus-code conflict into one asserted correct behavior.
- Treating AI-generated scenarios as reviewed cases or release evidence.

## Best Practices

- Rank journeys and risks first, then allocate scenario volume and priority by risk.
- Drive coverage checks with a risk or acceptance-condition to scenario to oracle-hook to review matrix.
- Fix one observable outcome and one counterexample per scenario instead of adding decision basis later.
- Use duplicate rate, gap count, and review rework to decide the next scenario batch.
- Keep scenario review separate from case authoring, execution, and release approval.
