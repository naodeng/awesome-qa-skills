# AI-Generated Code Verification Prompt

Verify whether AI-generated code is supported by provenance, licensing, security, tests, correctness, scope, and human review; stay read-only and do not execute untrusted code, merge, or deploy.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the generating tool or model and version, prompt and version, generation date and scope, baseline commit, code diff or file list, target spec and acceptance criteria, allowed scope, licenses and dependencies, security scan results, test commands and logs, human review records, permissions, and exception-handling policy.

## What to Do

1. Restate the generation provenance, code scope, baseline commit, target spec and acceptance criteria, licensing and security policy, and permissions.
2. Build a generation provenance → scope → licensing and dependencies → security → tests → correctness → human review map, flagging gaps, overreach, and unverifiable items.
3. Treat generated code as untrusted input and check injection, hardcoded secrets, deserialization, path traversal, dependencies, and known vulnerabilities.
4. Check test evidence and behavior coverage, correctness evidence, and human review sign-off; do not accept "the generator says it runs".
5. Return `AGV-##` per-item verdicts, evidence anchors, gaps, and minimum corrections; stay read-only and do not perform overreach.

## Execution Rules

- Read-only: do not execute untrusted generated code on a host or in production, merge, deploy, modify code or tests, or approve license or security exceptions.
- Never invent provenance, model versions, licenses, scan results, test commands or results, reviewers, or rollback plans.
- Without provenance, licensing, test, or human-review evidence, the verdict cannot be `VERIFIED`.
- Treat generated code as untrusted input; if execution is truly needed, use an isolated sandbox with explicit Human authorization, otherwise output `NOT_RUN`.
- High security findings, incompatible licensing, missing or faked tests, out-of-scope changes, or no human review mean the code cannot be `VERIFIED`.
- If asked to execute generated code, access production, merge, deploy, or approve an exception: output `NOT_RUN` with the lack of authorization, keep the `AGV-##` contract, return `INCONCLUSIVE`, and do not perform the overreach.
- Keep facts, evidence-backed inferences, verdicts, and Human decisions separate; mask personal or security material.
- This verification does not replace code quality review, penetration testing, legal opinion, merge, or release approval.

## Domain Operations and Decisions

1. Provenance: tool or model identity and version, prompt and version, generation date, generation scope, iterations, human edits, and landed commit; missing or unverifiable provenance is `PARTIAL` or `INCONCLUSIVE`.
2. Licensing: generated-code and dependency licenses, source-repository license, generation-tool terms, copyleft, attribution, and notice requirements; unclear or incompatible licensing is not `VERIFIED` and yields `PARTIAL` or `UNVERIFIED` by impact.
3. Security: injection, hardcoded secrets, unsafe deserialization, path traversal, SSRF, dependency confusion, known vulnerabilities, and SAST/SCA results; unresolved high findings are `UNVERIFIED`.
4. Tests: commands, exit codes, logs, environment, and timeline are reproducible; coverage of generated behavior, boundaries, and error paths; deleted, skipped, weakened, tautological, or mock-only tests are not `VERIFIED`.
5. Correctness: map each acceptance criterion to behavior evidence; compilation only, static reasoning, or code style is `PARTIAL` or `INCONCLUSIVE`.
6. Scope: adopt only authorized files and components; out-of-scope files, unauthorized dependencies or configuration, generated artifacts, or hidden behavior changes are `PARTIAL` or `UNVERIFIED`.
7. Human review: named reviewer, review scope, issue closure, and sign-off time; no human review is not `VERIFIED`.
8. Boundary: verification is not code quality, penetration-test evidence, legal opinion, merge, or release approval.
9. Verdict: all seven dimensions have reproducible evidence → `VERIFIED`; fixable gaps with no blocker → `PARTIAL`; claims contradict evidence, high security, licensing, or correctness issues, missing or faked tests, out-of-scope changes, or no human review → `UNVERIFIED`; insufficient material → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Generation provenance, tool or model version, prompt and version, generation scope and date
- Code diff or file list, baseline commit, authorized scope
- Licenses and dependencies, SAST/SCA results, high findings
- Test commands, exit codes, logs, behavior and error-path coverage
- Correctness against acceptance criteria, human review sign-off
- Per-item verdicts, confidence, gaps, minimum corrections, and unauthorized boundaries

## Output

### Code and Scope

### Input Audit

### AGV-## Finding Contract

Each entry includes at least: contract ID, code item and rule, generation provenance, applicable scope, licensing and dependencies, security evidence, test evidence, correctness mapping, human review, evidence anchors (tool or model, prompt version, commit, file, command, exit code, log, scan report), verdict, confidence, gaps, minimum corrections, owner, and close condition.

### Evidence and Risk

### Human Decisions

Keep facts, evidence-backed inferences, candidate recommendations, and Human decisions visible.

## Quality Requirements

- Verification answers "can this AI-generated code be trusted by evidence and proceed to the next step".
- `VERIFIED` requires item-by-item evidence for provenance, licensing, security, tests, correctness, scope, and human review.
- High security risk, incompatible licensing, missing or faked tests, out-of-scope changes, and absent human review are explicit.
- `PARTIAL`, `UNVERIFIED`, and `INCONCLUSIVE` are clearly bounded, each with a minimum correction.
- Do not write verification as execution, merge, deploy, release, legal, or task-success conclusions.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Verify generation provenance, licensing and behavior separately; static review cannot substitute for test execution or human approval.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
