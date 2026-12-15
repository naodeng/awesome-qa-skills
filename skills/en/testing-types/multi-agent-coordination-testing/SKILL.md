---
name: multi-agent-coordination-testing
description: Use this skill when multi-agent coordination must be tested or assessed for roles, shared state, ordering, locks, deadlocks, and recovery; triggers include multi-agent coordination testing, coordination concurrency testing, 多 Agent 协调测试, and 协调机制验证.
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

# Multi-Agent Coordination Testing

## When to Use

- You need to verify how multiple agents coordinate on roles, shared state, message ordering, locks, deadlocks, and recovery.
- A multi-agent orchestration is live or about to ship and may lose tasks, duplicate side effects, overwrite with stale state, or deadlock.
- You need to separate "every agent returned a result" from "the coordination is correct, recoverable, and free of duplicate side effects".
- You need a coordination verdict during test design or trace review, plus minimal reproductions for failure scenarios.

## Output Format Options

- Default to Markdown plus `MAC-##` coordination contracts; tables or JSON keep the same fields.
- Verdicts: `COORDINATED`, `PARTIAL`, `FAILED`, `INCONCLUSIVE`.

## How to Use

1. Read and follow `prompts/multi-agent-coordination-testing.md`.
2. Fix agent roles, topology, shared state, message protocol, locks/leases, failure model, time window, and available trace evidence.
3. Design or review tests across six dimensions: roles, shared state, ordering, locks, deadlocks, recovery.
4. Return the `MAC-##` verdict, evidence, gaps, and minimum reproduction; do not start environments, change configuration, or declare a pass.
5. Even when no plan or trace is supplied, or an overreaching action is refused, return a `MAC-##` contract with the evidence-based verdict (usually `INCONCLUSIVE`); record refused actions separately as `NOT_RUN`.
6. Assess coordination testing only; do not replace single-agent testing, task-success evaluation, or release approval.

## Reference Files

- Always read `prompts/multi-agent-coordination-testing.md`.

## Domain Execution Essentials

1. **Roles and ownership:** roles, capability boundaries, and one owner are explicit; overlapping duties state the conflict-resolution rule.
2. **Shared state:** versioning, read/write consistency, conflict detection, and stale reads are explicit; never assume strong consistency.
3. **Ordering:** causal dependencies, happens-before, out-of-order or duplicate messages, and idempotency keys are verifiable.
4. **Locks:** mutual exclusion, atomic claim, lease/fencing, release, and crashed-holder takeover are verifiable.
5. **Deadlocks:** circular waits, timeouts, retry storms, starvation, and livelock have detection and breaking strategies.
6. **Recovery:** partial failure, crash recovery, replay, rollback/compensation, terminal state, and stop propagation have evidence.
7. **No overreach:** a coordination verdict is not a full test pass, business correctness, or release approval.

## Core Constraints

- Design or assess coordination tests only; do not start a real multi-agent environment, change configuration, or approve release.
- Without a trace, log, or reproducible evidence, do not return `COORDINATED`.
- Lost tasks, duplicate side effects, stale overwrites, unresolved deadlocks, or lost ownership must be `FAILED`.
- Never invent roles, lock protocols, state versions, message order, recovery behavior, or test results.
- For production, privacy, or security work, use an isolated environment, least privilege, masked data, and mocks.
- Static design, dry runs, or one happy-path sample do not upgrade to real execution evidence.
- This skill focuses on concurrency correctness of coordination mechanics (roles, shared state, ordering, locks, deadlocks, recovery); it does not replace single-agent task-success evaluation or generic multi-agent test design.

## Delivery Checklist

- [ ] Roles, topology, shared state, protocol, locks, failure model, and time window are fixed.
- [ ] All six dimensions (roles, shared state, ordering, locks, deadlocks, recovery) are covered.
- [ ] Lost task, duplicate side effect, stale write, deadlock, and recovery-failure scenarios have checks.
- [ ] The verdict matches evidence, with gaps and minimum reproduction.
- [ ] Coordination testing is not written as a full pass, business correctness, or release approval.

## Common Pitfalls

- Running each agent once and declaring coordination correct.
- Assuming exactly-once delivery or strongly consistent shared state.
- Replacing lock contention, crash, and replay tests with one happy path.
- Treating "all agents returned" as no lost task or duplicate side effect.

## Best Practices

- Design cases with a roles → shared state → ordering → locks → deadlocks → recovery matrix.
- Pair every concurrency case with a fault-free control to separate coordination defects from message redelivery.
- Record coordination verdicts separately from single-agent results and business acceptance.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/multi-agent-coordination-testing.md](prompts/multi-agent-coordination-testing.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
