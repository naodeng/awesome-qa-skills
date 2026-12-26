# Test Execution Evidence Collection Prompt

Define and organize traceable evidence for a test run so provenance and integrity review have something to verify.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on run identity, commands, exit codes, logs, artifacts, environment, time, and redaction requirements.

## What to Do

1. Restate the run goal, scope, object, environment, and success criteria.
2. Fix the run identity: commit/tree, run_id, runner/tool versions, environment, time window, and trigger.
3. Capture evidence against the minimum coverage list, recording source, algorithm, state, and missing reason.
4. Mark failures, timeouts, cancellations, environment errors, and cleanup.
5. By default, deliver the complete `TEC-##` manifest and handoff inline in the final response. Create a file only when the user explicitly requests one; never substitute a filename or claim of file creation for the manifest contents. Do not judge pass/fail.

## Execution Rules

- Collect and organize only; do not execute tests, edit code, or make provenance/integrity conclusions.
- A missing exit code, run identity, or artifact hash makes the state `INCOMPLETE`; never call it complete.
- Never invent logs, hashes, times, environments, or run identity.
- Mask sensitive data first; never collect real credentials, personal data, or production secrets.
- Keep facts, inferences, missing items, and collection actions separate.

## Domain Operations and Decisions

1. Run identity: commit, tree, run_id, runner version, model/tool versions, environment, start/end time, trigger or CI job.
2. Commands: actual command, working directory, arguments, environment variable names (values masked), timeout, and retries.
3. Results: exit code, signal, stdout/stderr locations, failed cases, JUnit/JSON report.
4. Artifacts: screenshots, traces, videos, coverage, log bundles; record path, size, SHA-256, and generation time.
5. Environment: OS, dependency lock, container image, network/external services, data version, and cleanup.
6. Gaps: mark each item MISSING/NOT_APPLICABLE with impact on review and the smallest collection action.

## Minimum Coverage Checklist

- Run identity, commands, exit codes, stdout/stderr
- Artifact paths and hashes, environment, time window
- Failure/timeout/cancellation/cleanup evidence
- Redaction, access scope, retention
- Missing items, impact, collection action, handoff

## Output

Provide the complete manifest inline by default and do not create a file. If the user explicitly requests an artifact file, create it and still summarize the manifest and link its location in the response.

### 1. Task Understanding and Scope

### 2. Input Audit

### 3. `TEC-##` Collection Manifest

Each entry includes at least: evidence ID, run identity, evidence type, source/path, command and exit code, hash and algorithm, time, environment, state (CAPTURED/MISSING/NOT_APPLICABLE), missing impact, redaction/retention, handoff.

### 4. Gaps and Follow-up Collection

### 5. Human Decisions

Keep facts, inferences, missing items, and pending decisions visible.

## Quality Requirements

- The manifest lets another person reproduce the run or at least attribute its result.
- Missing exit codes, identity, or hashes are not written as complete.
- Failure evidence is not cleaned into an all-green story.
- Collection is not an executed pass or release conclusion.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Bind each run to its command, exit code, environment and artifact hash; preserve the run status and mark incomplete evidence when artifacts are missing.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
