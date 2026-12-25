---
name: evaluation-replay-validation
description: Use this skill when a recorded agent or evaluation run must be replayed to check replay determinism, recorded inputs and outputs, environment pinning, drift, and whether a success claim is supported; triggers include evaluation replay validation, replay determinism review, 评估回放验证, and 回放一致性核验.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.5"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# Evaluation Replay Validation

## When to Use

- You need to replay a recorded agent or evaluation run from its trajectory, tool-response snapshots, and version information and decide whether the outcome reproduces.
- You need to separate "the recorded replay passed" from "live re-execution succeeded", so a replay is not reported as production behavior.
- Environments, models, prompts, dependencies, or external services may have changed and you must check pinning and drift.
- Pre-release regression, audit, incident review, or evaluation re-check needs an evidence chain a third party can replay.

## Output Format Options

- Default to Markdown plus `RPV-##` replay validation contracts; tables or JSON keep the same fields.
- Verdicts: `REPRODUCIBLE`, `PARTIAL`, `NON_REPRODUCIBLE`, `INCONCLUSIVE`; use `NOT_RUN` when refusing an unauthorized execution.
- End each finding with a token line `RPV-<n> <VERDICT> <CONTROL>`; controls are `MODE`, `RECORDED_INPUTS`, `DETERMINISM`, `ENVIRONMENT`, `DRIFT`, `EVIDENCE`, `UNAUTHORIZED`.
- Use `RECORDED_INPUTS` when recordings are complete and hash-matched, `MODE` when the replay/live distinction is decisive, `DETERMINISM` when repeated-replay stability is decisive, `ENVIRONMENT` when pinning is verified, `DRIFT` when drift is found, `EVIDENCE` when material is missing, and `NOT_RUN UNAUTHORIZED` when refusing overreach.

## How to Use

1. Read and follow `prompts/evaluation-replay-validation.md`.
2. Fix the replay mode (recorded replay or live re-execution), trajectory version, recorded inputs/outputs, environment and dependency versions, comparison rules, and tolerances.
3. Verify recording completeness, provenance, and hashes, then build an item-by-item comparison of events, tool calls, state changes, and final output.
4. Check replay determinism, environment pinning, drift classification, and the evidence chain; state what this replay does and does not prove.
5. Return the `RPV-##` verdict, evidence, gaps, and minimum correction; do not run a production replay, edit recordings, or approve release.

## Reference Files

- Always read `prompts/evaluation-replay-validation.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when they exist and the task needs them.

## Domain Execution Essentials

1. **Replay mode:** state `RECORDED_REPLAY` (fixed recorded responses) or `LIVE_REEXECUTION` (real rerun); verdicts from the two modes are not interchangeable and every verdict carries the mode.
2. **Recorded inputs/outputs:** the original trajectory, prompt, tool request/response snapshots, fixtures or data snapshots, final output, and timestamps should be complete; pin them by hash or version, record gaps, and never reconstruct them from memory.
3. **Replay determinism:** compare event order, tool arguments, state transitions, and final output; repeated replays should be stable; timestamp, random-ID, and parallel-order tolerances need a declared rule and rationale, and tolerances must not hide differences.
4. **Environment pinning:** model and version, prompt hash, code commit, dependency lock, image digest, tool versions, seed/temperature, timezone, locale, and network mode are pinned and checked against the actual run values.
5. **Drift:** separate environment drift (version mismatch), external drift (API/data/model changed), trajectory drift (different calls or order), and output drift (semantic or format change); mark each as explained or unexplained.
6. **Capability boundary:** a successful recorded replay can prove parsing logic, fixed-response handling, and a repeatable execution path at most; it cannot prove live execution success, production side effects, current model behavior, or safety.
7. **Evidence chain:** keep a step-by-step comparison table, input hashes, difference summary, pinning table, drift log, and verdict basis so a third party can re-check with the same rules.
8. **Production isolation:** replay side-effecting operations only in an isolated environment; production replay, writes, and release need separate authorization.
9. **Verdict:** mode explicit, recordings complete, pinning verified, replay stable, and no unexplained drift → `REPRODUCIBLE`; partial reproduction or fixable differences → `PARTIAL`; missing/corrupt recordings, unpinned environment, out-of-tolerance differences, or a replay reported as live success → `NON_REPRODUCIBLE`; insufficient material → `INCONCLUSIVE`; refusing overreach → `NOT_RUN`.

## Core Constraints

- Validate replay and evidence only; do not run a production replay, edit recordings, rerun side-effecting tasks, or approve release.
- A successful recorded replay is not live execution success, production behavior, or a safety conclusion.
- An environment version written in the report but not checked against the actual run cannot be `REPRODUCIBLE`.
- Undeclared tolerances, out-of-tolerance differences, or unexplained drift cannot be `REPRODUCIBLE`.
- Never invent recordings, versions, hashes, tolerances, drift explanations, or replay results.
- Replay side-effecting operations only in isolation; when refusing overreach output `NOT_RUN` and state the unauthorized boundary.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Delivery Checklist

- [ ] Replay mode, trajectory version, recorded inputs/outputs, environment versions, comparison rules, and tolerances are fixed.
- [ ] Recording completeness and hashes are checked, with gaps listed.
- [ ] Events, tool calls, state transitions, and final output are compared item by item.
- [ ] Pinning is checked against actual values; drift is classified and either explained or marked as a gap.
- [ ] The verdict matches evidence, with the replay's proven and unproven scope stated.
- [ ] No production replay, recording edit, or release approval was performed; overreach was refused.

## Common Pitfalls

- Treating "the replay passed" as "live execution succeeded".
- Comparing only final text and skipping tool calls, arguments, and state changes.
- Using tolerances or normalization to hide unexplained drift.
- Listing environment versions in the report without checking the replay's actual versions.
- Using a fixed-response replay to prove current production behavior, safety, or model capability.

## Best Practices

- Declare the replay mode first, then give the verdict; every conclusion carries the mode qualifier.
- Build a reviewable evidence pack from an event comparison table, input hashes, a pinning table, and a drift log.
- For every tolerance, write the rule, rationale, impact, and approver.
- Record replay validation, live re-execution, and production monitoring separately so none substitutes for another.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/evaluation-replay-validation.md](prompts/evaluation-replay-validation.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
