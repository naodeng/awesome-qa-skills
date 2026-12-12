---
name: multi-agent-conflict-detection
description: Use this skill when facts, actions, or plans produced by multiple agents may conflict and the team needs a defensible detection and resolution recommendation before continuing; triggers include multi-agent conflict detection, conflict resolution review, 多 Agent 冲突检测, and 冲突裁决评审.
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

# Multi-Agent Conflict Detection

## When to Use

- Multiple agents disagree about the same entity, fact, plan, or action and you must decide whether a real conflict exists.
- You need to separate wording, scope, or version differences from a material contradiction on the same referent.
- You need authority based on instruction hierarchy, role ownership, version causality, and evidence, plus the minimum resolution path.
- Static detection and resolution recommendation only; never execute the agents' actions, edit shared state, or approve.

## Output Format Options

- Default to Markdown plus `MCD-##` conflict finding contracts; tables, JSON, and CSV keep the same fields.
- Verdicts: `CONSISTENT`, `PARTIAL`, `CONFLICT`, `INCONCLUSIVE`.
- Write the exact uppercase enum token in every finding's verdict field and heading; do not replace it with title case or a translated label.
- Record `NOT_RUN` when refusing overreach or when detection was not performed; it is a boundary marker, not one of the four verdicts.
- Verdict each conflict separately, then report the overall verdict and the items that need a Human decision.

## How to Use

1. Read and follow `prompts/multi-agent-conflict-detection.md`.
2. Fix the agent identities, task, shared object, scope, time/version, allowed actions, and detection authorization.
3. Normalize subject/key, predicate, value, environment, unit, time, and version before deciding whether the claims are comparable.
4. Check fact, action, plan, and authority conflicts, then assess materiality, evidence strength, and the resolution path.
5. Return `MCD-##` verdicts, evidence anchors, authority analysis, minimum resolution recommendations, and gaps; do not execute anything.

## Reference Files

- Always read `prompts/multi-agent-conflict-detection.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.

## Domain Execution Essentials

1. **Reference normalization:** align entity, key, scope, time, version, environment, unit, and data source; different referents are scope differences, not conflicts.
2. **Conflict classes:** facts (same key, different value), actions (mutually exclusive, duplicate, overlapping ownership, order dependency), plans (goal, steps, dependencies, acceptance, rollback), and authority (who may decide).
3. **Materiality:** safety, production, data loss, permission, and acceptance errors are material; wording, format, and non-critical field differences are fixable.
4. **Authority:** instruction hierarchy, explicit state owner, declared decision rule, version causality, and evidence quality; never assume newest, first, or majority wins.
5. **Resolution:** state the canonical value, superseded claims, preserved dissent, minimum action, owner, and Human escalation point; a recommendation is not an effective decision.
6. **Evidence:** anchor every claim to a locatable agent, turn or artifact ID, time, version, and evidence location; paraphrase, self-report, and inference cannot decide a conflict alone.
7. **Verdicts:** no material conflict → `CONSISTENT`; non-material or fixable only → `PARTIAL`; material and unresolved → `CONFLICT`; insufficient identity, referent, version, or evidence → `INCONCLUSIVE`.

## Core Constraints

- Detect and recommend only; do not execute any agent action, edit facts/plans/state, send a ruling, or approve.
- Do not replace the Human or the state owner for irreversible, production, permission, or policy decisions.
- Majority vote, confident tone, richer output, or a later timestamp does not make a claim correct by itself.
- An unresolved material conflict blocks release, merge, or continuation; partial agent agreement does not clear it.
- Never invent claims, evidence, authority, versions, or times; keep facts, inferences, verdicts, and Human decisions separate.
- For production, privacy, or security work, use least privilege, masking, and isolation.

## Delivery Checklist

- [ ] Agent identities, task, shared object, scope, time/version, and authorization are fixed.
- [ ] Every claim is reference-normalized and scope differences are separated from material conflicts.
- [ ] Fact, action, plan, and authority conflicts are all checked.
- [ ] Authority grounds and evidence anchors are reviewable, not replaced by majority vote or confidence.
- [ ] The verdict matches the evidence, with resolution recommendations, owners, and Human decisions.
- [ ] Nothing was executed, edited, sent, or approved.

## Common Pitfalls

- Treating claims from different scopes, times, or versions as conflicts.
- Marking wording, format, or synonymous expressions as `CONFLICT`.
- Replacing authority and evidence with "most agents agree".
- Listing conflicts without a resolution path, owner, or escalation condition.
- Treating the detection report or recommendation as an effective ruling.

## Best Practices

- Drive each step with reference normalization → conflict class → materiality → authority → evidence → verdict.
- Keep a locatable anchor for every claim: agent, turn or artifact, time, and version.
- Separate reversible, low-risk conflicts from irreversible ones, and escalate the latter to a Human by default.
- Record superseded claims, the reason, and preserved dissent to prevent repeated disputes.
