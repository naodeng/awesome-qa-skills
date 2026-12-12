---
name: test-obligation-extraction
description: Use this skill when requirements, acceptance criteria, business rules, contracts, or policies must be decomposed into independently judgeable test obligations with preserved sources and testability limits; triggers include test obligation extraction, 测试义务提取, and testable obligation inventory.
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

# Test Obligation Extraction

## When to Use

- Requirements, acceptance criteria, business rules, contracts, or policies must become independently judgeable test obligations.
- You need to establish what must be verified before reviewing test cases, plans, or defect evidence.
- Requirements contain compound conditions, exceptions, conflicts, or unobservable wording that need sources preserved and testability limits exposed.
- Input is incomplete but a bounded obligation inventory with assumptions, gaps, and human-decision boundaries is still useful.

## Output Format Options

- Default to Markdown organized by source, risk, testability, and handoff.
- When the user requests tables, CSV, JSON, or ticket fields, preserve the same obligation fields, sources, and evidence states.
- Before machine consumption, confirm the schema, enums, required fields, and source-reference format.

## How to Use

1. Read and follow `prompts/test-obligation-extraction.md`, including its input audit, splitting rules, and output order.
2. Build a source inventory: requirements, acceptance criteria, business rules, contracts, policies, interface agreements, and data constraints, with version and location.
3. Split obligations one clause at a time. Each obligation must be independently true or false; separate compound acceptance conditions and implied preconditions.
4. Record the observable result, candidate decision basis, preconditions, exceptions, and testability for every obligation.
5. Deliver a `TOB-##` obligation inventory with explicit handoffs. Do not write test cases or execute tests.

## Reference Files

- Always read `prompts/test-obligation-extraction.md`; it is the complete execution specification for this skill.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Load `references/`, `examples/`, `scripts/`, or `output-formats.md` only when those directories exist and the task needs them.

## Domain Execution Essentials

1. **Source traceability:** Every obligation keeps at least one source ID, path, or original location. Secondary summaries do not replace source text; missing sources stay `UNKNOWN`.
2. **Atomicity:** One obligation answers one decidable proposition. Split "eligible and on time and refunded to the original channel" into eligibility, time window, channel, and state.
3. **Observability:** Record at least one business result, state change, external message, persisted result, or side effect. "The system handles it correctly" is not an obligation.
4. **Conflict and unknown:** Keep conflicting sources side by side and do not rule on them. Record missing thresholds, priorities, exceptions, and definitions as open questions.
5. **Handoff boundary:** The inventory feeds oracle design, test-case design, and coverage analysis. This skill selects no assertion technique, writes no script, executes nothing, and claims no pass.

## Core Constraints

- Extract and structure test obligations only; do not replace business-owner decisions on rules, priority, exceptions, or risk acceptance.
- Never invent requirement clauses, fields, thresholds, state machines, business rules, or execution records.
- Static reading, directory presence, or complete documents retain their evidence state and cannot become verified or executed.
- When evidence is insufficient, use pending confirmation, `UNKNOWN`, `NOT_RUN`, or `NOT_SCORED` and give the smallest open question.
- Give every TOB separate Testability and Evidence state fields, each with one canonical enum token. When outcome criteria or operational meaning are undefined, or a rule conflict is unresolved, that outcome's evidence state is PENDING; do not collapse it into PARTIAL / CONFIRMED or replace the field with prose such as “pending”.
- For production, privacy, or security work, use least privilege, masked material, mocks, or isolation; never touch real personal data.

## Delivery Checklist

- [ ] Every obligation has a source, original location, decidable statement, and observable result.
- [ ] Compound acceptance conditions are split, with the reason and dependencies recorded.
- [ ] Conflicts, non-testable items, missing thresholds, and open questions are explicit, not hidden by assumptions.
- [ ] The `TOB-##` contract is complete, with evidence state and handoff.
- [ ] The inventory is not presented as test cases, execution results, all-passed, or release approval.

## Common Pitfalls

- Copying a requirement paragraph as an "obligation" without splitting it into decidable propositions.
- Covering only the happy path and missing exceptions, boundaries, transitions, and compensation duties.
- Writing "verify the feature works" instead of an observable result and decision basis.
- Choosing one "reasonable" version when sources conflict.
- Refusing incomplete input, or inventing business rules to fill the gap.

## Best Practices

- Build the source inventory first, then the obligation inventory, then deduplicate and group conflicts.
- Organize obligations as minimal decidable propositions instead of multi-rule rows.
- Let another engineer reproduce the split and continue into oracle design using only the `TOB-##` inventory.
