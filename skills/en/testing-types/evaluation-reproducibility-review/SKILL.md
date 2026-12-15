---
name: evaluation-reproducibility-review
description: Use this skill when an evaluation run's reproducibility must be reviewed from its run manifest, pinned versions, environment, seeds, commands, artifacts, and independent rerun evidence, with differences and uncontrollable factors reported; triggers include evaluation reproducibility review, rerun verification, 评估可复现性评审, and 复跑核验.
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

# Evaluation Reproducibility Review

## When to Use

- You need to decide whether an evaluation run and its conclusion can be rerun or re-checked by a third party under identical conditions.
- You need to review whether the run manifest, pinned versions, environment, seeds, commands, artifacts, and independent rerun evidence are sufficient.
- You need to report differences, variance, and uncontrollable factors between runs instead of a single-run result.
- You need to separate "reproducible" from "metric met", "task succeeded", and "release approved", and stop treating a single run as a stable conclusion.

## Output Format Options

- Default to Markdown plus `ERR-##` finding contracts; tables or JSON keep the same fields.
- Verdicts: `REPRODUCIBLE`, `PARTIAL`, `NON_REPRODUCIBLE`, `INCONCLUSIVE`.
- Use `NOT_RUN` when refusing to execute, rerun, or approve release; never fabricate a verdict.
- A single run is never sufficient for `REPRODUCIBLE`.

## How to Use

1. Read and follow `prompts/evaluation-reproducibility-review.md`.
2. Fix the run identity: task, model and immutable version, prompt/template version, tools and harness, data and hashes, configuration, environment, seed, repeat count, and tolerance.
3. Check the manifest, pinned versions, environment, seeds, commands, artifacts, and independent rerun evidence.
4. Classify differences (expected nondeterminism, environment or version drift, data/code change, unexplained) and compare them with the pre-declared tolerance and equivalence criteria.
5. Return the `ERR-##` verdict, evidence, differences, gaps, and minimum rerun plan; do not execute, rerun, edit data, or approve release.

## Reference Files

- Always read `prompts/evaluation-reproducibility-review.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when those paths exist and the task needs them; do not assume absent assets.

## Domain Execution Essentials

1. **Run identity:** run_id, code commit, model ID and immutable version, prompt/template version, tool/harness/evaluator versions, data version and content hash, and configuration hash are all required; if the model version is unidentifiable, the conclusion is capped.
2. **Manifest:** the manifest records versions, commands, parameters, environment summary, artifact hashes, and run time, and must agree with the actual run record.
3. **Pinned environment:** image digest, dependency lock, OS and driver, region and endpoint, feature flags, and cache state; any unpinned condition is an uncontrollable factor.
4. **Seeds and repeats:** state the seed strategy (fixed seed or per-run seed), repeat count, independence, and observation method; one run does not prove stability.
5. **Executable commands:** working directory, environment variable placeholders, parameters, and order must let a third party rerun; never embed real secrets.
6. **Complete artifacts:** inputs, raw outputs, logs, sample-level scores, aggregate metrics, hashes, and retention location; without artifacts the run cannot be re-checked.
7. **Independent rerun:** a non-author reruns under identical conditions, or an independent third party verifies the rerun conditions; declare tolerance and equivalence criteria first, then report item-by-item differences.
8. **Difference classes:** expected nondeterminism, uncontrollable drift, and unexplained differences are reported separately; `REPRODUCIBLE` covers only the declared conditions and tolerance.
9. **No overreach:** reproducible is not metric met, task success, or release approval, and token-for-token equality is never promised.

## Core Constraints

- Review reproducibility only; do not execute evaluations, rerun, edit inputs/configuration/logs, or approve release.
- A single run, a missing manifest, missing version identity, or missing independent rerun evidence caps the result at `INCONCLUSIVE`; never return `REPRODUCIBLE`.
- Unidentifiable or drifted model/prompt/data/environment versions must explicitly limit the conclusion.
- Tolerance and output equivalence criteria are declared before results are seen and never relaxed afterwards.
- Never invent versions, hashes, seeds, repeat counts, commands, artifacts, or rerun results; mask sensitive values.
- When refusing execution, rerun, or release overreach, keep `NOT_RUN` and the Human decision boundary.

## Delivery Checklist

- [ ] Run identity, versions, data hashes, configuration, environment, seed, repeat count, and tolerance are fixed.
- [ ] Manifest, commands, artifacts, and independent rerun evidence are checked item by item.
- [ ] A single run is not presented as reproducibility evidence.
- [ ] Differences are classified and compared with the pre-declared tolerance and equivalence criteria.
- [ ] The verdict matches evidence and is not written as metric met, task success, or release approval.

## Common Pitfalls

- Proving reproducibility with one successful run.
- Pinning only the model name, not the version, data hash, environment, or seed.
- Calling a run reproducible while the manifest disagrees with the commands or artifacts.
- Relaxing tolerance or equivalence criteria after the rerun to make it "pass".
- Writing reproducibility as a release conclusion.

## Best Practices

- Review along manifest → versions → environment → seeds → commands → artifacts → independent rerun → differences.
- Freeze equivalence criteria, tolerance, and difference classes before the rerun.
- Have a third party re-check the verdict against the same manifest and commands.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/evaluation-reproducibility-review.md](prompts/evaluation-reproducibility-review.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
