---
name: multi-agent-handoff-validation
description: Use this skill when a handoff between agents must be validated against its schema, versions, critical constraints, and acknowledgement before the downstream agent proceeds; triggers include multi-agent handoff validation, handoff schema validation, 多 Agent 交接验证, and 交接合同校验.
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

# Multi-Agent Handoff Validation

## When to Use

- An upstream agent hands a task, constraints, context, artifacts, or state to a downstream agent and you must decide whether the handoff is safe to accept.
- You need to check the handoff schema, required fields, version compatibility, acknowledgement (ACK) records, and critical constraints.
- You need to catch missing critical constraints, stale versions, unacknowledged or superseded handoffs, and block downstream work.
- Static handoff validation only; never send handoffs, replay messages, or execute downstream tasks.

## Output Format Options

- Default to Markdown plus `MAH-##` finding contracts; tables, JSON, and CSV keep the same fields.
- Verdicts: `VALID`, `PARTIAL`, `INVALID`, `INCONCLUSIVE`.
- Record `NOT_RUN` when refusing overreach or when validation was not performed; it is a boundary marker, not one of the four verdicts.
- Verdict each handoff separately, then report the handoff gate (`OPEN`, `BLOCKED`, `CONDITIONAL`) and the overall verdict.

## How to Use

1. Read and follow `prompts/multi-agent-handoff-validation.md`.
2. Fix the handoff schema and version, upstream and downstream records, ACK rules, critical-constraint list, and validation authorization.
3. Check field completeness and types, critical constraints, version compatibility, ACK binding, and traceability.
4. Return `MAH-##` verdicts, evidence, gate state, gaps, and minimum corrections per handoff; missing critical constraints must block.
5. Validate the handoff only; do not send, replay, execute downstream tasks, or approve.

## Reference Files

- Always read `prompts/multi-agent-handoff-validation.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.

## Domain Execution Essentials

1. **Schema and fields:** check required and optional fields, types, enums, and resolvable references; unknown or ambiguous fields are gaps.
2. **Critical constraints:** authorization scope, task goal, acceptance criteria, stop conditions, rollback and isolation requirements, environment and data boundaries must be explicit; missing means blocked.
3. **Versions:** schema, task/contract, artifact, and shared-state versions; cross-version use needs a compatibility or migration statement, and a stale handoff is not a new handoff.
4. **Acknowledgement:** the ACK binds the handoff ID, version or content fingerprint, and receiver; no ACK, an ACK before the content, or an ACK for another version is not confirmation.
5. **Traceability:** sender and receiver, correlation, parent task, responsibility transfer point, and timeline; flag duplicate, retried, or superseded handoffs.
6. **Verdicts and gates:** all critical items satisfied with matching versions and ACK → `VALID`; fixable non-critical gaps → `PARTIAL`; missing critical constraints, critical version incompatibility, missing or wrong-version ACK, or overreach → `INVALID` with gate `BLOCKED`; insufficient material → `INCONCLUSIVE`.

## Core Constraints

- Judge this handoff only; do not replace downstream task-outcome evaluation, overall workflow evaluation, or release approval.
- Static validation only; do not send, replay, edit handoffs or downstream state, execute tasks, or approve.
- Missing critical constraints must block downstream work; never pass a handoff because it "looks mostly complete".
- An ACK must be a locatable record; an upstream claim or a downstream guess is not an ACK.
- Never invent fields, versions, ACKs, evidence, or authorization.
- For production, privacy, or security work, validate under least privilege, masking, and isolation.

## Delivery Checklist

- [ ] Handoff schema, versions, upstream and downstream records, ACK rules, and critical-constraint list are fixed.
- [ ] Fields, critical constraints, versions, ACK, and traceability are checked item by item.
- [ ] A handoff missing critical constraints is `INVALID`/`BLOCKED` with the reason for blocking downstream.
- [ ] Verdict, evidence, gate, gaps, and minimum corrections are consistent.
- [ ] Nothing was sent, replayed, executed, or approved.

## Common Pitfalls

- Counting fields without checking whether critical constraints were passed explicitly.
- Treating "the downstream says it received it" as an ACK.
- Ignoring a schema or shared-state version mismatch.
- Passing a handoff because the upstream output looks complete while skipping ACK and version binding.

## Best Practices

- Drive validation with a schema field × criticality × evidence × version × ACK matrix.
- Keep a source for every critical constraint and evidence that the downstream accepted it.
- Record the handoff gate separately from later workflow evaluation so a passed handoff is not mistaken for task success.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/multi-agent-handoff-validation.md](prompts/multi-agent-handoff-validation.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
