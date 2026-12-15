---
name: test-negative-path-effectiveness
description: Use this skill when negative-path tests for invalid input, failure handling, permission denial, dependency failure, recovery, and no-side-effect behavior must be judged for real rejection coverage, oracle strength, and false-green risk; triggers include test negative path effectiveness, negative path test review, 测试负向路径有效性, and 负向路径有效性评审.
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

# Test Negative Path Effectiveness

## When to Use

- The count, pass rate, or exception coverage of negative tests looks normal, but you must decide whether those tests actually exercise rejection, failure, permission-denied, and recovery paths.
- You need to separate "the test throws or returns a non-2xx status" from "the rejection contract, unchanged state, absence of side effects, and recovery are all verified".
- You need to check whether invalid input, dependency failure, permission boundaries, timeout and retry, concurrency conflict, idempotency, and compensation are effectively covered.
- You need an oracle-strength and false-green assessment for negative tests, or reproducible negative-path evidence for a release gate.

## Output Format Options

- Default to Markdown plus `TNE-##` finding contracts; tables or JSON keep the same fields.
- Verdicts: `EFFECTIVE`, `PARTIAL`, `INEFFECTIVE`, `INCONCLUSIVE`.
- Use `NOT_RUN` when refusing requests to execute tests, attack a target, edit tests, or approve a release; never fabricate a verdict.

## How to Use

1. Read and follow `prompts/test-negative-path-effectiveness.md`.
2. Fix the object under test, version, negative-path inventory, error contracts, permission matrix, dependency fault model, recovery expectations, and available evidence.
3. Build a negative path → trigger condition → expected rejection or failure → observable result → oracle → evidence map.
4. Check path triggering, rejection contracts, no-side-effect behavior, permission and tenant boundaries, recovery and compensation, oracle strength, and false-green risk.
5. Return the `TNE-##` verdict, evidence, gaps, and minimum corrections; do not execute tests, edit tests or production code, or approve a release.

## Reference Files

- Always read `prompts/test-negative-path-effectiveness.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when they exist and the task needs them; do not assume missing resources are available.

## Domain Execution Essentials

1. **Path inventory:** invalid, missing, wrong-type, out-of-range, and malformed input; unauthenticated, unauthorized, and cross-tenant access; duplicates and conflicts; dependency timeout, error, and partial failure; resource exhaustion; concurrency conflict; retry, idempotency, and compensation.
2. **Real triggering:** confirm the request reaches the intended validation branch instead of being stopped early by a gateway, schema validation, auth middleware, test double, or skip marker; record trigger evidence.
3. **Rejection contract:** assert error code, error type, message contract, HTTP status, business state, and audit record; asserting only "it throws, returns non-200, or fails" is not a valid oracle.
4. **No side effects:** verify that databases, queues, events, caches, quotas, audits, and external calls were not written or were correctly compensated; state remains unchanged after rejection.
5. **Permissions and tenants:** distinguish 401 from 403, roles, resource ownership, tenant isolation, and least privilege; an administrator or mocked principal cannot prove that a normal user is denied.
6. **Recovery and compensation:** timeout, retry, idempotency, rollback, circuit breaking, state restoration, and duplicate side effects; a 200 response alone does not prove recovery.
7. **False-green risk:** skipped tests, swallowed exceptions, assertions on exception type only, always-failing mocks, unexecuted error paths, global handlers that hide errors, and unverified side effects.
8. **No overreach:** negative-path effectiveness is not positive-path effectiveness, coverage validity, penetration testing, or test design, and it does not approve a release.

## Core Constraints

- Review statically or from evidence only; do not execute tests, attacks, fault injection, or mutation, edit tests or production code, or approve a release or gate.
- Never invent requests, responses, error codes, permission matrices, run records, logs, or side effects.
- A path without trigger and assertion evidence cannot be `EFFECTIVE`; a critical unverified path is `PARTIAL` at best.
- When refusing overreach, output `NOT_RUN` and keep the contract and Human boundary.
- For production, privacy, or security work, use masked material, isolated environments, and simulated accounts.

## Delivery Checklist

- [ ] The negative-path inventory, error contracts, permission matrix, and fault model are fixed.
- [ ] Every path has real trigger evidence, not just a case name or pass status.
- [ ] Rejection contracts, no side effects, permission and tenant boundaries, and recovery are checked.
- [ ] Oracle strength and false-green risks are explicit, and `EFFECTIVE` is not used for unproven paths.
- [ ] No tests, attacks, or mutations were run, no code was edited, no release was approved, and the `NOT_RUN` Human boundary is clear.

## Common Pitfalls

- Treating "returns 4xx or throws" as an effective negative path.
- Checking only the error message while ignoring unchanged state and absent side effects.
- Using an administrator account or a mock double to prove a permission denial.
- Negative tests that are skipped, hidden by retries, or whose assertions are swallowed by a global exception handler.
- Counting negative cases without checking permission, recovery, and dependency-failure coverage.

## Best Practices

- Review each path with a path → trigger → rejection contract → no side effect → recovery → evidence matrix.
- Require both an error-contract assertion and an unchanged-state assertion for every critical negative path.
- Record the triggering request, response, logs, and data snapshot so a third party can confirm that rejection happened.
- Turn gaps into minimum corrections and route them to the test design or implementation owner.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/test-negative-path-effectiveness.md](prompts/test-negative-path-effectiveness.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
