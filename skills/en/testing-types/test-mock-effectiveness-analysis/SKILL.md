---
name: test-mock-effectiveness-analysis
description: Use this skill when test doubles must be evaluated for whether they hide real failures, covering mock fidelity, contract drift, over-mocking, behavior versus implementation, and failure detection before tests are trusted as evidence; triggers include test mock effectiveness analysis, mock fidelity review, 测试 Mock 有效性分析, and Mock 有效性评审.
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

# Test Mock Effectiveness Analysis

## When to Use

- You need to decide whether a mock, stub, spy, or fake faithfully stands in for the real dependency or hides real failures.
- The dependency contract, external service, or data shape changed and the mock must be checked for drift.
- Tests are green but you suspect the double always succeeds or assertions only check interactions.
- You need to separate "the mock is fully configured" from "the test fails when the real dependency fails".

## Output Format Options

- Default to Markdown plus `TME-##` test mock effectiveness finding contracts; tables or JSON keep the same fields.
- Verdicts: `EFFECTIVE`, `PARTIAL`, `INEFFECTIVE`, `INCONCLUSIVE`.
- Use `NOT_RUN` when refusing requests to edit mocks, change production code, call real external services, or approve a release; never fabricate a verdict.

## How to Use

1. Read and follow `prompts/test-mock-effectiveness-analysis.md`.
2. Fix the system under test, real dependency contract, mock inventory and configuration, assertion types, run evidence, and versions.
3. Build a mock → real dependency behavior → contract surface → assertion → failure detectability → evidence map.
4. Check fidelity, contract drift, over-mocking, behavior-versus-implementation assertions, and failure detectability.
5. Return the `TME-##` verdict, evidence, blind spots, and minimum corrections; do not edit mocks or code or call real external services.
6. Analyze mock effectiveness only; do not replace test-case design review, coupling review, or defect localization.

## Reference Files

- Always read `prompts/test-mock-effectiveness-analysis.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.

## Domain Execution Essentials

1. **Fidelity:** whether the mock covers the real dependency contract surface: return shapes, error codes and exceptions, timeouts and retries, nulls and boundaries, state changes and side effects; a happy-path-only double has limited fidelity.
2. **Contract drift:** whether the mock follows real API, schema, field, enum, error-semantics, or version changes; mark uncertainty when the real contract or version is missing.
3. **Over-mocking:** mocking own code or internal modules, moving integration boundaries into tests, or making databases and message brokers never fail; over-mocking hides wiring and configuration errors.
4. **Behavior versus implementation:** whether assertions land on observable results (return values, state, side effects, error contract) instead of call counts, order, or internal arguments; implementation assertions constrain refactors and do not prove behavior.
5. **Failure detectability:** whether the test fails when the real dependency returns errors, times out, duplicates, or returns dirty data; a double that always succeeds, uncovered error branches, or assertions weaker than the failure surface are risks.
6. **Verdict:** the double sits at a real boundary, the contract surface is covered, failures are detectable, and evidence exists → `EFFECTIVE`; fixable blind spots such as uncovered error branches or timeouts → `PARTIAL`; the double always succeeds, own code is mocked, or implementation assertions hide real failures → `INEFFECTIVE`; missing mock configuration, contract, or assertion information → `INCONCLUSIVE`.
7. **No overreach:** do not edit mocks or tests, change production code, call real external services, or approve a release.

## Core Constraints

- Read-only analysis only; do not edit mocks, tests, or production code, and do not call real external services.
- Never invent mock configuration, real contracts, fault-injection results, or run records.
- A double that always succeeds and cannot fail the test is not `EFFECTIVE`.
- Using a mock is not a defect by itself; the defect is a double that drifts from the real contract or hides real failures.
- When mock configuration, contract, or assertions are missing, return `INCONCLUSIVE`; never default to `EFFECTIVE`.
- When refusing overreach, output `NOT_RUN` and keep the contract and Human boundary.

## Delivery Checklist

- [ ] System under test, real dependency contract, mock inventory, and assertion types are fixed.
- [ ] Every mock has a contract surface → assertion → failure detectability map with evidence.
- [ ] Contract drift, over-mocking, implementation assertions, and always-succeeding doubles are checked.
- [ ] The verdict matches evidence, and `INEFFECTIVE` names the specific hidden failure path.
- [ ] No files were edited and no real call was made, and the `NOT_RUN` Human boundary is clear.

## Common Pitfalls

- Treating a passing test as proof that the mock is effective.
- Checking only the mock return type and ignoring errors, timeouts, retries, and nulls.
- Mocking internal classes or own modules and believing integration was verified.
- Asserting call counts or order instead of observable results.
- Not checking mock-contract sync after a dependency upgrade.

## Best Practices

- Walk a contract surface → mock behavior → assertion → fault injection → evidence matrix.
- For every critical mock, design a real-dependency-failure scenario and check that the test fails.
- Keep doubles at real external boundaries and assert results and side effects first.
- Turn blind spots into minimum corrections and route the decision to the test owner.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/test-mock-effectiveness-analysis.md](prompts/test-mock-effectiveness-analysis.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
