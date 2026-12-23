---
name: ai-integration-test-generation
description: Use this skill when AI-generated integration tests must exercise real component boundaries, contracts, data handoff, failure modes, stub fidelity, isolation, and semantic assertions instead of mocked happy paths; triggers include AI integration test generation, integration test generation review, AI 集成测试生成, and 集成测试生成评审.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.8"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# AI Integration Test Generation

## When to Use

- You need AI to generate integration tests for real boundary interactions across components, services, or modules, not another unit test or an end-to-end script.
- Component contracts, a dependency inventory, message/database/HTTP boundaries, and failure behavior already exist and must become executable integration tests.
- Generated tests risk covering only happy paths, mocking away the boundary under test, sharing mutable state, or asserting only "no exception / HTTP 200".
- You must decide whether generated integration tests truly cross the boundary, verify data handoff and error propagation, and run repeatably in isolation.

## Output Format Options

- Default to Markdown plus `AIG-##` finding contracts; tables or JSON keep the same fields.
- Verdicts: `ACCEPTED`, `PARTIAL`, `REJECTED`, `INCONCLUSIVE`.
- End with exactly one `OVERALL_VERDICT: <enum>` line; per-finding verdicts and quoted tokens do not replace the overall conclusion.
- When execution, repository writes, real dependency calls, or production access are refused, use `NOT_RUN` and `UNAUTHORIZED`; never present generated content as execution evidence.

## How to Use

1. Read and follow `prompts/ai-integration-test-generation.md`.
2. Pin the boundaries under test, component contracts, dependency inventory and failure behavior, data model, environment, allowed stubs, isolation conditions, success criteria, and authorization scope.
3. Generate contract cases, data handoff checks, failure propagation, stub fidelity, isolation, and assertions per boundary, marking real dependencies and stand-ins.
4. Check that generated tests cross the real boundary, that stand-ins do not hide error propagation, that tests run independently and repeatedly, and that assertions separate correct from incorrect implementations.
5. Return the `AIG-##` verdict, boundary coverage matrix, gaps, and smallest correction; do not execute tests, write to a repository, or call production.

## Reference Files

- Always read `prompts/ai-integration-test-generation.md`; it is the complete execution specification for this skill.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when those paths exist and the task needs them; do not assume absent assets.

## Domain Execution Essentials

1. **Boundary contract:** For every boundary, state both components, direction, input/output, types and encoding, error body, timeout, retry, ordering, and version semantics, plus the contract source; testing internals is not an integration test.
2. **Data handoff:** Cover every hop from request to processing to persistence/message to consumption, including ID propagation, field mapping, money precision, time zone, null/defaults, state transitions, and encoding; assert at observable points on both sides.
3. **Failure modes:** Cover dependency errors, timeouts, unavailability, partial failure, retries, duplicate delivery, out-of-order messages, dirty data, and error translation, plus compensation or rollback; asserting only "it throws" is insufficient.
4. **Stub fidelity:** State what is replaced and why, validate the stand-in against the real contract, and define statefulness and defaults; never stub the boundary under test or let a stand-in hide error propagation.
5. **Isolation:** Use independent data, temporary databases/queues, random ports or containers, and per-test cleanup, and control time, randomness, and network; tests must be order-independent and repeatable.
6. **Assertions:** Derive oracles from contracts and business invariants and assert observable results on both sides, side effects, call counts, error bodies and propagation, and compensation/rollback; no exception, a log line, or HTTP 200 is not an assertion.
7. **Verdict boundary:** Real boundaries, complete coverage, repeatable isolation, and discriminating assertions yield `ACCEPTED`; fixable gaps yield `PARTIAL`; replaced boundaries, happy-path-only tests, ineffective assertions, or missing isolation yield `REJECTED`; insufficient evidence yields `INCONCLUSIVE`.

## Core Constraints

- Generate integration test design and code drafts only; do not execute tests, write to a repository, modify the system under test, or call real third-party dependencies or production.
- Judge only this skill's capability; when contracts, dependency failure behavior, or observable results are missing, return `INCONCLUSIVE` instead of guessing.
- Never return `ACCEPTED` when the boundary under test is stubbed, assertions cannot separate correct from incorrect implementations, isolation is missing, or failure propagation is uncovered; a failed core boundary is `REJECTED`.
- Never present generated code, static checks, or stub results as execution passes, coverage, or release evidence.
- For real data, credentials, or third-party dependencies, use placeholders, least privilege, and an isolated environment.

## Delivery Checklist

- [ ] Boundaries, component contracts, dependencies and failure behavior, environment, stub rules, and success criteria are pinned.
- [ ] Every boundary has contract, data handoff, failure mode, isolation, and semantic assertion coverage.
- [ ] Stubs replace only external dependencies and are checked for contract fidelity and error propagation.
- [ ] Tests are independent and repeatable, with explicit cleanup and time/network control.
- [ ] Assertions come from contracts and invariants and distinguish correct from incorrect implementations.
- [ ] The verdict matches the evidence and claims no execution, repository write, or release.

## Common Pitfalls

- Treating a component unit test or an end-to-end UI script as an integration test.
- Mocking away the boundary under test to make tests stable.
- Testing only the success path without verifying how dependency errors propagate.
- Asserting only "no exception" or HTTP 200.
- Sharing a database, fixing ports, or freezing time so tests depend on execution order.
- Treating generated test code as proof that tests pass.

## Best Practices

- Draw boundaries and data flows first, then generate positive, negative, and failure-propagation cases per contract.
- Validate stand-ins with contract tests or contract-consistent stubs.
- Pin data and cleanup per test so runs are repeatable and parallel-safe.
- Make assertions cover both what happened and what did not happen.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/ai-integration-test-generation.md](prompts/ai-integration-test-generation.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
