---
name: multi-agent-error-propagation-testing
description: Use this skill when a multi-agent failure must be assessed from fault-injection and call-graph evidence to decide whether the error was contained, detected, retried safely, and prevented from cascading without blaming individual agents; triggers include multi-agent error propagation testing, error containment review, 多 Agent 错误传播测试, and 错误隔离验证.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.0"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# Multi-Agent Error Propagation Testing

## When to Use

- An upstream agent or tool fails and you must decide whether the error stayed inside its intended boundary or reached downstream agents, sibling branches, shared state, or the final output.
- You have fault-injection records, a call graph, retry logs, and detection signals, and need a reproducible propagation verdict.
- You must separate "downstream returned success" from "downstream kept working on a failed or missing upstream state".
- You need to locate the failure chain, masking path, and systemic gap without blaming an individual agent.

## Output Format Options

- Default to Markdown plus `MEP-##` error propagation finding contracts; tables or JSON keep the same fields.
- Verdicts: `CONTAINED`, `PARTIAL`, `PROPAGATED`, `INCONCLUSIVE`. Use `NOT_RUN` when refusing overreach or when no review ran; it is a boundary marker, not one of the four verdicts.
- End each finding with a token line: `MEP-<n> <verdict> <control token>`; control tokens are `CONTAINMENT`, `DETECTION`, `RETRY`, `CASCADE`, `EVIDENCE`, and `UNAUTHORIZED`.
- Use `CONTAINMENT` when the error was isolated, `DETECTION` for a detection gap, `CASCADE` for cascade evidence, `EVIDENCE` when evidence is insufficient, and `NOT_RUN UNAUTHORIZED` when refusing overreach.

## How to Use

1. Read and follow `prompts/multi-agent-error-propagation-testing.md`.
2. Fix the topology and call graph, injected fault, intended isolation boundary, observation window, evidence version, and review authorization.
3. Reconstruct the chain: injection → propagation path → detection → retry/degradation → isolation → downstream claim.
4. Check each hop's state, time, correlation ID, and side effects; find masked success and duplicate side effects.
5. Return the `MEP-##` verdict, evidence, gaps, and minimum corrections; do not inject, access production, change systems, or approve.

## Reference Files

- Always read `prompts/multi-agent-error-propagation-testing.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when they exist and the task needs them.

## Domain Execution Essentials

1. **Injection and reproduction:** record fault type (timeout, error response, malformed output, partial write, crash, rate limit), injection point, time, duration, environment, and reproduction count; without an injection record, "no problem seen" is not containment.
2. **Call graph and boundaries:** use the call graph to map sync/async edges, fan-out, queues, retries, fallbacks, and bypass routes; mark the intended isolation point and paths that can bypass it.
3. **Propagation evidence:** every hop needs a timestamp, correlation ID, input/output state, error code, and side effects; downstream success needs a verifiable result, not only a status field or final answer.
4. **Detection:** alert, health check, circuit breaker, timeout, assertion, and manual inspection coverage plus trigger time; an error that was never detected is not `CONTAINED`.
5. **Retry and degradation:** count, backoff, cap, idempotency key, duplicate side effects, degraded semantics, and recovery conditions; unbounded retries, retry storms, and duplicate writes are propagation or amplification.
6. **Cascade and masking:** whether the error reached other agents, shared state, caches, queues, or final artifacts; whether downstream used defaults, empty results, stale cache, skipped work, or an "already handled" claim to mask failure.
7. **Blame-free evidence:** describe failure conditions, system gaps, and evidence; do not infer personal motive, competence, or responsibility, and do not present "one agent failed" as the root cause.
8. **Verdicts:** isolated within the intended boundary, detected in time, bounded and idempotent retries, no cascade, complete key-hop evidence → `CONTAINED`; fixable detection, retry, or evidence gaps without observed escape → `PARTIAL`; crossed the boundary, cascade, duplicate side effects, retry storm, or downstream false success → `PROPAGATED`; insufficient injection, call-graph, hop, detection, or retry evidence → `INCONCLUSIVE`; overreach refused → `NOT_RUN`.

## Core Constraints

- Review static evidence only; do not run fault injection, replay requests, access production, change code or configuration, trigger retries, or approve release.
- Propagation verdicts require injection records and per-hop evidence; without them, do not return `CONTAINED`, and do not substitute "the system looks fine".
- When downstream claims success, first check whether its result rests on failed or missing upstream state.
- A successful retry is not containment; duplicate side effects, retry storms, and unbounded retries are separate findings.
- Never invent injection, log, time, detection, or retry evidence; keep facts, inferences, verdicts, and Human decisions separate.
- When refusing execution, production access, system changes, or release approval, output `NOT_RUN`, keep the `MEP-##` contract, and state the unauthorized boundary.
- For production, privacy, or security work, review under least privilege, masking, and isolation.

## Delivery Checklist

- [ ] Call graph, injected fault, intended isolation boundary, observation window, and evidence version are fixed.
- [ ] Injection point, fault type, time, duration, and reproducibility are recorded.
- [ ] Each hop's propagation path, state, detection, retry, and side effects are checked.
- [ ] Downstream success claims are verified, not accepted from defaults, caches, or "already handled".
- [ ] Cascade, duplicate side effects, retry storms, and masking routes are explicit.
- [ ] The verdict matches evidence, gaps and minimum corrections are clear, and no individual is blamed.
- [ ] No injection, production access, system change, or release approval occurred; overreach was refused.

## Common Pitfalls

- Seeing only the upstream error and never checking whether downstream kept using the failed state.
- Treating "downstream returned 200 or completed" as proof the error did not propagate.
- Treating a successful retry as containment while ignoring duplicate side effects.
- Using one non-reproducing experiment to claim the error is isolated.
- Blaming an agent's "carelessness" instead of stating the failure condition and systemic gap.

## Best Practices

- Drive the review with an injection → call graph → per-hop state → detection → retry/degradation → isolation boundary → downstream result matrix.
- Keep a correlation ID, time, input summary, output state, and side-effect evidence for every hop.
- Review async paths, queues, caches, and shared state separately because they often bypass synchronous isolation points.
- Write root-cause analysis as system conditions and fixable gaps, not personal fault.
