---
name: test-result-provenance-review
description: Use this skill when test results, logs, or artifacts must be checked against the claimed commit, run, environment, time, and hash; triggers include test result provenance review, artifact provenance check, 测试结果来源核验, and 执行证据溯源.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.6"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# Test Result Provenance Review

## When to Use

- A test report, log, or artifact is used to prove a commit, version, or environment and must be checked for belonging to that run.
- An old-commit log may be presented as the new version, a run_id does not match, an artifact was replaced, or time/environment is inconsistent.
- Hashes, signatures, CI job, runner version, and trigger need to be bound to each other.
- Before a report or release review, "the source is trustworthy" must be separated from "the result passed".

## Output Format Options

- Default to Markdown plus `TPR-##` contracts; tables or JSON keep the same fields and verdict enums.
- Verdicts: `PROVEN`, `STALE`, `UNBOUND`, `MISMATCH`, `INCONCLUSIVE`.

## How to Use

1. Read and follow `prompts/test-result-provenance-review.md`.
2. Fix the claim: which result proves which commit/tree, run, environment, and time window.
3. Check artifact hash, run_id, commit/tree, CI job, runner version, time, and environment.
4. Return `PROVEN` / `STALE` / `UNBOUND` / `MISMATCH` / `INCONCLUSIVE` with evidence and limitations.
5. Verify provenance only; do not judge test pass, execute tests, or make an integrity verdict.

## Reference Files

- Always read `prompts/test-result-provenance-review.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.

## Domain Execution Essentials

1. **Fix the claim first:** without "which result proves which commit/environment", matching cannot be judged.
2. **Hash first:** recompute when possible and record the algorithm; otherwise `UNBOUND` or `INCONCLUSIVE`.
3. **Old commit is STALE:** a green log from an older commit/tree cannot prove the current version.
4. **Identity consistency:** run_id, CI job, runner, environment, and time window each matter; state the impact of any mismatch.
5. **Provenance only:** a trustworthy source is not a valid result, effective assertion, or release approval.

## Core Constraints

- Do not execute tests, modify artifacts, judge PASS/FAIL, or make integrity or release decisions.
- Never invent hashes, commits, run_ids, times, or environments.
- When artifacts are unreadable or hashes cannot be recomputed, use `UNBOUND`/`INCONCLUSIVE`; never default to `PROVEN`.
- For production, privacy, or security work, use masked artifacts and least privilege.

## Delivery Checklist

- [ ] Claim, target commit/tree, run, environment, and time window are explicit.
- [ ] Hash, run_id, CI job, runner, time, and environment are checked item by item.
- [ ] Old commit, hash mismatch, and missing identity map to STALE/MISMATCH/UNBOUND.
- [ ] `PROVEN` is not written as a passed test or release approval.
- [ ] Residual uncertainty and the smallest follow-up are stated.

## Common Pitfalls

- Treating a report title or screenshot as belonging to the current version.
- Checking file existence without a hash.
- Accepting an old commit's green log as current evidence.
- Extending provenance to test effectiveness or release.

## Best Practices

- Bind evidence with commit + run_id + hash + time window.
- Judge each claim separately; do not collapse everything into "trustworthy".
- Let integrity review consume `TPR-##` without re-verifying provenance.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/test-result-provenance-review.md](prompts/test-result-provenance-review.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
