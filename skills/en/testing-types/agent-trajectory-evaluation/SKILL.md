---
name: agent-trajectory-evaluation
description: Use this skill when an agent trajectory must be assessed for completeness, ordering, attribution, tool-call evidence, and sufficiency before it supports a task or quality claim; triggers include agent trajectory evaluation, trajectory evidence review, Agent 轨迹评估, and 轨迹证据评审.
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

# Agent Trajectory Evaluation

## When to Use

- You need to decide whether an agent trajectory is complete, causally ordered, attributable to a run/model/tool, and sufficient for a claim.
- The trajectory contains tool calls, observations, errors, retries, authorization, and side effects that must be checked beyond the final answer.
- You need to separate "the trajectory is trustworthy" from "the task succeeded"; neither substitutes for the other.
- An audit, incident review, or evaluation report needs a reviewable trajectory evidence verdict.

## Output Format Options

- Default to Markdown plus `ATJ-##` contracts; tables or JSON keep the same fields.
- Verdicts: `TRUSTWORTHY`, `PARTIAL`, `UNTRUSTWORTHY`, `INCONCLUSIVE`.

## How to Use

1. Read and follow `prompts/agent-trajectory-evaluation.md`.
2. Fix the run/task identity, trajectory source, collection method, time window, and intended use.
3. Check steps, tool calls, arguments, results, errors/retries, authorization, and side effects for completeness and order.
4. Compare the trajectory with artifacts/state/reports and mark missing, contradictory, or unattributable parts.
5. Return the `ATJ-##` verdict, confidence, gaps, and use boundary; do not judge task success, execute, or edit the trajectory.

## Reference Files

- Always read `prompts/agent-trajectory-evaluation.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.

## Domain Execution Essentials

1. **Identity first:** without run_id, task, model/Prompt/tool versions, commit, time, and collector, the trajectory is unattributable and at best `INCONCLUSIVE`.
2. **Causal order:** use parent/step/sequence and observations; concurrency is not a forced total order.
3. **Tool evidence:** record tool name, arguments (masked), result/error, retries, and authorization; "a tool was called" is not execution proof.
4. **Consistency:** compare with artifacts, state, reports, and test results; record contradictions side by side.
5. **Use boundary:** `TRUSTWORTHY` means usable for that purpose, not task success, model capability, or production reliability.

## Core Constraints

- Evaluate the trajectory only; do not run the agent, edit the trajectory, replay side-effecting actions, or approve release.
- Never invent steps, tool calls, arguments, results, times, or run identity.
- Mask arguments and results; never record real credentials, personal data, or production secrets.
- Insufficient evidence is `INCONCLUSIVE`/`PARTIAL`; never default to `TRUSTWORTHY`.

## Delivery Checklist

- [ ] Trajectory identity, source, time window, and intended use are fixed.
- [ ] Steps, tool calls, results, errors/retries, authorization, and side effects are checked.
- [ ] Order, causality, consistency, and unattributable parts are stated.
- [ ] The verdict matches evidence strength, with gaps and follow-up.
- [ ] Trustworthiness is not written as task success, model capability, or release approval.

## Common Pitfalls

- Reading only the final answer and skipping tool calls and observations.
- Treating "there is a log" as a complete trajectory.
- Ignoring retries, skips, authorization, and side effects.
- Replacing task success or quality conclusions with trajectory completeness.

## Best Practices

- Drive the review with step/tool/observation/authorization columns.
- Bind every conclusion to a step ID and source.
- Keep task-outcome evaluation and trajectory evaluation independent, then report them side by side.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/agent-trajectory-evaluation.md](prompts/agent-trajectory-evaluation.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
