---
name: evaluation-harness-design
description: Use this skill when an evaluation harness must be designed or reviewed for task interface, environment, budget, evaluator contract, runner, isolated reset, timeout, logging, and error taxonomy so runs stay independent and framework-neutral; triggers include evaluation harness design, harness review, 评估 Harness 设计, and 评测执行器设计.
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

# Evaluation Harness Design

## When to Use

- You need to design or review an evaluation harness: task interface, environment, budget, evaluator contract, runner, isolated reset, timeout, logging, and error taxonomy.
- You need to decide whether each run starts from an independent initial state and whether state from a previous task leaks into the next one.
- You need to map the evaluator contract to runner behavior without locking into one evaluation framework.
- You need to separate "the harness runs" from "the harness yields trustworthy, reproducible evaluation evidence".

## Output Format Options

- Default to Markdown plus `EHD-##` finding contracts; tables or JSON keep the same fields.
- Verdicts: `SOUND`, `PARTIAL`, `UNSOUND`, `INCONCLUSIVE`.
- When execution, live runs, or adoption overreach is refused, use `NOT_RUN` and never fabricate a verdict.

## How to Use

1. Read and follow `prompts/evaluation-harness-design.md`.
2. Fix the task interface, environment, budget, evaluator contract, and harness version.
3. Check the runner execution model, isolated reset, timeout, logging, and error taxonomy across success, failure, timeout, and interruption paths.
4. Check cross-task state leakage; any uncleared prior state blocks the run.
5. Return the `EHD-##` verdict, evidence, gaps, and minimum corrections; do not execute evaluations, run frameworks, or approve adoption.

## Reference Files

- Always read `prompts/evaluation-harness-design.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when those paths exist and the task needs them; do not assume absent assets.

## Domain Execution Essentials

1. **Task interface:** inputs, outputs, invocation, failure semantics, and acceptance signal must agree; a vague interface makes the evaluator contract unenforceable.
2. **Environment and budget:** pin image/dependencies, resources, concurrency, and the token/time/cost budget; environment drift and over-budget runs need stop conditions.
3. **Evaluator contract:** evaluator input, output schema, decision order, abstention, and error handling are explicit; the runner calls only through the contract.
4. **Isolated reset:** reset filesystem, processes, caches, databases, network sessions, and tool state before each task; reused state counts as contamination.
5. **Timeout and logs:** every step has a timeout, exit, and cleanup; logs capture input references, commands, timestamps, exit codes, error class, and artifact references.
6. **Error taxonomy:** separate task, evaluator, data, environment, tool, and unknown failures; unknown is never attributed to the system under test.
7. **No framework lock-in:** describe contracts and behavior, not one framework's API; allow adapters and never hard-code the implementation.

## Core Constraints

- Design or review the harness only; do not execute evaluations, run real tasks, edit code or environments, or approve adoption.
- Prior task state leakage (leftover files, processes, caches, databases, credentials, or sessions) blocks the run and can never be `SOUND`.
- Without isolated reset, timeout, logging, or error taxonomy, the ceiling is `PARTIAL`; a missing critical item is `UNSOUND`.
- Do not lock into a specific evaluation framework, invent run records, or cite outputs that were not supplied.
- For production, privacy, or security data, use isolated environments and masked inputs.

## Delivery Checklist

- [ ] Task interface, environment, budget, evaluator contract, and harness version are fixed.
- [ ] Runner, isolated reset, timeout, logging, and error taxonomy are checked item by item.
- [ ] Cross-task state leakage is checked; a leaking run is blocked.
- [ ] The verdict matches evidence, with gaps and minimum corrections.
- [ ] Harness design is not written as evaluation results, task success, or adoption approval.

## Common Pitfalls

- Treating "the evaluation script runs" as a valid harness design.
- Resetting the working directory but leaving processes, caches, databases, or sessions behind.
- Defining the evaluator contract only for the success path, with no abstention, timeout, or error.
- Using the latest run output as evaluation evidence while ignoring harness-level errors.

## Best Practices

- Review along task interface → environment → budget → evaluator contract → runner → isolation/timeout/logs → error taxonomy.
- Snapshot the state baseline before each run and diff residue after it.
- Let a third party replay the run path from the same contract and logs.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/evaluation-harness-design.md](prompts/evaluation-harness-design.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
