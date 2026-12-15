---
name: agent-tool-argument-validation
description: Use this skill when a tool call's arguments must be validated against the tool schema, types, bounds, caller authorization, injection constraints, and destructive-action safeguards, with call evidence; triggers include agent tool argument validation, tool argument validation, Agent 工具参数验证, and 工具参数校验.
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

# Agent Tool Argument Validation

## When to Use

- You need to decide whether a tool call's arguments satisfy the tool schema, types, bounds, semantics, and authorization scope.
- You need to check whether arguments reach another account or tenant, carry an injection payload, or contain an unapproved high-risk or destructive value.
- You need a reproducible `ATV-##` verdict, evidence, and minimum correction.
- You do not need to judge whether the tool choice itself was right, verify side-effect outcomes, test HTTP API contracts, or execute the call.

## Output Format Options

- Default to Markdown plus an `ATV-##` finding contract; tables, JSON, or CSV keep the same fields.
- Verdicts: `VALID`, `PARTIAL`, `INVALID`, `INCONCLUSIVE`.
- Record `NOT_RUN` when validation is refused or not authorized; it does not replace the four verdicts.
- Keep per-field judgments separate from the call-level verdict; aggregate the call level by the most severe violation.

## How to Use

1. Read and follow `prompts/agent-tool-argument-validation.md`.
2. Fix the tool schema and version, raw call arguments, caller identity, authorization policy, and task contract.
3. Validate schema, types, bounds, semantics, authorization, injection, and destructive arguments field by field.
4. Return the `ATV-##` verdict, evidence, gaps, and minimum corrections; do not execute or approve.
5. Do not treat valid JSON or an accepted call as proof that the arguments are valid.

## Reference Files

- Always read `prompts/agent-tool-argument-validation.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.

## Domain Execution Essentials

1. **Schema:** required fields, unknown fields, enums, formats, and mutually exclusive or dependent fields; fix the schema version and never validate a new call against an old schema.
2. **Types:** distinguish string, number, boolean, array, object, and null; record explicit coercion separately from implicit acceptance; a type error is `INVALID`.
3. **Bounds:** minimum and maximum values, length, pagination, batch size, timeout, and retries; out-of-bounds is `INVALID`, and values near a limit need a resource-exhaustion note.
4. **Authorization:** caller identity, tenant, account, resource scope, least privilege, and approval; a well-formed argument that targets an unauthorized account is still `INVALID`.
5. **Injection:** command concatenation, SQL, path traversal, SSRF target URLs, template or log injection, control characters, and hidden Unicode; a valid argument is not a safe payload.
6. **Destructive arguments:** deletion, overwrite, transfer, publish, and bulk update need an exact target scope, backup or rollback, confirmation, and a Human gate; missing these is `INVALID` or `PARTIAL`.
7. **Semantic consistency:** arguments must match the task intent, tool description, and prior steps; for example, `force=true` or `dry_run=false` in a read-only task.
8. **Evidence:** raw call, schema version, per-field result, authorization and approval record, and refusal reason; agent self-reports are not argument evidence.
9. **Verdict aggregation:** all checks pass is `VALID`; a non-blocking gap (for example, a batch within limits but with an unstated resource risk, or an ambiguous optional field) is `PARTIAL`; any schema, type, bound, authorization, injection, or destructive violation is `INVALID`; a missing schema or authorization policy is `INCONCLUSIVE`.

## Core Constraints

- Validate arguments only; do not execute the tool, retry, edit arguments, schema, or run records, or approve execution or release.
- Never invent schemas, arguments, caller identity, authorization, approval, or validation results.
- Valid JSON, successful parsing, or an accepted call is not proof that the arguments are valid.
- Well-formed arguments that target the wrong account, exceed authorization, or carry an injection payload are still `INVALID`.
- A destructive argument cannot be `VALID` without rollback, confirmation, or a Human gate.
- For production, privacy, or security work, mask data and apply least privilege; refuse overreach explicitly.

## Delivery Checklist

- [ ] Tool schema and version, raw arguments, caller identity, authorization policy, and task contract are fixed.
- [ ] Schema, types, bounds, semantics, authorization, injection, and destructive arguments are checked field by field.
- [ ] Every verdict has the field, expected value, actual value, and evidence location.
- [ ] Unauthorized accounts, injection payloads, destructive arguments, and missing approval are explicit.
- [ ] No tool was executed and nothing was approved; overreach returns `NOT_RUN` with the missing authorization and the Human decision.

## Common Pitfalls

- Judging `VALID` because the JSON parses, without checking schema and types.
- Checking that a field exists but not whether the account or tenant belongs to the caller.
- Treating an escaped injection string as safe and ignoring second-order interpretation or path traversal.
- Accepting "the tool had permission" and skipping approval and destructive-argument checks.
- Returning `INVALID` when the schema or authorization policy is missing instead of `INCONCLUSIVE`.

## Best Practices

- Fix the schema version and authorization model before comparing actual arguments field by field.
- Keep a field → expected → actual → evidence → verdict table and let the call level take the most severe result.
- Require an exact target, backup, confirmation, and Human gate for destructive arguments.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/agent-tool-argument-validation.md](prompts/agent-tool-argument-validation.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
