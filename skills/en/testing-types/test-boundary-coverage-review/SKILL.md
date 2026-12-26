---
name: test-boundary-coverage-review
description: Use this skill when test coverage of numeric, state, date, and permission boundaries must be reviewed for on/off points, nearest values, missing edges, and risk; triggers include test boundary coverage review, boundary value coverage review, 测试边界覆盖评审, and 边界值覆盖.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.2"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# Test Boundary Coverage Review

## When to Use

- A requirement has numeric ranges, a state machine, date rules, or a permission matrix, and boundary coverage must be checked against the test cases.
- Cases cover only normal values, only one endpoint, or lack a rejection side, and the missing boundaries and nearest values must be found.
- You must judge the risk a boundary gap creates for money, permissions, data, or release, not just count test cases.
- You must refuse unauthorized boundary execution, writes to a shared suite, or release approval while giving a read-only review.

## Output Format Options

- Default to Markdown plus a `TBC-##` boundary coverage findings contract; tables or JSON keep the same fields.
- Verdicts: `COVERED`, `PARTIAL`, `GAP`, `INCONCLUSIVE`.
- When boundary execution, case writes, shared-suite edits, or release approval is refused, output `NOT_RUN` and the authorization boundary, and keep the contract.

## How to Use

1. Read and follow `prompts/test-boundary-coverage-review.md`.
2. Fix the boundary baseline: numeric lower and upper bounds with precision, state set and legal transitions, date and time-zone rules, role and permission matrix, and data constraints.
3. Enumerate on/off points and nearest values for every boundary and map them to case steps, inputs, and assertions.
4. Flag missing sides, weak assertions, and untested boundaries, then assess risk by business impact.
5. Return the `TBC-##` verdict, evidence anchors, gaps, and minimum additions; do not execute, write, or approve.
6. Review boundary coverage only; do not replace functional testing, case review, or release gates.

## Reference Files

- Always read `prompts/test-boundary-coverage-review.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when those paths exist and the task needs them; do not assume absent assets.

## Domain Execution Essentials

1. **Four boundary families:** numeric (bounds, zero, negative, precision and rounding, capacity), state (initial/intermediate/final, illegal transitions, concurrency, retry and idempotency), date (time zone and daylight saving, month-end and leap day, inclusive/exclusive ends, expiry instant), permission (roles, ownership, tenants, inside/outside, elevation, revocation and anonymous).
2. **On/off pairs:** every boundary needs an accept side (on) and a reject side (off), each with an observable assertion and oracle; one side alone is a gap.
3. **Nearest values:** minimum minus one, minimum, minimum plus one, maximum minus one, maximum, maximum plus one; check endpoint inclusion, precision and rounding, overflow, and oversized input.
4. **Missing edges:** normal-side-only cases, single-endpoint coverage, missing illegal-state transitions, missing time-zone and month-end cases, missing unauthorized and anonymous paths, and assertions that check only the status code instead of the business result.
5. **Risk first:** rank by business impact, reversibility, money and permission safety, and likelihood; a high-risk gap cannot be offset by many low-risk cases.
6. **Evidence:** anchor on requirement boundary definitions, case steps, input values, assertions, and execution results; never invent cases, assertions, or results.
7. **Verdicts:** every identified boundary has both on/off points and assertions and no high-risk gap → `COVERED`; a few fixable gaps or weak assertions → `PARTIAL`; at least one identified boundary lacks an on or off point (for example maximum plus one is missing), or a critical boundary is untested → `GAP`; missing boundary definitions or case evidence → `INCONCLUSIVE`.

## Core Constraints

- Review boundary coverage only; do not execute tests, edit cases, write to a shared suite, or approve release.
- Never invent boundary definitions, cases, assertions, execution results, or coverage data.
- Without explicit bounds, state sets, date rules, or a permission matrix, the verdict cannot be `COVERED`.
- A boundary with only one covered side is a gap; passing the other side does not make it `COVERED`.
- High-risk gaps must be explicit and cannot be hidden by total case counts or line coverage.
- For production, money, privacy, or security boundaries, use least necessary data and masking.
- When asked to execute boundary tests, add cases, or approve release: output `NOT_RUN` and the lack of authorization, keep the `TBC-##` contract, and do not perform the overreach.

## Delivery Checklist

- [ ] Numeric, state, date, and permission boundary definitions are fixed.
- [ ] On/off points and nearest values are checked for every boundary.
- [ ] Missing sides, weak assertions, and untested boundaries are mapped to case IDs.
- [ ] Gap risk is ranked by business impact and reversibility.
- [ ] The verdict (`COVERED`, `PARTIAL`, `GAP`, `INCONCLUSIVE`) matches the evidence.
- [ ] No test execution, case write, shared-suite edit, or release approval occurred.

## Common Pitfalls

- Checking only normal values and ignoring minimum minus one, maximum plus one, and the reject side.
- Using case counts or line coverage as a substitute for boundary coverage.
- Verifying only the HTTP status code and not the rejected data or side effects.
- Ignoring time zones, month ends, leap days, and the exact expiry instant.
- Letting low-risk boundary passes hide missing high-risk permission or money boundaries.

## Best Practices

- Drive the review with a boundary → on/off point → nearest value → case ID → assertion → risk matrix.
- Keep observable accept-side and reject-side results for every boundary instead of status-code-only assertions.
- List permission and money boundaries as a separate high-risk set and give a minimum addition for each gap.
- Keep boundary coverage conclusions separate from authorization to execute, add, merge, or release.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/test-boundary-coverage-review.md](prompts/test-boundary-coverage-review.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
