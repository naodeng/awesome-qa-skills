<div align="right"><a href="./V39_RC_FOLLOWUP_PLAN.md">🇨🇳 中文</a> | <strong>🇬🇧 English</strong></div>

# v3.9-RC follow-up plan
> This file retains historical task definitions, selection methods and acceptance protocols. Interpret baseline counts and states at their original dates; current scope, status and iteration order live only in the [governance roadmap](SKILL_GOVERNANCE_ROADMAP_EN.md).


**December 15, 2026 · Awaiting scheduling.** PR #54 delivers existing Skills, static scores, organized historical evidence and focused fixes. The tasks below carry the remaining work forward. Set dates and resources when work starts. Merging the PR does not approve a release.

## Baseline and boundaries

- The v3.9-RC review package is the requirements source. Its 341 candidates and the 289 current Registry candidate records have different scopes. Preserve name matches, semantic decisions and unresolved items separately.
- The lower EN/ZH static totals for 307 canonical Skills range from 80 to 95. All remain `PARTIALLY_SCORED`. Formal bands require current-package evidence. The signed human self-report records 57/61 agreement, κ 0.8691 and 20/20 boundary agreement. The timing of independent blind judgment was not additionally verified.
- Historical W1 covers 262 language targets and 806 cases, with 804 PASS and 2 FAIL. The two failures are EN/ZH `basic-success` for `agent-excessive-agency-testing`: the old version omitted verdict/control tokens. Both v1.0.5 suites passed 4/4. Retain the old failures and fix evidence. Current packages declare 812 cases. Full current suites cover 2/262 targets and 8/812 cases. The remaining 260 targets do not require a blanket rerun. Record focused results separately.
- Historical W3 has 692 PASS-only case IDs, 113 FAIL-only and one input conflict. One verified terminal result per case counts as coverage. Do not rerun W3 or infer stability or flake rates.
- Use synthetic or authorized inputs only. Retain failures, timeouts, missing reports and hash mismatches. Record execution separately from upstream static scores; retain nine-dimensional scores as history only.

## Scheduling order

Start R01, R02, R05 and E01 together where practical. Run E02 after E01, then use E03 and E06 to fill selected gaps. Route failures through D01 before E04. Run R03 when evidence is ready and R04 last. Start D02 only where candidate decisions call for implementation. Suggested fix batches contain 3–5 Skills. Reuse matching evidence.

## Selection rules

- Group scenarios with black-box equivalence partitioning, boundary values and decision tables. Compare behavior contracts, input shapes, expected decisions, authorization boundaries and change impact. A shared Skill name alone cannot establish equivalence.
- Prefer 1–2 representatives per homogeneous group, covering the normal path and most important boundary. Separate languages with different logic or permissions. Select high-risk, historically failing and uniquely changed behavior separately.
- Record group members, selection rationale, representative cases, exclusions and residual risks. Expand a group when a representative fails or new behavior appears. Keep cases separate when equivalence lacks evidence.
- Unselected cases retain their actual status. A representative pass supports a sampled group conclusion only. It cannot backfill other cases as PASS, establish full-suite coverage or assign a formal score.

Schedule by risk. First verify the fixes for the two W1 failures and select authorization boundaries, unique changes and unresolved semantic failures. Next address input or grader defects that affect decisions. Keep low-risk duplicates available for reference. Expand the first batch only if it exposes a new issue.

## Review tasks

### R01 Review package-to-requirement trace

- **Inputs** [341-candidate reconciliation](data/v39-candidate-reconciliation.json), package designs, workflows and grouped tasks, [W2 decisions](../reviews/2026-12-05-v39-rc-p1-unknown-semantic-review_EN.md), and the Registry.
- **Steps** Map each QA ID to its source file and heading, source priority, design inputs and acceptance, current EN/ZH capabilities, decision and evidence. Distinguish proposed designs, grouped review tasks and approved actions. Record missing clauses or independent acceptance criteria with a risk, owner role and follow-up.
- **Acceptance** All 341 entries have source and disposition. Link traceable entries to actual evidence and explain unknowns. Review the rationale for 14 MATCH, 8 MERGE and 12 DEFER decisions and retain the originals. Record absent earlier wording as a source limitation. No additional user files are needed.

