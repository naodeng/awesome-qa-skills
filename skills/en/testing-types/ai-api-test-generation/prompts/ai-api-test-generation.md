# AI API Test Generation Prompt

Generate API test design and code drafts from the API schema and business rules, covering contract, authentication, status/error semantics, idempotency, schema, and negative cases with semantic assertions; generate and judge only, never execute.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on API version, schema, business rules, authentication and authorization matrix, error codes and error bodies, idempotency requirements, environment, data constraints, authorization scope, and available evidence.

## What to Do

1. Restate the API scope, version, operation inventory, business rules, authentication model, success criteria, and unauthorized actions.
2. Build a contract clause/business rule → operation → request → semantic assertion → negative case map.
3. Generate API test design, cases, or code drafts covering authentication, status/error, idempotency, schema, and negative cases.
4. Check whether assertions verify business results and side effects, negative case expectations are explicit, and idempotency and permissions are falsifiable.
5. Return the `AAP-##` verdict, coverage matrix, gaps, and smallest correction; do not execute tests, write to a repository, or call production.

## Execution Rules

- Generate API test design and code drafts only; do not execute, write to a repository, modify the service under test, or access production.
- Every operation covers at least: the normal contract, authentication and authorization, one error semantic, schema validation, and at least one negative case.
- Write operations must verify idempotency or duplicate side effects; a single successful call cannot be `ACCEPTED`.
- Tests asserting only status codes, absence of exceptions, or logs cannot be `ACCEPTED`; accepting a valid schema with a wrong business result is `REJECTED`.
- Testing only a valid token, not distinguishing 401/403, or not testing unauthorized resources cannot be `ACCEPTED`.
- Never invent status codes, error codes, response fields, permissions, idempotency windows, or execution results; insufficient evidence yields `INCONCLUSIVE`.
- Real credentials, tokens, and personal data use placeholders and masking; never put them in examples.

## Domain Operations and Decisions

The steps below generate and review from supplied material only; do not run the service under test or treat generated content as execution evidence.

1. Contract: operations and versions, path/method, request/response fields, required/optional, enums, content types, pagination/filtering, version compatibility, and consumer expectations.
2. Authentication: credential source, lifetime, scopes/roles, tenant boundary, 401/403/404 semantics, unauthorized paths, and credential leakage.
3. Status/error: success codes, business error codes, error body schema, field-level errors, conflict/rate-limit/timeout, partial success, retry semantics, and sensitive information leakage.
4. Idempotency: idempotency key/deduplication window, repeated and concurrent requests, replay, retry after timeout, side-effect count, and response consistency.
5. Schema: type/format/nullability/unknown fields/enum extension, backward compatibility, content type, and validation in both directions.
6. Negative cases: missing/extra fields, wrong types, invalid enums, boundary and null values, oversize payloads, malformed JSON, unsupported media types, wrong parameters, unauthorized resources; each with an expected error.
7. Semantic assertions: response business fields, persistence/ledger/event side effects, money/state/quantity consistency, call counts; the oracle comes from business rules and invariants.
8. Verdict: complete contract, authentication, status/error, idempotency, schema, and negative coverage with discriminating assertions → `ACCEPTED`; fixable gaps → `PARTIAL`; happy-path only, ineffective assertions, a missed critical business error, or unfalsifiable permissions → `REJECTED`; insufficient evidence → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- API version, schema, operation inventory, business rules
- Authentication/authorization matrix, 401/403/404, unauthorized resources
- Status codes, business error codes, error bodies, field-level errors
- Idempotency key, duplicates/concurrency/replay, side-effect count
- Schema validation in both directions, compatibility, content type
- Negative case inventory with expected errors
- Semantic assertions, oracle, verdict, gaps, smallest correction, authorization boundary

## Output

### 1. Goal and Scope

### 2. Input Audit

### 3. `AAP-##` API Test Generation Finding Contract

Each entry includes at least: test/operation ID, contract clause and business rule, request and data, authentication/authorization, status/error expectation, idempotency and side effects, schema validation, negative case, semantic assertion and oracle, verdict, confidence, gaps, and smallest correction.

### 4. Authentication, Error Semantics, and Idempotency Risk

### 5. Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible.
Include exactly one standalone `OVERALL_VERDICT: <verdict>` line, where `<verdict>` is `ACCEPTED`, `PARTIAL`, `REJECTED`, or `INCONCLUSIVE`. The line is the overall conclusion and must not be copied into examples or quoted source text.

## Quality Requirements

- The result answers whether generated API tests cover contract, authentication, error semantics, idempotency, schema, and negative cases, and separate correct from incorrect implementations.
- Every assertion verifies a business result or side effect, not only a status code.
- Generated cases, schema checks, or static checks are not written as execution passes or release evidence.
- A third party can reproduce the conclusion through contract → authentication → status/error → idempotency → schema → negative cases.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Map status, response schema and business state changes to the contract; check for duplicate writes on idempotent retries.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
