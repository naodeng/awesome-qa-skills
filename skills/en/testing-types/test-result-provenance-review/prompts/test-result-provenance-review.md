# Test Result Provenance Review Prompt

Verify whether test results, logs, or artifacts belong to the claimed commit, run, environment, and time window. Judge provenance only, not test effectiveness.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the claim, target commit/tree, run_id, CI job, runner version, environment, time, and artifact hash.

## What to Do

1. Restate which result is being used to prove which version/environment claim.
2. Build the identity baseline: commit, tree, run_id, CI job, runner, environment, time window, trigger.
3. Check artifact hash, run_id, commit/tree, time, environment, and signature/origin.
4. Return `PROVEN`, `STALE`, `UNBOUND`, `MISMATCH`, or `INCONCLUSIVE` with evidence and limitations.
5. State the smallest follow-up; never upgrade provenance to a test pass or release approval.

## Execution Rules

- Verify provenance only; do not execute tests, modify artifacts, or judge PASS/FAIL.
- Recompute hashes when possible and record the algorithm; without recomputation, `PROVEN` is not allowed.
- A log from an older commit/tree is `STALE`, even if it says passed.
- A mismatch in run_id, CI job, runner, environment, or time must be explained and mapped to a verdict.
- Never invent hashes, commits, run_ids, times, environments, or signatures.
- Keep facts, inferences, gaps, and verdicts separate; release judgment belongs to a Human.

## Domain Operations and Decisions

1. Fix the claim: result object, target version, environment, time window, and purpose (report, release, regression).
2. Hash check: algorithm, expected value, actual value, recomputation location; a mismatch is `MISMATCH`.
3. Run identity: run_id, CI job, runner version, trigger, start/end time against the claim.
4. Version binding: commit/tree must be the target; older is `STALE`, indeterminate is `UNBOUND`.
5. Environment and data: OS, dependency lock, container image, external services, data version.
6. Integrity hints: reverse timestamps, truncated logs, abnormal mtime, or size jumps are leads, not proof of tampering.
7. Verdict and limits: unreadable or missing identity is `INCONCLUSIVE`; give the smallest follow-up.

## Minimum Coverage Checklist

- Claim, target commit/tree, run_id, environment, time window
- Hash algorithm and expected/actual values
- CI job, runner, trigger
- Version, environment, and data consistency
- Verdict, confidence, limitations, follow-up

## Output

### 1. Claim and Scope
### 2. Input Audit
### 3. `TPR-##` Provenance Contract

Each entry includes at least: claim, target version/environment, artifact path, hash algorithm and result, run_id/CI job, time, environment, verdict, confidence, evidence, limitations, follow-up.

### 4. Mismatches and Follow-up
### 5. Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The verdict answers "does this artifact belong to this run", not "is the test effective".
- Old commit, hash mismatch, and missing identity map to STALE/MISMATCH/UNBOUND.
- `PROVEN` is not extended to pass, coverage, or release approval.
- Let integrity review consume `TPR-##` directly.
