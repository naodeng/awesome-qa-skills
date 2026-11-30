---
name: test-oracle-design
description: Use this skill when a test obligation or behavior needs an independent, observable decision basis and expected postconditions; triggers include test oracle design, 测试预言设计, and oracle independence review.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.0"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# Test Oracle Design

## When to Use

- A test obligation or behavior exists but there is no independent basis for deciding pass or fail.
- Existing assertions check only a status code, page message, or log line and miss wrong business outcomes.
- You need observable postconditions for money, permissions, idempotency, concurrency, state transitions, or non-deterministic behavior.
- You are reviewing an oracle for circular dependency, weak assertions, wrong tolerance, or unobservable results.

## Output Format Options

- Default to Markdown organized by obligation, oracle type, independence, blind spots, and validation method.
- When the user requests tables, CSV, JSON, or ticket fields, preserve the same `TOR-##` fields, sources, and evidence states.
- Before machine consumption, confirm the schema, enums, tolerance units, and evidence-reference format.

## How to Use

1. Read and follow `prompts/test-oracle-design.md`, including its input audit, type selection, and output order.
2. Fix the obligation, behavior boundary, state model, and observable surface; separate facts, inferences, and pending rules.
3. Choose an oracle type per obligation and state the independent basis. Never compute the expected value with the implementation under test.
4. Define postconditions, observation points, expected values or invariants, tolerance, and time windows, and list blind spots and misjudgment risks.
5. Deliver `TOR-##` contracts and the smallest validation method. Do not execute tests, write assertion code, or claim a pass.

## Reference Files

- Always read `prompts/test-oracle-design.md`; it is the complete execution specification for this skill.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Load `references/`, `examples/`, `scripts/`, or `output-formats.md` only when those directories exist and the task needs them.

## Domain Execution Essentials

1. **Independence first:** The decision basis must be independent of the implementation under test. Computing the expected value with the same function, service, or code path is a circular dependency that must be flagged and replaced.
2. **Observable postconditions:** Define at least one business result, state change, persisted result, external message, or side effect. HTTP 200 or a UI success toast alone is not a valid oracle.
3. **Type fit:** State whether the oracle is specified, derived, invariant-based, metamorphic, reference-model, or statistical, with the reason and applicability boundary.
4. **Uncertainty and tolerance:** Define tolerance, windows, and retry semantics for time, concurrency, randomness, external dependencies, and floating point; tolerance must not hide business errors.
5. **Counterexample check:** Design at least one counterexample that a wrong implementation would pass, such as HTTP 200 with a wrong balance. If the oracle cannot fail it, the oracle is ineffective.

## Core Constraints

- Design decision bases only; do not execute tests, modify the system under test, generate assertion code, or approve release.
- Never invent business rules, fields, states, thresholds, expected values, tolerances, or historical results.
- Using the implementation under test, copying its logic, or reusing its data source must be labeled a circular dependency, not an independent oracle.
- When evidence is insufficient, use `UNKNOWN`, pending confirmation, `NOT_RUN`, or `NOT_SCORED` and give the smallest validation action.
- For production, privacy, or security work, use least privilege, masked data, mocks, or isolation.

## Delivery Checklist

- [ ] Every obligation has an oracle type, independent basis, and observable postcondition.
- [ ] Circular dependency, weak assertions, wrong tolerance, and unobservable results are checked.
- [ ] At least one counterexample separates correct from incorrect behavior.
- [ ] Tolerance, time windows, non-determinism sources, and blind spots are explicit.
- [ ] Oracle design is not presented as execution results, all-passed, or release approval.

## Common Pitfalls

- Asserting only HTTP 200, a redirect, or a log keyword.
- Computing the expected value with the function or service under test.
- Treating "no exception" as business correctness.
- Hiding real failures behind loose tolerance or retries.
- Checking only the final output and ignoring state, side effects, and compensation.

## Best Practices

- Start from the wrong outcome that would cause business loss and work backward to what must be observed.
- For every oracle, state which wrong behavior must make it fail, and keep the counterexample.
- Let another engineer reproduce the independence check and implement assertions from the `TOR-##` contract alone.
