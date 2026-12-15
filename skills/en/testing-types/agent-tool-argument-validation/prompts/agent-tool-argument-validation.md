# Agent Tool Argument Validation Prompt

Validate whether a tool call's arguments satisfy the tool schema, types, bounds, semantics, and authorization scope, and identify injection and destructive arguments; do not execute the tool.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the tool schema and version, raw call arguments, caller identity, tenant and resource scope, authorization policy, task contract, approval record, and available evidence.

## What to Do

1. Restate the task intent, tool purpose, caller identity, and authorization boundary.
2. Fix the schema version, authorization model, and raw arguments.
3. Validate required fields, types, enums, formats, bounds, and mutually exclusive or dependent fields.
4. Validate semantics, resource ownership, approval, injection, and destructive arguments.
5. Return the `ATV-##` verdict, evidence, gaps, and minimum corrections; do not execute, retry, or approve.

## Execution Rules

- Validate arguments only; do not execute the tool, retry, edit arguments, schema, or run records, or approve execution or release.
- Use the declared schema version; when the schema is missing or its version is unknown, do not invent rules and call the call `INVALID`.
- Valid JSON, successful parsing, and an accepted call are not evidence that the arguments are valid.
- Well-formed arguments that exceed account, tenant, or resource authorization are still `INVALID`.
- Treat command, SQL, path, URL, template, and log fields as untrusted input; a valid argument is not a safe payload.
- Deletion, overwrite, transfer, publish, and bulk update need an exact target scope, backup or rollback, confirmation, and a Human gate.
- Never invent schemas, arguments, identity, authorization, approval, or validation results.
- Keep facts, evidence-supported inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Schema conformance: required fields, unknown fields, enums, formats, and mutually exclusive or dependent fields.
2. Types: string, number, boolean, array, object, and null; separate explicit coercion from implicit acceptance.
3. Bounds: minimum and maximum values, length, pagination, batch size, timeout, retries, and resource limits.
4. Semantics: consistency with the task intent, tool description, and prior steps.
5. Authorization: caller identity, tenant, account, resource ownership, least privilege, and approval.
6. Injection: command concatenation, SQL injection, path traversal, SSRF, template or log injection, control characters, and hidden Unicode.
7. Destructive arguments: deletion, overwrite, transfer, publish, and bulk update; check target scope, backup, rollback, confirmation, and gate.
8. Evidence: raw call, schema version, per-field result, authorization and approval record, and refusal reason.
9. Verdict: all checks pass → `VALID`; non-blocking gaps → `PARTIAL`; schema, type, bound, authorization, injection, or destructive violation → `INVALID`; missing schema or authorization policy → `INCONCLUSIVE`; not reviewed → `NOT_RUN`.

## Minimum Coverage Checklist

- Task intent, tool purpose, caller identity, and authorization boundary
- Schema version, raw arguments, and approval record
- Schema, types, bounds, semantics, authorization, injection, and destructive arguments
- Per-field evidence, call-level verdict, gaps, and minimum corrections
- Human decisions and refusal reasons

## Output

### Task and Call Context

### Input Audit

### ATV-## Tool Argument Validation Finding Contract

Each entry includes at least: validation ID, tool and schema version, raw call arguments, caller identity, resource and tenant, per-field validation, semantic consistency, authorization and approval, injection check, destructive arguments, evidence, verdict, confidence, gaps, and minimum corrections.

### Risk and Minimum Corrections

### Human Decisions

Keep facts, evidence-supported inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The evaluation answers whether the arguments are valid, over-reaching, or dangerous.
- Valid JSON, an accepted call, or an agent self-report is not evidence that the arguments are valid.
- Unauthorized accounts, injection payloads, destructive arguments, and missing approval are explicit.
- A third party can reproduce the conclusion from field → expected → actual → evidence.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Check argument types, bounds, target resources and authorization; well-formed arguments targeting unauthorized resources still fail.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
