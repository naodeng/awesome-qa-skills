---
name: test-execution-evidence-collection
description: Use this skill when a test run must produce traceable evidence such as commands, exit codes, logs, artifacts, hashes, environment, and run identity; triggers include test execution evidence collection, evidence manifest, 测试执行证据采集, and 执行证据清单.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.9"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# Test Execution Evidence Collection

## When to Use

- A test run has executed or is about to execute and the minimum reviewable evidence must be defined.
- CI logs, exit codes, artifacts, environment, or run identity are missing, so results cannot be attributed.
- You need a shared manifest before provenance review and integrity review, not reconstructed logs afterward.
- Redaction, retention, and failure/timeout evidence must be decided at collection time.

## Output Format Options

- Default to a Markdown checklist plus `TEC-##` contracts.
- When the user requests CSV, JSON, or ticket fields, preserve the same fields, states, and missing items.
- Before machine consumption, confirm field enums, hash algorithm, and redaction rules.

## How to Use

1. Read and follow `prompts/test-execution-evidence-collection.md`.
2. Fix the run identity: commit/tree, runner/tool versions, environment, time window, and trigger.
3. Capture commands, exit codes, stdout/stderr, artifacts and hashes, environment, cleanup, and failure evidence.
4. Mark missing items with reason and impact; a missing exit code, run identity, or artifact hash is not complete.
5. By default, deliver the complete `TEC-##` manifest and handoff inline in the final response. Create a file only when the user explicitly requests one; never substitute a filename or claim of file creation for the manifest contents. Do not execute tests, judge pass/fail, or verify provenance.

## Reference Files

- Always read `prompts/test-execution-evidence-collection.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.

## Domain Execution Essentials

1. **Identity before logs:** Without commit/tree, run_id, runner version, environment, and time window, logs cannot be bound to this run.
2. **Commands and exit codes:** Record the actual command, working directory, exit code, and signal; logs without an exit code are `INCOMPLETE`.
3. **Artifact hashes:** Hash reports, screenshots, traces, and JUnit/JSON results and record the algorithm; without a hash, provenance is unverifiable.
4. **Failures and interruptions are evidence:** Keep raw output for timeouts, environment errors, cancellations, and fixture failures; "failed" alone is insufficient.
5. **Redaction and retention:** Define sensitive fields, masking, access scope, and retention before collection; never collect real credentials or personal data.

## Core Constraints

- Define and organize collection only; do not execute tests, edit code, judge PASS/FAIL, or make provenance/integrity conclusions.
- Never invent logs, exit codes, hashes, environments, or run identity; missing items are `MISSING` with impact.
- Stale or unattributed artifacts stay pending review and are not evidence of this run.
- For production, privacy, or security work, use masking, least privilege, and isolation.

## Delivery Checklist

- [ ] Run identity, commands, exit codes, logs, artifact hashes, environment, and time window are covered or marked missing.
- [ ] Failure, timeout, cancellation, and cleanup evidence is retained.
- [ ] Redaction, access scope, and retention are stated.
- [ ] Every missing item has a reason, impact, and smallest collection action.
- [ ] The manifest is not presented as an executed pass or release conclusion.

## Common Pitfalls

- Saving only a console summary without commands, exit codes, or raw artifacts.
- Replacing a failed run's log with a newer successful run.
- Keeping artifacts without hashes, so later modification cannot be detected.
- Deleting failure output to make the evidence look clean.

## Best Practices

- Define the manifest before the run.
- Bind logs and artifacts with run_id + commit + hash.
- Let provenance and integrity review consume `TEC-##` without re-guessing the collection contract.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/test-execution-evidence-collection.md](prompts/test-execution-evidence-collection.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
