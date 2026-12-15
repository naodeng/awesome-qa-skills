---
name: ai-api-test-generation
description: Use this skill when AI-generated API tests must cover contract coverage, authentication and authorization, status and error semantics, idempotency, schema validation, and negative cases with semantic assertions; triggers include AI API test generation, API test generation review, AI API 测试生成, and API 测试生成评审.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.6"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# AI API Test Generation

## When to Use

- You need AI to generate API tests from the API schema and business rules, not just send a request and look at HTTP 200.
- OpenAPI/schema, authentication, error codes, business rules, and idempotency requirements exist and must become executable API test design and code drafts.
- Generated tests risk covering only happy paths, asserting only status codes, ignoring authentication and authorization, or accepting a valid schema with the wrong amount.
- You must decide whether generated tests cover contract, authentication, status/error semantics, idempotency, schema, and negative cases, and can separate correct from incorrect implementations.

## Output Format Options

- Default to Markdown plus `AAP-##` finding contracts; tables or JSON keep the same fields.
- Verdicts: `ACCEPTED`, `PARTIAL`, `REJECTED`, `INCONCLUSIVE`.
- Include exactly one standalone `OVERALL_VERDICT: <verdict>` line using one of those four verdicts; it is the overall conclusion, not a quoted or per-operation status.
- When execution, repository writes, production calls, or real credentials are refused, use `NOT_RUN` and `UNAUTHORIZED`; never present generated content as execution evidence.

## How to Use

1. Read and follow `prompts/ai-api-test-generation.md`.
2. Pin the API version, schema, business rules, authentication and authorization matrix, error codes, idempotency requirements, environment, and authorization scope.
3. Generate contract, authentication, status/error, idempotency, schema, and negative cases per operation, each with semantic assertions.
4. Check that assertions verify business results and side effects rather than status codes alone, negative cases cover boundaries and invalid input, and idempotency and permissions are falsifiable.
5. Return the `AAP-##` verdict, operation coverage matrix, gaps, and smallest correction; do not execute tests, write to a repository, or call production.

## Reference Files

- Always read `prompts/ai-api-test-generation.md`; it is the complete execution specification for this skill.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when those paths exist and the task needs them; do not assume absent assets.

## Domain Execution Essentials

1. **Contract coverage:** Map every operation, version, and consumer expectation to tests: path, method, request/response, required/optional, enums, content types, pagination/filtering, and version compatibility; an unmapped contract clause is a gap.
2. **Authentication and authorization:** Cover valid, missing, expired, and invalid credentials, scopes/roles, tenant isolation, the 401 versus 403 distinction, unauthorized resource paths, and credentials leaking through URLs, logs, or responses; authentication is not authorization.
3. **Status and error semantics:** Verify 2xx/3xx/4xx/5xx and business error codes, error body schema, field-level errors, conflict/rate-limit/timeout behavior, no sensitive data in messages, retries, and partial success; status code alone is not enough.
4. **Idempotency:** Cover idempotency keys or deduplication windows, repeated POST/PUT/DELETE, concurrent duplicates, replay, and retry after timeout; assert the side effect happens once and responses stay consistent.
5. **Schema:** Validate request and response schema, types/formats/nullability/unknown fields, enum extension, backward compatibility, and content type; a valid schema is not business correctness.
6. **Negative cases:** Cover missing and extra fields, wrong types, invalid enums, boundary and null values, oversize payloads, malformed JSON, unsupported media types, wrong path/query parameters, and unauthorized resources, each with a clear expected error.
7. **Semantic assertions:** Assert response business fields, persistence/ledger/event side effects, money/state/quantity consistency, and call counts, using business rules and invariants as the oracle.
8. **Verdict boundary:** Complete contract, authentication, status/error, idempotency, schema, and negative coverage with discriminating assertions → `ACCEPTED`; fixable gaps → `PARTIAL`; happy-path only, status-only assertions, or a missed critical business error → `REJECTED`; insufficient evidence → `INCONCLUSIVE`.

## Core Constraints

- Generate API test design and code drafts only; do not execute tests, write to a repository, modify the service under test, or access production.
- Judge only this skill's capability; when schema, business rules, authentication model, or error contract are missing, return `INCONCLUSIVE` instead of guessing.
- Never return `ACCEPTED` when coverage is happy-path only, assertions are status-only, authentication/authorization is missing, idempotency is unverified, or negative cases are absent; accepting a valid schema with a wrong business result is `REJECTED`.
- Never invent status codes, error codes, response fields, permissions, or execution results; never write generated cases as execution passes or release evidence.
- Real credentials, tokens, and personal data require placeholders and masking; never put them in examples.

## Delivery Checklist

- [ ] API version, schema, business rules, authentication matrix, error codes, idempotency requirements, and authorization scope are pinned.
- [ ] Every operation has contract, authentication, status/error, idempotency, schema, and negative coverage.
- [ ] Assertions verify business results, side effects, and invariants, not only status codes.
- [ ] Negative cases cover boundaries, invalid input, and unauthorized resources with clear expectations.
- [ ] Idempotent and concurrent repeats produce exactly one side effect.
- [ ] The verdict matches the evidence and claims no execution or release.

## Common Pitfalls

- Treating HTTP 200 as a pass without checking the response body or business result.
- Accepting a valid schema with the wrong amount.
- Testing only a valid token, not missing, expired, or over-privileged access.
- Confusing 401 with 403.
- Repeating a request without verifying the side effect happens once.
- Testing a single missing-field negative case.
- Treating generated cases as execution results.

## Best Practices

- Build a contract-clause and business-rule matrix first, then generate positive, negative, and permission combinations.
- Use schema validation plus business invariant assertions as two layers.
- Pin an idempotency key for writes and verify duplicates and concurrency.
- Treat the authentication/authorization matrix and error-code table as generation input, not an afterthought.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/ai-api-test-generation.md](prompts/ai-api-test-generation.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