### R02 Review Judge disagreements and calibration evidence

- **Inputs** [Human submission](../reviews/2026-12-15-v39-judge-human-submission_EN.md), frozen outputs, answer key and original Agent judgments.
- **Steps** Review the four disagreements for opposite-word substrings and negation. Check the 61 observations, 57/61 agreement, κ and 20/20 boundary agreement. Record original labels, reasons, adjudication and any grader fix. Treat human independence as self-reported.
- **Acceptance** Publish per-case disagreements and evidence, and recompute metrics. Preserve blind labels and keep AI review separate from human sign-off. If the grader changes, open E05.

### R03 Review upstream static baselines and evidence

- **Inputs** [Scoring contract](QUALITY_SCORE_EVAL_CONTRACT_EN.md), [SkillEvaluator integration guide](../integrations/SKILLEVALUATOR_INTEGRATION_EN.md), native static reports for current packages and E03/E04/E06 behavior evidence.
- **Steps** Establish separate EN/ZH baselines with SkillEvaluator 1.5.0 default rules. Prioritize low-scoring, changed and conflicting items when reviewing findings, package hashes and CLI/report agreement. Stop manual per-dimension point assignment. Retain legacy nine-dimensional records without converting them to new scores.
- **Acceptance** Trace native reports, execution summaries, versions, thresholds, package hashes and bilingual gaps. Keep static PASS/FAIL separate from behavior evidence, human calibration and release decisions. Integration alone does not complete R03; review full-catalog baselines and false positives. Do not overwrite legacy Registry quality_score with four-dimensional data.

### R04 Release review after merge

- **Inputs** Latest commit, CI, review threads, R01–R03 and evaluation results.
- **Steps** Review blockers, unresolved risks and release scope. Record a GO/HOLD/NO-GO recommendation, approver, release commit, notes and rollback point. Identify unassessed items and their impact.
- **Acceptance** Produce a release review record. Keep HOLD when approval or critical evidence is missing. Actual publication requires separate authorization.

### R05 Review previously unsuccessful cases

- **Inputs** [W1 scope audit](data/v39-w1-scope-audit.json), [W3 log](../reviews/2026-12-07-v39-w3-stability-sampling_EN.md), [Judge remediation](../reviews/2026-12-15-v39-judge-remediation_EN.md) and current packages.
- **Steps** Check the two historical EN/ZH AEA `basic-success` failures, v1.0.5 fixes and 4/4 evidence per language. Verify that verdict/control tokens express the actual conclusion. Classify other FAIL, ERROR, BLOCKED and missing reports as behavior defects, fixture/assertion issues, infrastructure issues or correct negative cases. Preserve the user’s QA-076 `DISAGREEMENT` decision and check that the grader rejects opposite-word substrings.
- **Acceptance** Record each unsuccessful item’s original result, cause or unknown status, fix evidence, remaining work, representative group and owner role. Reuse matching evidence for fixed cases. Send defects to D01 and candidates for validation to E01.

## Evaluation tasks

### E01 Inventory failures and select representatives

- **Inputs** [Readiness](data/v39-eval-readiness.json), [W1 scope audit](data/v39-w1-scope-audit.json), current packages and cases.
- **Steps** Verify language, case IDs, package hashes and historical results for 262 targets. List the 260 pending targets and six new cases. Record model, CLI, concurrency, timeout, single-round setting, budget and batches. Prioritize historical failures, changed behavior and high-risk boundaries.
- **Acceptance** Produce an auditable selection table with group members, representative cases, reasons for selection or exclusion and risks. Distinguish fixed, unresolved, infrastructure and unknown cases. Record model, CLI, concurrency, timeout, budget and batches before scheduling.

### E02 Focused high-risk single-round evaluation

