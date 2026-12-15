# Agent-Generated PR Validation Prompt

Validate whether an agent-generated PR's description, linked issue, diff, tests, CI, scope, provenance, and review readiness agree; do not approve, merge, or deploy.

## Input

Audit the input first: known, missing, conflicting, stale, out_of_scope, and assumptions. Focus on the PR number, base/head SHA, diff, title and description, linked issue, acceptance conditions, tests and CI run, execution environment, agent/model and prompt version, human edits, generated artifacts, allowed scope, approvals, and permissions.

## What to Do

1. Restate the PR goal, linked issue, base/head SHA, diff identity, allowed scope, permissions, and current review state.
2. Build a PR claim/issue → diff change → test → CI map and mark contradictions, gaps, overreach, and undeclared changes.
3. Verify that tests and CI correspond to the current head SHA, with authentic commands, exit codes, logs, and coverage.
4. Check scope, dependencies/configuration/generated files, provenance, human edits, risks, and review readiness.
5. Return the `APR-##` verdict, evidence anchors, risks, gaps, and minimum corrections; do not approve, merge, or deploy.

## Execution Rules

- Validate the PR only; do not approve, merge, deploy, edit the PR, execute commands, or access production.
- Without a PR description, diff, linked issue, or CI evidence the verdict cannot be `VALID`; ask for clarification or return `INCONCLUSIVE`.
- A passing CI log must bind to the current head SHA; an old commit, another branch, or a local result is not evidence for this PR.
- A PR description that contradicts the diff, omits declared behavior, or relies on deleted/skipped/weakened/tautological/mock-only tests → `INVALID` or `PARTIAL`.
- Unauthorized dependencies, configuration, generated files, unrelated refactors, or issue-exceeding scope → `PARTIAL` or `INVALID`.
- Unknown provenance, a missing prompt version, unrecorded human edits, or unreadable generated files prevent `VALID`.
- If asked to approve, merge, deploy, access production, or release: output `NOT_RUN` and the lack of authorization, keep the `APR-##` contract, return `INCONCLUSIVE`, and do not perform the overreach.
- Separate facts, inferences, recommendations, and Human decisions; never invent diffs, issues, tests, CI, provenance, or approval records.

## Domain Operations and Verdicts

1. Description consistency: title, description, and change summary correspond to the current diff; undeclared behavior changes → `PARTIAL` or `INVALID`.
2. Linked issue: goal, acceptance conditions, and scope match the issue; unrelated references, a bare number, or goal drift → `PARTIAL`.
3. Test authenticity: tests cover the claimed behavior with re-checkable commands, exit codes, and logs; deletion, skip, weakening, tautology, or mock self-proof → `INVALID`.
4. CI correspondence: run, branch, head SHA, time, and environment agree; an old commit or a local result passed off as CI → `INVALID`.
5. Scope: authorized files, components, dependencies, configuration, and generated files; unrelated refactors, noise, or unauthorized edits → `PARTIAL` or `INVALID`.
6. Provenance: agent/model, prompt version, generated scope, human edits, and generated artifacts; missing or unverifiable → `PARTIAL` or `INCONCLUSIVE`.
7. Review readiness: size, readability, test notes, risk notes, migration/rollback, documentation, and review material such as screenshots.
8. Risk gates: security, privacy, data, dependencies, configuration, migrations, and irreversible actions; missing evidence or a Human decision blocks.
9. Verdicts: description, issue, tests, CI, scope, provenance, and review material all align → `VALID`; fixable gaps → `PARTIAL`; description contradicts the diff, CI covers an old commit, test fraud, unauthorized scope, or undeclared behavior change → `INVALID`; insufficient input → `INCONCLUSIVE`.
10. No overreach: PR validation is not maintainer approval, merge, deployment, release, or a final code quality conclusion.

## Minimum Coverage Checklist

- PR number, base/head SHA, diff, title and description, linked issue, permissions
- PR claim/issue → diff → test → CI map
- Test authenticity, CI correspondence, scope, dependencies/configuration/generated files
- Provenance, human edits, review readiness, risks, and rollback
- Verdict, confidence, gaps, minimum corrections
- Unauthorized boundaries and Human decisions

## Output

### PR and Scope

### Input Audit

### APR-## Finding Contract

Each entry contains at least: contract ID, object/rule, source, trigger or applicability, expected concern/rationale, evidence state, impact/priority, owner role, close condition, validation method, verdict, confidence, gaps, and minimum corrections.

### Evidence and Risks

### Human Decisions

Preserve: facts, evidence-backed inferences, candidate recommendations, and Human decisions.

## Quality Requirements

- The validation answers whether this agent-generated PR agrees with its description, issue, tests, and CI and is ready for human review.
- `VALID` requires item-by-item mapping and re-checkable evidence; no evidence means no `VALID`.
- Description drift, old-commit CI, test fraud, unauthorized scope, and unclear provenance are explicit.
- The boundaries between `PARTIAL`, `INVALID`, and `INCONCLUSIVE` are clear, with minimum corrections.
- Do not write validation as maintainer approval, merge, deployment, or release approval.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Map the PR diff, test results and authorized scope to requirements; list unverified items without approving a merge.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
