---
name: test-implementation-coupling-review
description: Use this skill when a test suite must be reviewed for coupling to private internals, mocks, and implementation details, covering brittle assertions, refactor sensitivity, and behavior-versus-structure before tests are trusted as behavior evidence; triggers include test implementation coupling review, brittle test review, 测试实现耦合评审, and 测试脆弱性评审.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.1"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# Test Implementation Coupling Review

## When to Use

- You need to decide whether tests are bound to private internals, internal call order, mock interactions, or data structures rather than observable behavior and contracts.
- You need to assess whether tests should still pass after a behavior-preserving refactor and to expose refactor-sensitive tests and false failures.
- You need to review whether mocks or stubs are overused, verify interactions instead of results, or hide real errors.
- You need to separate "this test failed because behavior changed" from "this test failed only because the implementation changed".
- You need a decoupled, partial, coupled, or inconclusive verdict before a merge, refactor, or dependency upgrade.

## Output Format Options

- Default to Markdown plus `TIC-##` test implementation coupling review finding contracts; tables or JSON keep the same fields.
- Verdicts: `DECOUPLED`, `PARTIAL`, `COUPLED`, `INCONCLUSIVE`.
- Use `NOT_RUN` when refusing requests to edit tests or production code, execute refactors, or approve a merge or release; never fabricate a verdict.

## How to Use

1. Read and follow `prompts/test-implementation-coupling-review.md`.
2. Fix the review scope, test inventory, contract under test, allowed implementation changes, mock strategy, and available evidence.
3. Build an assertion or dependency → depended-on element → contract or internal → equivalent-refactor expectation → evidence map.
4. Check internal symbols, private methods, call order or counts, mock interactions, brittle assertions, implementation-detail snapshots, timing, and selectors.
5. Return the `TIC-##` verdict, evidence, coupling points, refactor risk, and minimum decoupling advice; do not edit tests or code or approve a merge.
6. Review coupling only; do not replace defect localization, assertion-effectiveness, or mock-effectiveness analysis.

## Reference Files

- Always read `prompts/test-implementation-coupling-review.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when they exist and the task needs them; do not assume missing resources are available.

## Domain Execution Essentials

1. **Contract surface:** public API or protocol, business rules, observable output, state and side effects, error contract; depending on these is not coupling.
2. **Internal surface:** private methods or fields, internal classes and module layout, call order and counts, SQL or query shape, log text, cache keys, DOM structure and style classes, framework internals; depending on these is a coupling candidate.
3. **Mock coupling:** verifying interaction counts or order, mock returns derived from the implementation, mocks covering real integration boundaries, stubs that always succeed, mocks sharing implementation logic.
4. **Brittle assertions:** whole-page or whole-object snapshots, exact strings or times or IDs, overly narrow selectors, sleeps, overly strict exception types and messages, exact float equality.
5. **Refactor sensitivity:** whether behavior-preserving renaming, extraction, moving, algorithm replacement, batch merging, or dependency upgrades break tests; prefer refactor evidence, otherwise infer from the dependency structure and state confidence.
6. **Behavior versus structure:** whether assertions express user- or caller-observable results; whether test names and assertions describe behavior rather than implementation steps.
7. **Verdict:** assertions and dependencies stay on the contract and equivalent refactors keep tests passing → `DECOUPLED`; mostly behavior-based with a few fixable internal dependencies → `PARTIAL`; tests depend on private implementation, internal structure, or mock interactions and equivalent refactors break them → `COUPLED`; missing tests, contract, or implementation information → `INCONCLUSIVE`.
8. **No overreach:** do not edit tests, refactor production, execute tests, or approve merges or releases.

## Core Constraints

- Review only; do not edit tests or production code, execute refactors or tests, or approve a merge or release.
- Never invent test code, dependencies, refactor results, or run evidence.
- A test that a behavior-equivalent refactor breaks cannot be `DECOUPLED`.
- Naming alone does not prove coupling; require assertions, mock configuration, dependency references, or run evidence.
- When tests, contract, or implementation information is missing, return `INCONCLUSIVE`; never default to `DECOUPLED`.
- When refusing overreach, output `NOT_RUN` and keep the contract and Human boundary.

## Delivery Checklist

- [ ] Review scope, test inventory, contract under test, allowed changes, and mock strategy are fixed.
- [ ] Every assertion or dependency is classified as contract or internal with evidence.
- [ ] Mock interactions, brittle assertions, implementation-detail snapshots, and refactor sensitivity are checked.
- [ ] The verdict matches evidence, and `COUPLED` names the concrete coupling points and false-failure paths.
- [ ] No code was edited and no refactor was executed, and the `NOT_RUN` Human boundary is clear.

## Common Pitfalls

- Treating an all-green suite as decoupled.
- Treating mock use itself as coupling and ignoring whether the mock sits at a real boundary.
- Reading assertions while ignoring dependencies on internal symbols, call order, and data.
- Treating "tests need edits after a refactor" as normal maintenance instead of a coupling signal.
- Freezing implementation details with exact snapshots or log-text assertions.

## Best Practices

- Classify each item with an assertion or dependency → depended-on element → contract or internal → refactor impact → evidence matrix.
- For high-risk tests, name a behavior-equivalent refactor scenario and check the false-failure path.
- Keep mocks only at real external boundaries and assert results and side effects first.
- Turn coupling points into minimum decoupling advice and route the decision to the test owner.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/test-implementation-coupling-review.md](prompts/test-implementation-coupling-review.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
