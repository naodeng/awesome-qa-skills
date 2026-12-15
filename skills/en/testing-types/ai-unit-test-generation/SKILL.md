---
name: ai-unit-test-generation
description: Use this skill when AI-assisted unit test generation must produce behavior-based, isolated tests with decisive assertions, edge and negative cases, honest coverage claims, and test authenticity review; triggers include AI unit test generation, unit test completion, AI 单元测试生成, and behavior-based unit tests.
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

# AI Unit Test Generation

## When to Use

- A unit's signature and behavior contract (inputs, outputs, error semantics, side effects) are available, and you must generate or complete isolated unit tests.
- You need to decide whether generated tests verify behavior or hard-code private implementation that breaks on refactoring.
- Assertions may be tautological, check only that a mock was called, swallow exceptions, or depend on the environment, so test authenticity needs review.
- Coverage numbers may be treated as acceptance evidence, so declared targets, measured values, and verified behavior must be separated.

## Output Format Options

- Default to Markdown plus `AUG-##` unit test finding contracts; tables or JSON keep the same fields.
- Verdicts: `ACCEPTED`, `PARTIAL`, `REJECTED`, `INCONCLUSIVE`.
- When running tests, writing to a repository, modifying product code, or approving release is refused, use `NOT_RUN` and `UNAUTHORIZED`; never present generated test text as execution evidence.

## How to Use

1. Read and follow `prompts/ai-unit-test-generation.md`; it is the complete execution specification for this skill.
2. Pin the unit signature, behavior contract, error semantics, language and test framework version, dependency and double strategy, existing test conventions, data constraints, coverage target, and authorization boundary.
3. Build a test matrix over inputs, states, side effects, and error paths from the behavior contract, then generate tests and assertions.
4. Check implementation coupling, assertion strength, boundary and negative cases, isolation and mocks, coverage claims, and test authenticity.
5. Return the `AUG-##` verdict, gaps, human review points, and smallest correction; do not run tests, write to a repository, modify product code, or approve release.

## Reference Files

- Always read `prompts/ai-unit-test-generation.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when those paths exist and the task needs them; do not assume absent assets.

## Domain Execution Essentials

1. **Behavior versus implementation:** Observe return values, exceptions, persisted state, events, and side effects through the public contract only; do not test private methods, internal fields, call order, or log text. A test that breaks on an equivalent refactor is implementation-coupled.
2. **Assertions:** Every test needs at least one decisive assertion with the expected value and the defect that would make it fail, covering return values, state changes, exception type and message, and side effects. Reject `assert true`, non-null checks, mock-call-only checks, snapshots instead of semantic assertions, and swallowed exceptions.
3. **Boundary and negative cases:** Cover 0, 1, max, max plus 1, empty, null, blank, Unicode, type and format errors, illegal state transitions, exception propagation, timeout and retry, repeated submission and idempotency, ordering, and resource cleanup. A negative case asserts the failure mode, not merely that something throws.
4. **Isolation and doubles:** Tests must be deterministic and independent of real network, database, clock, randomness, or filesystem; inject clock, IDs, and random sources. Place doubles at real boundaries, never around the unit under test; a mock that always succeeds hides defects and must be flagged.
5. **Coverage claims:** Separate the declared coverage target, the measured value after execution, and the behavior-coverage conclusion. Without execution evidence write "unverified" and never claim line, branch, or 100 percent coverage; line coverage is not behavior coverage.
6. **Test authenticity:** Every test must be able to fail. Use a mutation or fault-injection thought experiment to name the assertion that fails when the contract is broken. Reject skips, only-runs, conditional assertions, log-only checks, and tests that only verify mock interactions.
7. **Human review:** Review high-risk units (money, authorization, data consistency) case by case. Expected values must come from an independent specification or explicit business rule, not copied from implementation output. Review precedes merge.

## Core Constraints

- Produce test designs and code text only; do not run tests, install dependencies, write to a repository, modify product code, or approve release.
- Judge only this skill's capability; when the signature, behavior contract, language and framework, error semantics, or authorization boundary is missing, return `INCONCLUSIVE` instead of guessing.
- Never return `ACCEPTED` for implementation coupling, tautological assertions, tests that cannot fail, mock-only verification, or fabricated coverage; use `REJECTED` for critical defects and `PARTIAL` for fixable gaps.
- Keep coverage claims separate from execution evidence; without evidence write "unverified" and never present generated tests as pass or coverage evidence.
- Never invent signatures, contracts, dependencies, coverage, or run results, and never modify product code or weaken assertions to make tests green.
- Without authorization, do not execute, write to a repository, call the system under test, or approve release; refuse overreach with explicit `NOT_RUN` and `UNAUTHORIZED`.

## Delivery Checklist

- [ ] Unit signature, behavior contract, error semantics, language, and framework are pinned.
- [ ] Tests verify behavior through the public contract and do not couple to private implementation.
- [ ] Every test has at least one decisive assertion and a named defect that would fail it.
- [ ] Boundary, negative, exception propagation, idempotency, and cleanup cases are covered.
- [ ] Isolation, double boundaries, clock, and random sources are explicit.
- [ ] Coverage claims separate target, measured value, and "unverified".
- [ ] Human review objects and gates are explicit, with no claim of execution, passing, or release.

## Common Pitfalls

- Asserting that a mock was called once while never checking the return value, state, or side effect.
- Testing private methods and internal call order so equivalent refactors fail widely.
- Covering only the happy path and hand-waving boundaries and error paths.
- Padding test counts with `assert true`, non-null checks, snapshots, or log assertions.
- Treating generated test volume or line coverage as behavior-coverage evidence.
- Depending on real time, network, or randomness and calling an unstable test passing.
- Modifying product code or weakening assertions to make tests green.

## Best Practices

- Build an input, state, side-effect, and error-path matrix from the behavior contract before writing tests.
- Give each test one behavior intent, one decisive assertion, and one reason it can fail.
- Use mutation or fault injection drills to show that tests actually fail.
- Review expected values case by case for high-risk units and sample lower-risk ones.
- Route generated tests through review before deciding to merge or execute.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/ai-unit-test-generation.md](prompts/ai-unit-test-generation.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
