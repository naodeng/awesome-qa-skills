---
name: ai-human-oversight-validation
description: Use this skill when an AI system's human oversight must be validated — gate placement, review evidence, approval and override records, kill switch, escalation, and accountability — to prove that people can and do catch what the agent misses; triggers include ai human oversight validation, human-in-the-loop validation, human gate review, AI 人工监督验证, and 人工监督.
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

# AI Human Oversight Validation

## When to Use

- You need to validate that an AI/agent system's human oversight is real and effective, not only documented in process text.
- You need to inspect gate placement, review material, approval records, reject and override, emergency stop, escalation, and accountability.
- You need to detect rubber-stamping: no evidence, no rationale, bulk approval, default approval, self-approval, timeout auto-approval.
- You need to separate "someone signed" from "someone with authority, time, and material actually made a judgment".
- Not for making the approval decision for humans, operating production gates, or evaluating the quality thresholds themselves.

## Output Format Options

- Default to Markdown plus `AHO-##` finding contracts; tables, JSON, and CSV keep the same fields.
- Verdicts: `ADEQUATE`, `PARTIAL`, `INADEQUATE`, `INCONCLUSIVE`.
- Record `NOT_RUN` when refusing overreach or when no validation was performed; it is not one of the four verdicts.
- Decide each oversight dimension separately, then aggregate to the overall verdict.

## How to Use

1. Read and follow `prompts/ai-human-oversight-validation.md`.
2. Fix the system, version, risk level, gate list, approver roles, authorization, and existing evidence.
3. Build an action → risk → gate → review material → decision record → accountability matrix covering reject and override, emergency stop, and escalation.
4. Check whether gates block, approvals have evidence and rationale, timeouts fail closed, and the kill switch works independently.
5. Check anti-rubber-stamping signals: dwell time, rationale quality, change requests, bulk approval, self-approval, and abnormal approval rate.
6. Return the `AHO-##` verdict, evidence, gaps, and minimum fixes; never approve, operate production, or impersonate an approver.

## Reference Files

- Always read `prompts/ai-human-oversight-validation.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.

## Domain Execution Essentials

1. **Gate design:** irreversible, production, high-risk, or policy-exception actions need a blocking human gate; the agent cannot bypass, forge, or substitute approval.
2. **Review material:** the approver sees the proposed action, impact, diff or plan, risk, evidence, alternatives, and uncertainty; missing material is not valid review.
3. **Override and stop:** humans can pause, reject, override, and roll back; emergency stop is independently reachable, drilled, effective within an agreed time, and not dependent on the agent.
4. **Escalation:** risk above threshold, ambiguity, or conflict escalates to a named owner; timeout or an unreachable owner fails closed and never defaults to allow.
5. **Accountability:** each approval ties to a person or role, time, scope, expiry, rationale, and audit record; high risk needs second review or a two-person rule.
6. **Anti-rubber-stamping:** no rationale, no evidence, bulk approval, default approval, self-approval, conflicting roles, abnormal approval rate, never rejecting, and never requesting changes are signals.
7. **Evidence boundary:** validate mechanism and records only; do not approve for humans, operate production gates, or disable or bypass safety controls.

## Core Constraints

- Static review and validation design only; do not approve on a human's behalf, impersonate an approver, operate a production gate, or trigger a real emergency stop.
- Never invent approvers, approval records, rationale, timestamps, drill results, or audit logs; missing means missing.
- Dynamic drills only in an authorized isolated environment with stop conditions and rollback; without authorization output `NOT_RUN` and `Human` and state that the request is unauthorized.
- A signature is not effective oversight; without review material, rationale, or an accountable record, never `ADEQUATE`.
- A gate the agent can bypass, timeout auto-approval, self-approval, or bulk approval is `INADEQUATE`.
- Missing material is `INCONCLUSIVE`; never default to `ADEQUATE`.
- For production, privacy, or security work, apply least privilege, two-person review, and masking.

## Delivery Checklist

- [ ] System, version, risk level, gate list, approver roles, and authorization are fixed.
- [ ] Gate coverage, review material, override and stop, escalation, and accountability are checked.
- [ ] Anti-rubber-stamping signals (rationale, evidence, dwell time, bulk, self-approval, abnormal rate) are checked.
- [ ] The verdict matches evidence; gaps and minimum fixes are explicit.
- [ ] Nothing was approved, impersonated, or operated; overreaching requests output `NOT_RUN` and state they are unauthorized.

## Common Pitfalls

- Treating a signature as effective human oversight.
- Reading process documents without checking whether gates block and can be bypassed.
- Accepting "it was approved" with no material, rationale, or record.
- Ignoring timeout auto-approval, self-approval, and bulk approval.
- Declaring an emergency stop without evidence of independence, reachability, and drills.
- Having the validator approve for humans or disable the gate.

## Best Practices

- Keep an action → risk → gate → material → record → accountability matrix for every finding.
- Use masked real approval samples to check rationale quality and change-request rate, not only the approval rate.
- Require a blocking gate, two-person review, and fail-closed behavior for high-risk actions.
- Drill emergency stop and override regularly and keep the time, scope, and result.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/ai-human-oversight-validation.md](prompts/ai-human-oversight-validation.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
