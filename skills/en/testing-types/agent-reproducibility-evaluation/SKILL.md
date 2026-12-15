---
name: agent-reproducibility-evaluation
description: Use this skill when an agent run must be assessed for reproducibility under stated conditions (pinned model/Prompt/tool versions, seed, environment, inputs, repeats, variance, and output equivalence); triggers include agent reproducibility evaluation, run reproducibility review, Agent 可复现性评估, and 可复现性.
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

# Agent Reproducibility Evaluation

## When to Use

- You need to decide whether an agent run can be reproduced under stated conditions (same model/Prompt/tool versions, seed, environment, and inputs).
- You need to check run identity: model, Prompt, tool versions, seed, environment, inputs, sampling parameters, and dependency versions.
- You need to design or review repeat counts, variance metrics, tolerance, and output equivalence criteria.
- You need to separate "reproducible" from "task success", "trajectory trust", and "execution"; none substitutes for another.

## Output Format Options

- Default to Markdown plus `ARE-##` finding contracts; tables or JSON keep the same fields.
- Verdicts: `REPRODUCIBLE`, `PARTIAL`, `NON_REPRODUCIBLE`, `INCONCLUSIVE`.
- When execution, rerun, or release overreach is refused, use `NOT_RUN` and never fabricate a verdict.

## How to Use

1. Read and follow `prompts/agent-reproducibility-evaluation.md`.
2. Fix the reproduction goal, allowed conditions (model/Prompt/tool versions, seed, environment, inputs, sampling parameters, repeats, tolerance), and evidence sources.
3. Build a run-identity and repeat inventory; check identity consistency, environment pinning, input pinning, seed/sampling policy, and observation method.
4. Compare repeated outputs/behavior against the pre-declared equivalence criteria and variance metrics; if the criteria are missing, propose them and mark them pending confirmation.
5. Return the `ARE-##` verdict, evidence, variance, gaps, and minimum reproduction steps; do not execute, rerun, or edit inputs.

## Reference Files

- Always read `prompts/agent-reproducibility-evaluation.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when those paths exist and the task needs them; do not assume absent assets.

## Domain Execution Essentials

1. **Pinnable identity:** run_id, model version, Prompt version, tool version, code commit, seed, sampling parameters, environment image/dependencies, and input-set version are all required; when missing, the ceiling is `INCONCLUSIVE`.
2. **Replayable conditions:** environment, dependencies, input data, configuration, tool permissions, and external service state must be pinned; any unpinned condition is a variance source.
3. **Repeats and variance:** state repeat count, independence, per-run seed, and observation method; measure variance with declared metrics, never one run as stability.
4. **Equivalence criteria:** declare output equivalence first (exact match, field-level, semantic equivalence, tolerance band, distribution metric); never tune it to the result afterwards.
5. **Non-determinism sources:** model sampling, temperature/randomness, time, concurrency, external dependencies, tool-version drift, and caching; separate explainable variance from non-reproducible failure.
6. **No overreach:** `REPRODUCIBLE` means the run reproduces under those conditions, not task success, trajectory trust, or execution passing.

## Core Constraints

- Evaluate reproducibility only; do not execute, rerun the agent, edit inputs/configuration/logs, or approve release.
- Never invent run identity, seeds, repeat counts, variance, outputs, or equivalence results.
- With insufficient evidence (single run, no run identity, no repeats, no equivalence criteria), return `INCONCLUSIVE`; never default to `REPRODUCIBLE`.
- For production, privacy, or security work, use masked inputs and isolated environments; never record real credentials, personal data, or production secrets.
- When refusing execution/rerun/release overreach, keep `NOT_RUN` and the Human decision boundary.

## Delivery Checklist

- [ ] Reproduction goal, allowed conditions, evidence sources, and use boundary are fixed.
- [ ] Run identity (model/Prompt/tool versions, seed, environment, inputs, commit) is checked item by item.
- [ ] Repeat count, independence, variance metrics, and output equivalence criteria are declared.
- [ ] Variance, non-determinism sources, and non-reproducible evidence are listed separately; no single run is used as proof.
- [ ] The verdict matches evidence; `INCONCLUSIVE`/`NOT_RUN` are used correctly and not written as task success or release approval.

## Common Pitfalls

- Using one successful run to prove reproducibility.
- Pinning Prompt only, not model/tool versions, seed, or environment.
- Loosening equivalence criteria after seeing results so they "reproduce".
- Treating reproducibility as task success, trajectory trust, or authorization to execute.

## Best Practices

- Drive the evaluation with a conditions → repeats → variance → equivalence → verdict matrix.
- Freeze equivalence criteria and tolerance before runs, and record versioned configuration hashes.
- Let a third party re-check the verdict from the same condition list and equivalence criteria.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/agent-reproducibility-evaluation.md](prompts/agent-reproducibility-evaluation.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
