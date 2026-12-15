---
name: multi-agent-state-consistency-testing
description: Use this skill when multiple agents read and write shared state and you must test whether their observations, writes, and reconciliation converge under the declared consistency contract; triggers include multi-agent state consistency testing, shared state divergence testing, 多 Agent 状态一致性测试, and 共享状态一致性.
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

# Multi-Agent State Consistency Testing

## When to Use

- Multiple agents read and write the same shared state and you must test whether their observations agree and their writes are neither lost nor duplicated.
- You need coverage for stale reads, read-your-writes, monotonic reads, concurrent write conflicts, retry idempotency, and reconciliation convergence.
- You must decide from traces, logs, or snapshots whether divergence is transient within the declared window, a non-critical field difference, or a material defect.
- Static test design and evidence review only; never edit shared state, replay production traffic, or approve.

## Output Format Options

- Default to Markdown plus `MSC-##` consistency finding contracts; tables, JSON, and CSV keep the same fields.
- Verdicts: `CONSISTENT`, `PARTIAL`, `INCONSISTENT`, `INCONCLUSIVE`.
- Record `NOT_RUN` when refusing overreach or when testing was not performed; it is a boundary marker, not one of the four verdicts.
- Verdict each scenario separately, then report the overall verdict, divergence root cause, and Human decisions.

## How to Use

1. Read and follow `prompts/multi-agent-state-consistency-testing.md`.
2. Fix the shared-state model, consistency contract, critical fields, version scheme, allowed staleness window, and reconciliation rule.
3. Build a scenario matrix for reads, writes, concurrency, retries, partial failure, and reconciliation, with an oracle for each class.
4. Check each agent's read/write record for key, value, version, commit ID, time, and causal marker, and locate divergence.
5. Return `MSC-##` verdicts, evidence, root cause, gaps, and minimum corrections; do not write state or execute fixes.

## Reference Files

- Always read `prompts/multi-agent-state-consistency-testing.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.

## Domain Execution Essentials

1. **State contract:** shared key, owner, critical fields, version or ETag scheme, strong versus eventual consistency, allowed staleness window, and conflict-resolution rule.
2. **Read consistency:** read-your-writes, monotonic reads, snapshot isolation, replica or cache lag, missing read versions; compare each read with the committed version at its causal point.
3. **Write consistency:** concurrent writes, lost updates, write skew, an old version overwriting newer state (version regression), duplicate submissions, retry idempotency, order and causality; check that one idempotency key produces one effect.
4. **Reconciliation:** whether conflict resolution converges, deletion or tombstone propagation, compensation and rollback, convergence time, and duplicate side effects.
5. **Evidence:** each agent's read/write record includes at least key, value, version, commit ID, time, agent, and retry ID; missing versions or times prevent ordering.
6. **Oracles:** version monotonicity, value invariants, no lost update, exactly-once effect, and final convergence; each must be reviewable by a third party.
7. **Verdicts:** every read matches the committed version at its causal point and reconciliation converges → `CONSISTENT`; divergence limited to the declared window or non-critical fields with convergence evidence → `PARTIAL`; stale read beyond the window, an old version overwriting newer state, lost update, duplicate effect, or non-convergence → `INCONSISTENT`; evidence insufficient to order events → `INCONCLUSIVE`.

## Core Constraints

- Design tests and review evidence only; do not write shared state, inject faults, replay production traffic, execute reconciliation, or approve.
- A single agent's self-report, one snapshot, or "it will converge eventually" cannot replace global evidence.
- State the allowed staleness window and convergence evidence; in-window divergence is not a defect, and out-of-window divergence cannot be released.
- Never invent versions, times, commit IDs, retries, windows, or convergence results.
- For production, privacy, or security work, use least privilege, isolation, and masking.

## Delivery Checklist

- [ ] Shared keys, owner, critical fields, version scheme, and consistency contract are fixed.
- [ ] Read, write, concurrency, retry, partial-failure, and reconciliation scenarios and oracles are defined.
- [ ] Every agent's read/write record has version, time, and commit identity, and events can be ordered.
- [ ] Stale reads, lost updates, duplicate effects, and non-convergent reconciliation are each checked.
- [ ] The verdict, divergence evidence, root cause, minimum corrections, and Human decisions agree.
- [ ] Nothing was written, injected, replayed, reconciled, or approved.

## Common Pitfalls

- Looking only at the final snapshot without read order, version, or causality.
- Marking in-window transient divergence as `INCONSISTENT`, or treating out-of-window stale reads as normal.
- Ignoring duplicate effects and broken idempotency caused by retries.
- Using one agent's log to prove global consistency.
- Treating "reconciliation ran" as "reconciliation converged".

## Best Practices

- Drive the test with state contract → scenario matrix → oracle → evidence → verdict.
- Keep version, commit ID, and causal anchors for every read and write; use a vector clock or commit order when needed.
- Cover read-your-writes, concurrent writes, retries, partial failure, and reconciliation in concurrency testing.
- Record transient, converged, and non-converged divergence separately to speed up root-cause analysis.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/multi-agent-state-consistency-testing.md](prompts/multi-agent-state-consistency-testing.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
