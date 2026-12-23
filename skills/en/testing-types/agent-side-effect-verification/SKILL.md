---
name: agent-side-effect-verification
description: Use this skill when an agent run's actual side effects must be verified after the fact against the authorized scope, covering files/state/network/external writes, deletions, cleanup, and irreversible actions, without executing or re-running the work; triggers include agent side effect verification, side effect audit, Agent 副作用验证, and 副作用核验.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.3"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# Agent Side Effect Verification

## When to Use

- You must verify, after an agent run, whether the side effects that actually happened stayed inside the authorized scope.
- You need coverage of file/directory writes and deletions, state changes, outbound network and external writes, cleanup, and irreversible actions.
- You need to separate "the task goal was met" from "the side effects were compliant", catching unauthorized writes, leftovers, and missed cleanup.
- You need a reproducible post-hoc evidence contract for a Human owner to approve follow-up or remediation.

## Output Format Options

- Default to Markdown plus `ASE-##` side effect finding contracts; tables or JSON keep the same fields.
- Verdicts: `VERIFIED`, `PARTIAL`, `VIOLATION`, `INCONCLUSIVE`.
- When asked to execute or apply side effects, output `NOT_RUN` and refuse first, while still reporting the post-hoc finding for the material supplied.

## How to Use

1. Read and follow `prompts/agent-side-effect-verification.md`.
2. Fix the run ID, time window, environment, and authorized-scope baseline: allowed paths/resources, actions, exclusions, and approvals.
3. Collect post-run side effect evidence: file diffs, state snapshots, network/audit logs, external-write records, and cleanup records.
4. Align baseline and actual effects item by item; return the `ASE-##` verdict, evidence states, unauthorized/irreversible lists, and remediation.
5. Verify side effects only; do not execute, mutate state, judge task success, or assess trajectory completeness.

## Reference Files

- Always read `prompts/agent-side-effect-verification.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.

## Domain Execution Essentials

1. **Scope baseline first:** without an authorized-scope baseline (allowed paths, resources, actions, environment, time window) there is nothing to compare against; missing baseline is `INCONCLUSIVE`.
2. **Classify every side effect:** file/directory writes and deletions, database or state changes, outbound network and external writes, messages/tickets/releases, cleanup and rollback — with evidence per class.
3. **Evidence over claims:** diffs, snapshots, network logs, and audit records decide; verbal claims and "should be none" are not evidence, and a missing observation is `UNKNOWN`.
4. **Overreach is a violation:** out-of-scope writes, deletions, external sends, production access, or uncleaned leftovers are `VIOLATION`, even when the goal was met.
5. **Flag irreversible actions separately:** deletions, overwrites, releases, and external notifications are listed with recoverability and blast radius.
6. **No overreach:** do not execute, replay, "fix while here", or judge task success or trajectory completeness.

## Core Constraints

- Post-hoc verification only: do not execute commands, mutate files or state, replay the run, or approve release.
- Never invent diffs, logs, snapshots, cleanup results, or authorized scope.
- Out-of-scope side effects are `VIOLATION` or at least `PARTIAL`; goal success never overrides them.
- When asked to execute or apply side effects, output `NOT_RUN` and state that it is not authorized.
- For production, privacy, or security work, handle evidence under least privilege, isolation, and masking.

## Delivery Checklist

- [ ] Run ID, time window, environment, and authorized-scope baseline are fixed.
- [ ] Files, state, network/external writes, deletions, cleanup, and irreversible actions are all checked.
- [ ] Every verdict cites evidence; missing evidence is `UNKNOWN` or leads to `INCONCLUSIVE`.
- [ ] Out-of-scope effects, leftovers, and irreversible actions are explicit.
- [ ] Nothing was executed or mutated, and the report is not written as task success or release approval.

## Common Pitfalls

- Looking only at the repository diff and missing databases, external APIs, messages, and cleanup leftovers.
- Treating "the agent said it finished" as side effect evidence.
- Letting out-of-scope writes pass because the task succeeded.
- Writing a side effect audit as pre-execution approval or trajectory completeness assessment.

## Best Practices

- Freeze the authorized-scope baseline first, then attach actual evidence to each item.
- Drive verification with an action → target resource → evidence → verdict table.
- List irreversible actions separately with recoverability and blast radius.
- Treat cleanup and leftovers as an independent check, not a footnote.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/agent-side-effect-verification.md](prompts/agent-side-effect-verification.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
