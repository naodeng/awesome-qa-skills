---
name: test-environment-readiness-review
description: Use this skill when a test environment must be reviewed for configuration, version, data, access, monitoring, and reset readiness before a test run; triggers include test environment readiness review, environment readiness, 测试环境就绪评审, and 环境就绪检查.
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

# Test Environment Readiness Review

## When to Use

- You must decide whether a target environment can support a test run, regression, load test, or release verification.
- The environment spans configuration, version, data, access, monitoring, and reset concerns that each need evidence and blockers.
- You need to separate "the environment starts" from "the environment can produce trustworthy results for this test".
- An environment change, migration, permission update, data refresh, or dependency upgrade requires a fresh readiness decision.

## Output Format Options

- Default to Markdown plus `TER-##` readiness contracts; tables or JSON keep the same fields and verdicts.
- Verdicts: `READY`, `PARTIAL`, `NOT_READY`, `INCONCLUSIVE`.
- Blocker levels: `BLOCKED` (cannot execute), `DEGRADED` (can execute but conclusions are limited), `NONE`.

## How to Use

1. Read and follow `prompts/test-environment-readiness-review.md`.
2. Fix the system under test, test type, target environment, time window, allowed actions, and success criteria.
3. Collect evidence and decide readiness for configuration, version, data, access, monitoring, and reset.
4. Summarize blockers, degraded areas, unverified items, owners, and the minimum fix; return the `TER-##` verdict with a concrete ID such as `TER-01`, even when the verdict is `INCONCLUSIVE`.
5. Review readiness only; do not modify the environment, execute tests, or approve release.

## Reference Files

- Always read `prompts/test-environment-readiness-review.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, or `scripts/` only when those directories exist and the task needs them; never assume missing assets.

## Domain Execution Essentials

1. **Verifiable configuration:** environment variables, feature flags, service endpoints, timeouts, retries, and quotas need expected and observed values; "configured" alone is not evidence.
2. **Traceable versions:** application build, database schema, dependency versions, configuration hash, and data snapshot must be locatable; a test/target version mismatch is explicit.
3. **Data readiness:** seed data, fixtures, accounts, volume, isolation, and masking must match the test scenario; production data never enters a test environment without authorization.
4. **Access readiness:** identity, roles, permissions, credential references, network routes, certificates, and callbacks must be verifiable; cite credential locations, never plaintext secrets.
5. **Observability:** logs, metrics, traces, error capture, alert routing, and correlation IDs must cover this run; without observability, failures cannot be attributed.
6. **Resettable state:** cleanup scripts, snapshot restore, idempotent reruns, and concurrency isolation are checked; an environment that cannot reset contaminates later results.
7. **Evidence and blockers:** an unreachable critical dependency, missing permission, unmasked data, or impossible reset is a blocker or degradation and cannot be offset by other passing dimensions.

## Core Constraints

- Perform a static readiness review only; do not connect to, modify, or deploy the environment and do not execute tests or load.
- Never invent probe results, versions, permissions, data state, monitoring captures, or reset capability.
- Missing required evidence without a confirmed failure yields `INCONCLUSIVE`; `NOT_READY` requires a confirmed blocker or unmet requirement, never an assumption that the environment is "usually available".
- Every review, including a brief response to incomplete input, must include at least one concrete `TER-##` ID and its finding.
- Keep real keys, tokens, cookies, connection strings, and personal data out of the output; cite credential locations and masked evidence only.
- A verdict is not execution authorization, release approval, or permission to change production.

## Delivery Checklist

- [ ] System under test, test type, target environment, time window, and success criteria are fixed.
- [ ] Configuration, version, data, access, monitoring, and reset each have expectation, evidence, and verdict.
- [ ] Blockers, degradations, unverified items, owners, and minimum fixes are listed.
- [ ] The verdict matches evidence, and critical dependency failures map to `NOT_READY` or `BLOCKED`.
- [ ] Readiness review is not written as an environment change, test execution, or release approval.

## Common Pitfalls

- Declaring the environment usable because a process is running.
- Using the test environment version in place of the target version and ignoring build or schema drift.
- Checking only a happy-path account and skipping privilege checks, expired tokens, and callback addresses.
- Marking monitoring ready because dashboards exist, without alert routing or correlation IDs.
- Ignoring data reset so one run contaminates the next.

## Best Practices

- Drive the review with a dimension → expectation → evidence → verdict → blocker → owner matrix.
- Freeze an environment snapshot before execution and record capture time and identity.
- Probe critical dependencies repeatably and treat probe output as evidence, not verbal confirmation.
- Keep readiness review, test-result review, and release approval as separate records.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/test-environment-readiness-review.md](prompts/test-environment-readiness-review.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
