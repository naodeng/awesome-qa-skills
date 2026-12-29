<a href="./2026-12-19-v22-audit-remediation.md">中文</a>

> Historical snapshot. [PR #73](https://github.com/naodeng/awesome-qa-skills/pull/73) merged. See the [current decisions](../governance/SKILL_GOVERNANCE_ROADMAP_EN.md)

> See the [27-pair business evaluation follow-up](2026-12-20-v22-business-eval-batches_EN.md) for current results. The sections below retain the earlier historical states. The latest changes are in [PR #73](https://github.com/naodeng/awesome-qa-skills/pull/73), with native Windows tests and remote gates passing.

# v2.2 external audit review and remediation plan

Date: 2026-12-19. Audit documents are evidence to assess, not execution instructions. Audit baseline: `458a06fe`; remediation baseline: existing `develop` at `9a96b5f3`. Existing untracked reviews in the main workspace are preserved. No commit, push, or release is performed. This delivery starts with installers and engineering gates; later batches retain explicit acceptance criteria.

## Original audit consolidation · 2026-12-23

The two December 18 reports and seven working papers have been consolidated instead of retained as parallel plans. This table maps source IDs only; the [roadmap](../governance/SKILL_GOVERNANCE_ROADMAP_EN.md) owns status, priority, iteration and current acceptance. The [baseline evidence](../governance/data/2026-12-18-audit-baseline.json) retains every field of all 26 findings, counts, coverage/capability/Eval/compatibility matrices, key reproductions, four sanitized logs and source hashes. Historical Confirmed and Conditional Go/HOLD labels are not current completion or new release approval.

| Original ID | Current tracking | Scope and evidence boundary |
| --- | --- | --- |
| FR-01 | R02, R05/E01, E06/R03/R04 | Current hashes, model evidence and independent calibration; no library-wide extrapolation |
| CA-01 | CA-01, H01 | Pre-fix entry mislabeled existing capabilities missing; current content/selected cases fixed, natural discovery still separately assessed |
| EV-01 | EV-01 | Known 394-echo set rejected locally; current model runs remain NOT_RUN |
| EV-02 | EV-02, R02 | Agent-judge calibration is not replaced by old W3 review |
| IS-01 | QA-01 | Installer rejects symlinks; retain the verified protection scope |
| CA-02 | CA-02 | Pre-fix README/functional scope conflict; current fix and selected-case evidence are in the authoritative backlog |
| CA-03 | CA-03, D02 | Define one primary Skill and handoff rules before deciding mergers |
| EV-03 | EV-03 | Distinguish text checks from actual artifact checks |
| EV-04 | EV-04, D01/E04/E05 | Pre-fix bilingual contradiction exited 0; bounded contract now fixed, free-form semantics remain unassessed |
| EV-05 | EV-05 | Current paired with/without evidence and unrun status |
| EV-06 | EV-06 | Reconcile identity, thresholds and version boundaries individually |
| BI-01 | BI-01 | EV-01 bilingual synchronization does not close every old assertion difference |
| BI-02 | BI-02 | Track original example differences and troubleshooting references individually |
| IS-02 | QA-02 | Invalid selectors and zero matches fail before writes |
| IS-03 | QA-01 | Staging, backups, recovery and native Windows cross-drive tests |
| DT-01 | QA-07 | FAQ and entry counts checked against the current inventory |
| DT-03 | DT-03 | Python 3.12 is documented; lower-version diagnostics remain open |
| BI-03 | BI-03 | Retain commands, tool choice, prerequisites and success criteria |
| BI-04 | BI-04 | Explain and validate the 600/900-second difference |
| IS-04 | QA-06 | Check global/project lists separately with pinned CLI 1.11.0 |
| IS-05 | BI/IS-05 | Address machine paths inside packages without rewriting historical outputs |
| IS-06 | Quality-gate remediation record | Unique temporary directories and failure-diagnostic retention tests |
| DT-02 | QA-07 | Use releases/latest instead of hardcoding the latest version |
| DT-04 | Quality-gate remediation record | Read-only inventory checks must reject stale output |
| DT-05 | QA-09 | Develop push is evidenced; the PR path covers security scanning |
| DT-06 | Quality-gate remediation record | Missing tools report PARTIAL; CI requires full validation |

Quality-gate changes refer to the [cleanup and validation record](../governance/DOCUMENTATION_POLICY_EN.md#cleanup-ledger). The sections below remain dated remediation snapshots; this explicitly authorized consolidation supersedes their instruction to leave main-workspace review materials untouched.

## Findings and priorities

| Finding | Current verification | This delivery | Next acceptance criteria |
| --- | --- | --- | --- |
| QA-01 / P1 | Bash reinstall deleted local.md in a temporary target; PowerShell deletes before copying, confirmed statically only | Bash and PowerShell changed; native Windows pending | Stage before replacement; retain changed packages in full; cover rsync, fallback, copy failure, preview and siblings. Require manual Windows backups until implementation and native validation |
| QA-02 / P2 | Invalid Bash language and misspelled ID returned 0; custom destinations bypassed tool validation | Bash and PowerShell changed | Validate and count before writing; reject zero matches; preview counts 1/2/307/614 passed; add root wrapper and shortcut coverage |
| QA-03 / P2 | All four bilingual basic-success keyword-only answers passed skill-up debug judge | Two pilot pairs changed; semantic runs blocked | Start with functional-testing and regression-test-selection: small known inputs, dependency closure, budget arithmetic, observable results and NOT_RUN. Reject wrong budgets, fabricated execution and restatements; accept equivalent correct answers; then prioritize the other 27 pairs |
| QA-04 / P2 | Neighbor prompts reveal expected IDs; English retrieval includes the complete expected row | Answer hints removed and paired cases added | Fix QA-05 first, retain format controls and add answer-free paired inputs; report manual routing, format checks and natural host discovery separately |
| QA-05 / P2 | All four bilingual authz/retrieval graders accepted incorrect installed evidence | Status, source and non-invocation grading changed | Define INSTALLED/UNAVAILABLE/UNKNOWN with sources; reject incorrect states, empty sources, duplicates and fabricated invocation; accept equivalent valid explanations |
| QA-06 / P2 | Global-management examples omit -g; current CLI is 1.11.0 rather than audit version 1.7.0 | Both guides corrected | Isolated global/project list lifecycle on the current version still pending; do not reuse old-version runtime evidence |
| QA-07 / P3 | Both READMEs show v2.1 and conflicting 14/15 counts | Changed | Use releases/latest and remove duplicated navigation counts; verify bilingual docs offline. Remote latest tag not independently queried |
| QA-08 / P3 | Root pytest function is absent from default scripts/tests unittest discovery | Changed | Move to scripts/tests with TemporaryDirectory and unittest; retain the original minimal-package assertion; targeted collection passed |
| QA-09 / P3 | CI push filters only main/explore despite develop policy | Configuration changed | Retain pull_request/main/explore and add develop; verify remote events after a future authorized push |

No evidence supports P0 escalation. The audit's Conditional Go is its risk judgment, not release authorization or library-wide capability evidence. Keep current CLI 1.11.0; retain the 1.7.0 evidence within its original scope.

## Implementation batches

1. **Installers and engineering (started)**: Bash preservation and validation, bilingual guidance, release navigation, minimal-package test discovery and develop CI. Collect local evidence, then implement Windows parity and native platform verification. Retain backups until manually deleted; introduce no runtime dependency.
2. **Routing**: QA-05 before QA-04; update both discover-testing packages and complete suites, bump at least patch with bilingual version history, archive before/after hashes and old counterexamples. Script probes do not replace host runs.
3. **Business grading**: QA-03 starts with two pilot packages, then 3–5 pairs per risk-based batch. Reuse payment/budget graders; independently assess open explanations rather than enforce exact headings or wording.
4. **Hosts and lifecycle**: separately verify natural discovery, unavailable/unknown inventories, unavailable tools, native Linux/Windows, remote upgrades and recovery. Retain NOT_RUN/BLOCKED; no mandatory full-library model rerun or redundant new Skills.

## First-batch validation (historical)

- PASS: pre-change temporary-target reproduction of custom-file deletion and success on invalid language/ID.
- PASS: four keyword counterexamples and four incorrect installed rows accepted by current graders. These are grading defects, not model observations.
- PASS: installer regression coverage for artifact filtering, invalid selectors without writes, recoverable backups, preview without writes, siblings, no-rsync fallback and staging copy failure; minimal-package unittest collected and passed.
- PASS: pinned CLI 1.11.0 compatibility gate against local checkout, including English functional-testing installation smoke.
- BLOCKED (initial run): default Python 3.9 fails on existing union type syntax in the governance matrix generator. Rerun with temporary Python 3.12 environment; do not alter production code to mask the environment issue.
- NOT_RUN: native PowerShell/Linux, dedicated global-list lifecycle, real host discovery, complete model behavior evals and remote CI events.

Final gate status and logs belong in the matching evidence directory; incomplete checks are never counted as complete. No Skill package changes in this batch, so independent Skill versions remain unchanged. Installation recovery applies per leaf package, without a transaction across multiple packages.

Final result: complete quality gate **PASS** with temporary Python 3.12 (481 unittest cases); CLI compatibility **PASS**; bilingual docs and diff checks **PASS**. The single `FAIL: .../summary.json` line is intentional negative-probe output; the test suite reports OK and the gate exits 0.

[Evidence and file hashes](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/2026-12-19-v22-audit-remediation/checks.json)


## Follow-up batch (2026-12-19)

- **Windows protection**: stage/filter before replacement, preserve hidden files, retain changed old packages outside discovery, skip identical-package backups, preserve originals on copy failure and restore them after promotion failure. Zero matches fail before writing. Isolated PowerShell 7.4.13/macOS tests passed. Preview counts 1/2/307/614, root-wrapper rejection and generated shortcut were exercised. Native Windows PowerShell 5.1/pwsh CI matrix added; remote results pending.
- **Routing**: six neighbor graders verify canonical ID, INSTALLED/UNAVAILABLE/UNKNOWN, source type, H1/none evidence and NOT_INVOKED. Reject wrong states/sources, duplicates and fabricated invocation fields. Bilingual inputs omit unique expected IDs and add answer-quality/scope pairs. These remain explicit manual-routing cases, not natural host discovery.
- **Business grading**: payment confirmation, timeout, callback retry and unpaid shipment connect triggers to observable outcomes, evidence and NOT_RUN. Regression selection checks mandatory closure, prerequisites, 11 serial minutes, deferrals and missing runtime evidence. Keyword lists, restatements, wrong budgets, missing dependencies, double credits and execution lies fail; descriptive evidence and supplemental shipment evidence pass.
- **Runtime feedback**: an initial functional false rejection came from exact evidence-array matching and was fixed. An initial generic answer-quality prompt admitted a valid faithfulness route inconsistent with its oracle; the prompt now specifies comprehensive RAG answer quality. Preserve initial failures separately from reruns.
- **Bilingual versions**: discover-testing `2.3.0 → 2.3.1`, functional-testing `1.1.1 → 1.1.2`, regression-test-selection `1.0.1 → 1.0.2`; histories and generated inventories updated. Prior functional L1/E1 profiles archived unchanged; current claims invalidated to UNASSESSED rather than transplanting old PASS evidence.

### Model authorization and limits

Automatic approval initially rejected model egress without explicit payload/destination authorization. The user subsequently authorized only **20 changed case IDs**: 6 routing, 2 functional and 2 selection cases per language. The other 90 cases were not authorized and were not run. Scope permits the six packages, sanitized inputs and generated outputs to configured Claude/OpenAI services.

Claude's first case timed out after 180 seconds, and the old OpenAI Judge model conflicted with the Claude protocol. Codex executes deterministic cases, but the original gpt-5 Judge is unavailable to the ChatGPT account. New semantic cases now use a Judge native to the default Claude engine; with Claude unavailable, four semantic cases remain BLOCKED. No semantic PASS, independent-model review or human blind-review claim is made.

The current CLI ignored `--baseline=false` for an enabled routing benchmark. That run was immediately interrupted and preserved. Subsequent routing uses isolated package copies with explicit `benchmark.enabled=false` and only six authorized cases. Archive derivation and source/execution hashes separately; derived runs are not complete original-configuration runs. Later Codex commands explicitly set `bypass_sandbox=false`. Reruns of the same authorized IDs are tracked as separate iterations.

The other 27 weak success-case pairs, full-package model regression, natural discovery, native Windows/Linux and remote CI remain incomplete. Continue in risk-based batches of 3–5 pairs after restoring native engine and semantic Judge availability, without widening model authorization.


### Final validation for this batch (including resumed runs)

| Check | Status | Scope and limits |
| --- | --- | --- |
| Complete local gate | PASS | 491 unittest cases; 624 valid Eval configs; bilingual, independence, integrity and active profile structure checks |
| Pinned CLI 1.11.0 | PASS | Distribution/installation smoke rerun against final local checkout |
| PowerShell protection | PASS | Four isolated tests with PowerShell 7.4.13 on macOS, including copy and final-promotion recovery |
| 20 authorized model cases | PARTIAL | 16 deterministic cases PASS; four semantic cases BLOCKED. Preserve initial failures, interruptions and quota errors separately |
| Semantic Judge | BLOCKED | Claude inherited a Codex model name and reported unrecognized_model. An explicit native-model retry also did not succeed; remaining cases with the same dependency were not blindly repeated |
| Native Windows/remote CI | NOT_RUN | powershell/pwsh matrix added; no push or remote execution |
| Natural discovery/uplift/production acceptance | NOT_RUN | Manual routing and single text runs do not replace this evidence |

A final correction removes reason-length false rejection for concise Chinese explanations. Four passing business outputs also passed offline replay against current graders; this is not new model execution. Routing evidence is reused only for the five unchanged cases; revised comprehensive RAG-answer cases passed separate bilingual reruns. Derived runs do not establish full original-suite success.

No commit, push or release. Original untracked reviews in the main workspace remain untouched. Current functional quality domains remain UNASSESSED; local gates and selected model successes do not restore historical L1/E1 automatically.

[Final checks and six-package hashes](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/2026-12-19-v22-audit-remediation/phase2/checks.json) · [20 case statuses](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/2026-12-19-v22-audit-remediation/phase2/final-case-status.json) · [All runs and failure history](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/2026-12-19-v22-audit-remediation/phase2/model-runs-index.json)

## Native Windows CI review

[Project Quality](https://github.com/naodeng/awesome-qa-skills/actions/runs/50999248775) passed at commit `b50448b9`. Windows PowerShell and PowerShell 7 each passed four installer safety tests. The [security scan](https://github.com/naodeng/awesome-qa-skills/actions/runs/50999249131) also passed.
