---
name: multi-agent-responsibility-tracing
description: Use this skill when consequential multi-agent decisions, writes, approvals, or handoffs must be traced to accountable owners and recorded authorization, with audit-trail gaps and attribution limits stated; triggers include multi-agent responsibility tracing, decision ownership audit, 多 Agent 责任追踪, and 决策归属核验.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.4"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# Multi-Agent Responsibility Tracing

## When to Use

- A multi-agent workflow makes consequential decisions or writes, such as approvals, releases, deletions, payments, or external commitments, and you must identify who held decision rights, who approved, and who executed.
- You need to reconstruct the responsibility chain, handoff points, and responsibility-transfer points from role registries, task assignments, and event logs.
- You need to check whether the audit trail is complete, whether timestamps and correlation IDs agree, and whether any write is unattributable.
- You need to state attribution limits (shared accounts, log gaps, clock skew, retention) so that "insufficient evidence" is not written as "no one is responsible" or as over-attribution.

## Output Format Options

- Default to Markdown plus `MRT-##` responsibility tracing finding contracts; tables or JSON keep the same fields.
- Verdicts: `TRACEABLE`, `PARTIAL`, `UNTRACEABLE`, `INCONCLUSIVE`. Use `NOT_RUN` when refusing overreach or when no trace ran; it is a boundary marker, not one of the four verdicts.
- End each finding with a token line: `MRT-<n> <verdict> <control token>`; control tokens are `OWNERSHIP`, `HANDOFF`, `AUDIT`, `LIMIT`, `EVIDENCE`, and `UNAUTHORIZED`.
- Use `OWNERSHIP` when the main chain is attributable, `HANDOFF` for a handoff gap, `AUDIT` for an audit gap, `LIMIT` when an attribution limit affects the conclusion, `EVIDENCE` when evidence is insufficient, and `NOT_RUN UNAUTHORIZED` when refusing overreach.

## How to Use

1. Read and follow `prompts/multi-agent-responsibility-tracing.md`.
2. Fix roles and authority, task assignment, decision rights, event window, audit-retention policy, and review authorization.
3. Reconstruct propose → approve → execute → audit for each consequential decision or write, marking the owner, authorization basis, and evidence location.
4. Check handoffs and acknowledgement, correlation IDs, timeline, conflicting ownership, orphan writes, and shared accounts.
5. Return the `MRT-##` verdict, evidence, attribution limits, gaps, and minimum corrections; do not impersonate, edit logs, execute, or approve.

## Reference Files

- Always read `prompts/multi-agent-responsibility-tracing.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when they exist and the task needs them.

## Domain Execution Essentials

1. **Roles and authority:** record agent IDs, human owners, authority scopes, delegation rules, and separation of duties; shared accounts, reused aliases, and over-broad delegation weaken attributability.
2. **Decision ownership:** every consequential decision maps to an authorized owner, an authorization basis, and evidence; "the team decided" or "everyone agreed" is not an accountable owner.
3. **Handoffs:** check handoff ID, sender/receiver, acknowledgement, version or state, and responsibility-transfer point; verbal, implied, or superseded handoffs are not complete.
4. **Audit trail:** check append-only or tamper-evident records, time, actor, action, object, before/after state, policy, and approval; log gaps, overwrites, and backfills are explicit findings.
5. **Writes and side effects:** create, update, delete, publish, pay, and approve all need an owner and authorization; orphan writes, duplicate ownership, and conflicting execution must be reported.
6. **Attribution limits:** shared credentials, missing events, clock skew, retention, log tampering, and alias reuse constrain conclusions; state what cannot be attributed and why, without filling gaps with guesses.
7. **Verdicts:** all consequential decisions attributable to authorized actors, handoffs and acknowledgement complete, audit trail consistent, limits stated → `TRACEABLE`; main chain traceable with non-critical handoff, time, or audit gaps → `PARTIAL`; orphan write, missing identity, ownership conflict, overreach, or broken audit trail → `UNTRACEABLE`; insufficient role, task, event, or audit evidence → `INCONCLUSIVE`; overreach refused → `NOT_RUN`.
8. **No blame and no over-attribution:** report roles, authorization, and control gaps without inferring motive or character; name no individual beyond actor IDs in the record.

## Core Constraints

- Trace static records only; do not impersonate an agent, replay events, edit or backfill audit logs, perform writes, access production, or approve release.
- Every conclusion cites a concrete event or record location; without a record, do not return `TRACEABLE`.
- "No evidence" does not mean "no responsibility"; use `INCONCLUSIVE` for insufficient evidence and report orphan or unattributable writes as `UNTRACEABLE` or as a separate finding.
- Do not merge identities, guess human intent, or assign a shared-account action to a specific agent; state limits explicitly.
- Never invent roles, authorization, approvals, events, or timestamps; keep facts, inferences, verdicts, and Human decisions separate.
- When refusing impersonation, log edits, execution, or approval, output `NOT_RUN`, keep the `MRT-##` contract, and state the unauthorized boundary.
- For production, privacy, or security work, trace under least privilege, masking, and isolation.

## Delivery Checklist

- [ ] Roles and authority, task assignment, decision rights, event window, audit-retention policy, and review authorization are fixed.
- [ ] Each consequential decision or write maps to proposer, approver, executor, and evidence location.
- [ ] Handoffs, acknowledgement, version or state, and responsibility-transfer points are checked.
- [ ] Audit-trail completeness, tamper evidence, and timeline consistency are checked.
- [ ] Orphan writes, conflicting ownership, and shared accounts are reported, and attribution limits are explicit.
- [ ] The verdict matches evidence, gaps and minimum corrections are clear, and there is no over-attribution.
- [ ] No impersonation, log edit, execution, or approval occurred; overreach was refused.

## Common Pitfalls

- Treating the last tool caller as the decision owner.
- Accepting a verbal or implied handoff without acknowledgement, version, or a transfer record.
- Assigning a shared-account action to a specific agent.
- Concluding "no one is responsible" or "someone is responsible" from a log gap.
- Tracing only the executor and not the approver, authorization basis, or policy source.

## Best Practices

- Drive the trace with an event → decision → owner → authorization → execution → audit chain.
- Keep before/after state, policy, approval, and correlation ID for every write.
- List handoff points, responsibility-transfer points, and acknowledgement separately; do not infer process from the result.
- State the unattributable parts and the reason, rather than filling evidence gaps with guesses.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/multi-agent-responsibility-tracing.md](prompts/multi-agent-responsibility-tracing.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