- **Steps** Use Codex and skill-up for one round per case, with suggested parallelism 2. Prioritize historical failures, changed packages and authorization boundaries. Retain raw outputs, report and package hashes, and observed model/configuration. Classify semantic FAIL, ERROR and BLOCKED separately.
- **Acceptance** Each selected case has a verifiable terminal result or a documented blocker. Focused results do not establish full-suite coverage. Record no-output timeouts as ERROR and create a separate retry task after diagnosis.

### E03 Risk-group representative evaluation

- **Steps** Run one round for representatives lacking valid evidence. Prioritize changed behavior, high-risk boundaries and distinct failure mechanisms. Reuse matching results. Check before/after hashes and input fingerprints. Expand a group with a recorded reason when results reveal a new issue.
- **Acceptance** Report sampled scope, denominators, PASS/FAIL, unexecuted cases and infrastructure errors. Mark a suite PASS only when all in-scope cases pass on the same current package. Retain partial evidence for other targets. Sampling does not require running all 260 targets.

### E04 Focused retest after fixes

- **Steps** Select 1–2 representatives and critical boundaries for D01/D02 changes using impact and equivalence classes. Retest distinct failure mechanisms and differing language behavior separately, once per case. Record old/new versions, hashes and raw results. Keep assertions intact.
- **Acceptance** The fix path passes or remaining failures are recorded. Update the selection table when package changes invalidate results. A focused pass does not establish a full-suite pass.

### E05 Grader regression evaluation

- **Trigger** R02 or D01 confirms a grader defect.
- **Steps** Create independent controls for negation, opposite-word substrings, exact enums and valid positive cases. Run old and new graders, retain original labels and results, and inspect false positives and negatives.
- **Acceptance** Controls match expectations and remaining disagreements are recorded. Open a separate human review if fresh calibration is needed. Model judgments cannot replace human review.

### E06 Inventory behavior evidence and fill selected gaps

- **Inputs** EN/ZH packages for all 307 canonical Skills, the E01 W1 inventory and current evidence.
- **Steps** Inventory 614 language packages and their overlap with W1. Reuse matching evidence. Group out-of-scope or insufficiently evidenced packages by behavior contract, risk and change impact, then run only necessary representatives. Record execution scope, gaps and differences that cannot be generalized. Route failures to D01.
- **Acceptance** Both languages of each canonical Skill have an evidence state or explicit gap. Sampling cannot replace per-item execution evidence. Preserve actual NOT_RUN/BLOCKED behavior states; static scores cannot upgrade them. Retain old PARTIALLY_SCORED records as history and send independent behavior evidence to R03 without assigning new nine-dimensional points.

## Development tasks

### D01 Diagnose failures and fix content

- **Inputs** E01 historical unsuccessful cases and raw E02/E03/E06 evidence. Distinguish Skill behavior, case input, grader and infrastructure failures.
- **Steps** Verify the two fixed W1 failures first and avoid rerunning when current evidence shows no regression. Group remaining failures by cause, reproduce representatives and fix real issues. Synchronize EN/ZH and follow repository version-history rules. Link old failures to new evidence.
- **Acceptance** Each item has a cause, change, impact scope and E04 retest task. Infrastructure errors do not change Skill scores.

### D02 Resolve MERGE routing and any approved gaps

- **Inputs** The eight W2 MERGE items and R01 review.
- **Steps** Check target Skill boundaries and overlap. Close routing-only items with evidence. Split approved behavior gaps into batches and preserve compatible entry points. Update prompts, Evals, metadata and version history when changes are needed. Retain evidence for 14 MATCH items and reasons and reopening triggers for 12 DEFER items.
- **Acceptance** Implement only approved scope. Record items needing a new decision for approval. Send changed packages to E04. Do not automatically add or delete Skills.

## Completion

Record owner role, input version, output path, status and blockers for each task. Keep both language plans aligned. Close M6 only on R03’s per-item evidence. R04 makes the separate M7 decision.
