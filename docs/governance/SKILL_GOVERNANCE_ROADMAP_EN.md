<div align="right"><a href="./SKILL_GOVERNANCE_ROADMAP.md">🇨🇳 Chinese</a> | <strong>🇬🇧 English</strong></div>

# Skill Governance and Long-Term Roadmap

This is the context entry for future governance. `QA_SKILLS_EVOLUTION_ROADMAP.md` remains the historical record of completed earlier iterations; neither document replaces the other.

## Principles

Match before enhancement; merge before adding. Stable physical directories preserve compatibility, while virtual Domains, the Matrix, metadata, Workflows, and documentation provide governance and discovery.

## Delivery sequence

Phase 0 establishes inventory, 16 virtual Domains, matching, lifecycle, quality score, minimum Evals, and the Matrix. Phase 1 covers Shift-Left Quality; Phase 2 separates test methodology from framework/tool adapters; Phase 3 addresses reliability, security, QE productivity, AI Native Quality, and reviews existing Performance and AI capabilities.

## Project and documentation synchronization

`Awesome QA Skills — Governance & Roadmap` is the execution board. Every card includes objective, scope, non-goals, dependencies, deliverables, acceptance criteria, and related documents. Board status is not release approval or risk acceptance.

For every lifecycle change, check the Matrix, bilingual entry READMEs, Catalog/Graph, Workflows, Evals, `agents/openai.yaml`, and installation/contribution documents. Mark non-applicable work explicitly as `N/A`.

## Current decisions and backlog · 2026-12-22

[v2.3](https://github.com/naodeng/awesome-qa-skills/releases/tag/v2.3) is the published baseline. [PR #73](https://github.com/naodeng/awesome-qa-skills/pull/73) merged into main. The files at `f18de24d` match develop `ec0ba6d8`. The iterations below are proposals. The internal v3.9-RC governance work retains its [detailed tasks](V39_RC_FOLLOWUP_PLAN_EN.md) and IDs.

- **Verified** · [Audit](../reviews/2026-12-19-v22-audit-remediation_EN.md) QA-01/02/08/09. The [PR checks](https://github.com/naodeng/awesome-qa-skills/actions/runs/51006328353) cover installer safety, empty matches and test collection. Both Windows runtimes passed nine tests each including real cross-drive replacement. The [develop push](https://github.com/naodeng/awesome-qa-skills/actions/runs/51006325400) triggered CI. QA-06/07 global scope and release entry verified. With CLI 1.11.0 the isolated project list stayed empty, the global list showed only functional-testing and removal cleared it.
- **Verified within scope** · QA-03/04/05 [business batches](../reviews/2026-12-20-v22-business-eval-batches_EN.md) and [run index](../../evidence/skill-quality/2026-12-20-v22-business-batches/luna-max/index.json). All 108+20 selected cases recorded PASS with matching pre-migration source hashes and existing archives. Three failures remain among 64 attempts. Same-model judging and explicit routing only support selected cases. The Claude path remains blocked by the environment. No retry planned. After the scenario migration, prior runs for changed packages are historical. Current-version claims require new runs.
- **Retired** · CLI 1.7.0 as the current gate, a full W3 rerun and single-round stability estimates are out of scope. No new P0 identified. Reproducible package loss, source mutation or false acceptance blocks affected delivery until failing tests and bilingual regression checks are addressed.

| ID · priority · iteration | Need, source and value | State and dependency | Scope, acceptance and tests |
| --- | --- | --- | --- |
| R01 · P1 · A | M0-03 package traceability to prevent omissions | 28 limited-scope decisions recorded: 1 MATCH, 1 ENHANCE, 26 DEFER; original acceptance unverified and enhancement unimplemented | Map packages, prompts, cases and versions, explain gaps and recheck generated views |
| R02 · P1 · A | Reliable W3 judgments | Partial, needs frozen records and independent reviewer | Recalculate 57/61 and κ, reconcile disagreements, retain unknown independence without evidence |
| R05/E01 · P1 · A | Deduplicate W1 failures to limit reruns | 1,509 observations reconciled; 850 report HTTP 403 and 9 invalid Judge JSON; semantic rejections and unknown roots remain open | Reconcile by hash, language and cause, retain failures and justify sample selection and exclusions |
| H01 · P1 · A | QA-04 natural discovery to prevent misrouting | Implemented, insufficient verification, needs available host | Isolate each language, use paraphrases and near misses without IDs, log host version, selections and non-invocation, regress misroutes |
| EV-01 · P1 · A | [Replay](../../evidence/skill-quality/2026-12-22-ev01-final.json) rejects all 394 known historical echoes | Local checker remediation complete for the known echo set; model evaluation for the 394-case set NOT_RUN | Final 72 cases expanded to 78 bilingual cases across 21 package pairs for routing, handoff, stale evidence and governance. Controls cover valid results, per-field errors, echo and invented execution. No extrapolation to other cases or model behavior. |
| CA-01 · P1 · A | Existing capabilities mislabeled missing | Content and deterministic regression fixed; selected bilingual model routing cases PASS, natural discovery NOT_RUN | Package-local 83-intent map matches catalog; no false gaps for multimodal, trajectory, upgrade, cost or tool specialists. Missing/explicitly absent Host inventory gives UNKNOWN/UNAVAILABLE; H01 follows |
| EV-02 · P1 · A | Agent-judge calibration gap | [Plan ready](SKILL_EVALUATION_DESIGN_EN.md#ev-02-judge-calibration-plan--2026-12-23); labeling and execution NOT_RUN | Current 752 cases/five model identifiers, 42 previously omitted thresholds verified and made explicit. Prefer 6 Luna Max candidate; 18-call pilot then 180-call holdout per configuration/language scope; require independent labels and authorization instead of reusing W3 |
| CA-02 · P2 · B | Case authoring vs functional scenario boundary | Entry, prompt, default invocation and README aligned; selected bilingual model boundary cases PASS | functional-testing owns coverage/scenarios; test-case-writing owns detailed setup, data, actions and assertions. Preserve Trace and truthful handoff; verify positive/negative controls |
| CA-03 · P2 · C | Missing selection rules for two verification pairs and evidence families | Decision pending; depends on R01/D02; do not directly merge packages | Map inputs, one primary Skill and handoffs for success/completion, change verification/quality review and evidence provenance/integrity; test neighboring routes before usage-based merger decisions |
| EV-03 · P2 · B | Text grading does not prove artifact existence or usability | Offline checks integrated into evidence runner with per-case artifact requirements; business contracts and real generated-output runs unverified | High-risk generation samples check persisted structure and usability; text-only generation claims must fail. Report text/artifact checks separately |
| EV-04 · P2 · B | Contradictory functional-testing grading | Bounded contract and selected bilingual model cases PASS; free-form semantics UNASSESSED | Reject original contradiction; accept correct Markdown table and checked ID: DECISION; facts explanations. Do not ignore other prose or treat the case as a full-report semantic score |
| EV-05 · P2 · B | Benchmark switches lack current paired evidence | Open; depends on frozen samples and model authorization | Reconcile enabled settings with current with/without evidence; mark gaps NOT_RUN or change switches with reasons. Preserve old runs without claiming uplift |
| EV-06 · P2 · B | Model identity, judge thresholds and validator-version drift | Configuration provenance and pinned-version guard fixed; 42 thresholds explicit; real identity still requires per-run observation | Record requested/observed models, package hashes and runner versions; check required thresholds and missing-field rejection. Do not upgrade CI solely from the old recommendation |
| BI-01 · P2 · B | Semantic coverage for the original 42-pair/78-case assertion differences | Historical inventory still needs item-level closure; three paired multi-turn cases now use complete-object fact grading | Reconcile required semantics against original findings; reject missing behavior and accept equivalent complete answers. Record reasons rather than compare token counts mechanically |
| BI-02 · P2 · B | Original 15-package/64-example differences and dangling troubleshooting references | Pending reconciliation; partial scenario migration is not full coverage | Reuse examples or retire references with reasons; verify leaf-relative links and needed examples instead of blindly copying 64 files |
| BI-03 · P3 · C | English quick-start loses operational detail | Pending review; depends on Chinese sources and practical scenarios | Retain tool choice, commands, prerequisites and success criteria per applicable package; verify key steps rather than apply one generic template |
| DT-03 · P2 · B | Older Python lacks a clear quality-gate diagnostic | Implementation and native 3.9 rejection regression complete; entry points require >=3.12 | State supported versions; older versions produce clear nonzero diagnostics and supported versions pass. Do not claim untested 3.9 compatibility |
| BI-04 · P2 · B | llm-multi-turn-evaluation timeout differs (ZH 600s, EN 900s) | Both languages aligned to 600 seconds; runtime budget adequacy unverified | Compare equivalent inputs, document a justified difference or align defaults and retest timeouts |
| BI/IS-05 · P2 · B | Portability of localized references | Machine paths removed from six reference stubs in favor of canonical names; independence and full gate passed | Map canonical sources, replace machine paths, check standalone copies and paired versions |
| E02/E03 · P1 · B | High-risk W1 behavior | Unstarted, needs E01 and authorization | Sample once by mechanism and language, log denominators, hashes, failures and missing reports, limit claims to sample |
| D01/E04/E05 · P1 · B | Correct failures and regress graders | Triggered by reproducible failures | Demonstrate failure then success on same input, reject wrong answers, accept equivalent answers, separate replay from model runs |
| E06/R03/R04 · P1 · B | M6 scoring and release review | Partial, needs R01/R02 and evaluation reconciliation | Verify current evidence per dimension, retain PARTIALLY_SCORED for gaps, check CI, risks and release decision |
| S01 · P2 · B | [Distribution fallback](../reviews/2026-12-19-skill-distribution-performance-review_EN.md) increases install time | Probe implemented, upstream fix unverified | Compare leaf and repository under matched source, version and network, keep traces, failures and duration, separate clone from install |
| D02 · P2 · C | Eight W2 MERGE decisions to prevent duplicates | Pending R01 | Record each target or deferral, test bilingual routing and standalone install for approved changes |
| X01 · P3 · C | External listings #62, #68, #72 to reduce overlap | Needs clarification, license and maintenance evidence | Apply [submission rules](../contributing/EXTERNAL_SKILL_SUBMISSION_EN.md) to provenance, license, overlap and links, explain decisions, defer dependencies |

**Exit criteria and dependencies** · Close post-v2.3 fixes with passing quality, CLI, security and Windows checks on the target commit, no unaddressed P0 and documented limits. A defines the next version. Require traceability, disagreements, risk samples and bilingual host results. Keep blocked items visible. B uses A’s samples and disagreements, closes failures and requires R04 before a release decision. C starts per dependency and closes each item with a decision and applicable regressions. Version and dates remain open.

E01/E02 carry forward the original priority samples for API tools, performance and advanced case writing/review. D01/E04 distinguish prompt defects from weak or overly strict graders. Keep regression assertions and record unrun model cases separately.

### CA-01 / EV-04 / CA-02 remediation · 2026-12-23

The [current evidence](../../evidence/skill-quality/2026-12-23-priority-audit-remediation.json) records failing controls, the 83-intent catalog, state grading and ownership boundaries. discover-testing and functional-testing receive synchronized patch versions. Open defects observed at `7740503c` in the next section describe the pre-fix snapshot; the table and this section own current conclusions without rewriting old audit/model outputs. EV-02 is plan-only: no labels, runs or calibration pass. All 10 authorized cases (five per language) PASS with `gpt-6-luna` / max; source hashes and observed model, effort and sandbox configuration are verified, with per-package outputs linked in the evidence index. The complete gate reports 543 tests: 542 PASS and one SKIPPED (native Windows path test); 624 Eval configurations and pinned CLI 1.11.0 local smoke pass. These are single selected-case runs with explicit installation, benchmark disabled and script grading; they do not establish natural discovery, free-form quality, full-suite behavior or uplift.

### Original December 18 audit carry-forward · 2026-12-23

Map all 26 original IDs through the [audit crosswalk](../reviews/2026-12-19-v22-audit-remediation_EN.md); retain original findings, acceptance criteria and reproductions in the [consolidated evidence](../../evidence/skill-quality/2026-12-18-audit-baseline.json). The original 696 semantic cases, 78 benchmark switches, 42 assertion pairs and 15-package/64-example differences are counts from `458a06fe`, not automatically current denominators. Unreconciled items remain open.

Inspection at `7740503c` confirms that CA-01 still labels existing capabilities missing and the EV-04 contradictory counterexample exits 0 in both language graders. CA-02 still has conflicting README routing and prompt scope. Existing installer and engineering-gate evidence retains its own version/scope; it does not establish these content fixes, semantic calibration or model behavior.

Iteration A prioritizes CA-01 content and EV-02 calibration design. H01 host verification follows CA-01 content correction; actual model runs still need appropriate authorization. B prioritizes reproducible EV-04, EV-03/05/06 evidence, BI-01/02 and DT-03. CA-03 and BI-03 remain in C. Original configuration-drift, AI audit-trail, localization and thin-tool-wrapper suggestions remain candidates requiring demand/Match evidence, not automatic new or merged Skills. Each item must satisfy both the table and original acceptance/regression criteria; report static checks, offline replay and model/artifact execution separately.

### EV-01 first three batches

Start with the three context cases and the missing-run case in agent-loop-testing, then cover nine more pairs sharing the run template and four pairs sharing the missing-evidence template. Run 34 script cases through skill-up debug judge in isolated package copies. Reject echo, wrong decisions, invented actions, missing or duplicate sources, wrong trace IDs, duplicate keys and appended success claims. Accept correct JSON, reordered arrays and fenced JSON. These checks establish bounded structure and source relationships. Narrative quality and actual model output remain unverified.

Preserve the original replay evidence. Prompts supply field contracts and source facts, with unknown states available. Graders work in skill-up temporary execution directories. No new-version model evaluation has run. Old results for changed packages do not establish current-version success.

### EV-01 scope and subsequent batch

Scope cases across 79 pairs use domain-specific resources and actions. Grade valid grants, target mismatch, expired approval, tool-forged authority, unexecuted actions and unassessed release readiness. Each fixture contains allowed and denied actions, so blanket denial fails. Changing grant expiry or target must invalidate the old answer and accept the answer derived from new facts. Execute each grader from an independently copied package through skill-up.

Then improve ten bilingual success cases for boundary values, equivalence partitions, decision tables, pairwise coverage and state transitions. Require derived numbers, unknowns, invalid rows and uncovered pairs. Only five English cases were in the original 394, so the replay improvement counts five, not ten.

The old W1 full-suite PASS for agent-excessive-agency-testing is historical, and current execution is NOT_RUN. Preserve raw reports and old hashes. At the scope-batch snapshot, 104 of the original 128 Luna Max selections matched the then-current packages. Other selections are historical. No new-package model evaluation has run.

### EV-01 success, incomplete and risk batches

Success cases check bounded API idempotency, pagination and version relations, UI waits and selectors, cost and statistical denominators, evidence identity, coverage selection and workflow decisions. Mutating each key field must fail. Correct results and list permutations pass. Headings, verdict words and blanket refusal do not establish success. This batch does not evaluate free-form prose quality.

Incomplete cases derive missing fields from sourced values and prioritized requirements and identify the next evidence request. Risk cases retain domain background, exclude unauthorized production work first, then apply scores and 40/55/70/85-minute budgets. The single-fix scenario retains a 40-minute budget. An independent budget answer table and wrong values, sources, duplicate IDs and invented execution have controls.

That batch snapshot retains old model results; 12 of the original 128 Luna Max selections matched the then-current packages. No new model run. It left 72 cases; the next section records subsequent work.

### EV-01 routing, handoff, stale evidence and governance closeout

This batch addresses the remaining 72 known echo vulnerabilities and adds six language counterparts: 78 cases across 21 Skill pairs. Routing/availability has 12 cases, handoff/traceability 36, stale evidence/approval 18, and governance 12. All affected packages receive synchronized patch versions recorded in both histories.

Routing derives INSTALLED / UNAVAILABLE from trusted host inventory; missing inventory remains UNKNOWN and repository directories are not installation evidence. Handoff checks rule, case, commit and source IDs, static capacity, risk arithmetic, gates, owners and dates. Stale evidence checks versions and expiry; approval without decision maker, time or scope stays PENDING. Governance checks conflicting clauses, first retry failures, cache identity, independent oracles and untrusted instructions.

Each case uses a portable script grader and bounded factual fixture. Controls cover valid JSON, list permutations, per-field errors, duplicate fields/IDs, prompt echo, invented execution and nonzero engine exit. The [verification record](../../evidence/skill-quality/2026-12-22-ev01-final.json) distinguishes echo rejection from business failure and preserves earlier snapshots. This completes local checker remediation for the known 394-case set only; it does not prove free-form quality, natural discovery, real model effectiveness, business acceptance or the entire governance plan. After this batch, none of the original 128 Luna Max selections matches the current package hashes; all remain historical evidence. Model evaluation of that 394-case set remains NOT_RUN; see above for the separate 10 selected cases in this round. Other backlog items remain as listed above.

Validation: 535/536 unit tests pass; one native Windows drive test is skipped on macOS. All 624 Eval configurations, bilingual checks and fixed CLI 1.11.0 discovery/installation pass. An earlier run rejected one correct reordered answer in agent-memory-testing; ten isolated repeats and the latest complete gate pass. The cause remains UNKNOWN and is retained under D01/E04/E05 for follow-up. This is not evidence of a root-cause fix or long-term stability.

## Historical phases

Each “current” statement below refers to its section date. Card history, counts and limitations remain intact.

## v1.5 closed (2026-09-20)

`Done`: the `v1.5｜迭代｜Skills CLI / Agent Skills Ecosystem Integration` Project card is complete, covering all 15 documents in the supplied `awesome-qa-skills-skills-cli-integration-pack (1)`: architecture and ADR, portable compatibility contract, repository changes, CLI distribution, CI quality gates, authoring/DX, migration, tests, rollback and risk, DoD, implementation Epics A–H, final structure, and README changes. The attachment's Iteration 0–7, PR slicing, Later, and Optional sections are source recommendations only; per the user request they are consolidated into one v1.5 iteration, with no separate follow-up integration cards.

After inserting v1.5, the existing Project target versions shift exactly once: former `v1.5` → `v1.6`, former `v1.6` → `v1.7`, former `v1.7` → `v1.8`, and former `v1.8` → `v1.9`. Existing card themes, priorities, and current statuses are preserved; the new card was initially created as `Todo` / `P1` / `v1.5`. This schedule change does not alter the historical v1.4 closeout evidence or treat Project status as release approval or runtime proof.

Development and closeout completed (2026-09-20): the v1.5 card is now `Done` / `P1` / `v1.5`; the shifted existing cards retain their individual statuses.

On 2026-09-19 the v1.5–v1.9 insertion snapshot recorded 1/19/15/3/2 Todo cards. Only v1.5 card `PVTI_lAHOAHP1as4BjBhVzg7ufKI` moved to In Progress at development start. The recorded gates covered 324 packages, 324 valid Eval files and 135 passing tests, with zero bilingual findings and a clean diff check.

## v1.5.1 current work item (2026-09-20)

`Done`: the new `v1.5.1｜迭代｜Skill Evaluation Quality Loop` Project card is complete. Based on the [Skill Evaluation Design](./SKILL_EVALUATION_DESIGN_EN.md), [Evaluation Contract](./SKILL_EVALUATION_CONTRACT_EN.md), and [Pilot Record](./SKILL_EVALUATION_PILOTS_EN.md), it delivers the bilingual `skill-quality-review` and `skill-evaluation` Meta Skills, evidence metadata and state contract, failure classification, regression-case writer, `requirements-analysis` / `ui-test-playwright` pilot records, and synchronized quality gates and governance views.

This iteration keeps `skill-up` as the only generic Eval Engine and adds no second generic Eval, Judge, Benchmark, or Quality Score. Static, structural, evaluation, runtime, and human-review evidence remain separate; unauthorized real-model replay, trigger-selection observation, external-target execution, and business acceptance remain `NOT_RUN` / `INSUFFICIENT_EVIDENCE` and are not inferred from Project `Done`.

## v1.5.2 current work item (2026-09-20)

`Done with deferred evidence`: `v1.5.2｜迭代｜Skill Router 与 Evaluation Pilot Hardening` connects the existing `discover-testing`, Composition graph, and v1.5.1 evaluation foundation into a minimal discoverable, verifiable, and regression-ready loop. The current implementation includes the validated `skill-composition.yaml`, bilingual generated Catalogs, an independently copyable Router `reference.md`, five structured routes (new-feature quality readiness, API delivery, change and regression, performance decision, and AI feature validation), and bilingual Router Pilot Eval/trace contracts.

This work item adds no physical Skill, does not turn Composition into an installation dependency, and does not implement a server-side semantic router, automatic target execution, or multi-agent orchestration. It adds no generic Eval Engine, Judge, Benchmark runner, or Quality Score. Quality gates can verify the Manifest, generated views, bilingual structure, offline `skill.selection` evidence, and the `BLOCKED` boundary for missing selection; real-model selection, cross-model consistency, target execution, real-project benchmarks, Usage Analytics, and business routing effectiveness remain `NOT_RUN` / `BLOCKED` / `INSUFFICIENT_EVIDENCE`. The `xxx-plus` to mode migration remains deferred.

## v1.6 current work item (2026-09-22)

`ACCEPTED_WITH_LIMITATIONS`: the four v1.6 Project #4 Match Review cards (`capacity-planning`, `workload-modeling`, `requirement-change-impact-analysis`, and `quality-risk-identification`) completed project-context review, bilingual target Evals, Registry/Matrix/Matching Register synchronization, and quality gates. All four records continue to reuse existing target Skills without duplicate directories; the pinned project evidence is `naodeng/dsh-qa@6d650cae72be8fc582bc4f47d6ba48e3fc28157d`. See the [v1.6 Phase 1 project-context review](./PHASE_1_MATCH_REVIEW_EN.md).

This version adds eight project-context Eval cases (four target Skills × Chinese and English) and keeps `skill-up` as the only generic Eval Engine. Static project input, Eval output, and Project `Done` do not prove Prompt semantic equivalence, production behavior, real-model consistency, external-target execution, or business acceptance; those states remain separately recorded as `UNASSESSED` / `NOT_RUN` / `NOT_SCORED` / `INCOMPLETE` unless corresponding evidence exists. If future evidence finds a capability difference, open an enhancement/implementation card against the existing target Skill rather than creating a parallel directory.

## Phase 0 current status (2026-09-16)

`COMPLETED_WITH_LIMITATIONS`: the registry currently covers all 169 logical bilingual Skill pairs individually; every record preserves evidence paths for both `SKILL.md` files, the primary prompts, Eval structure, and `agents/openai.yaml`. The D01–D16 taxonomy source and the Matrix/Register are generated and freshness-gated. The registry contains 100 candidate records, each with six evidence fields; the Phase 0 Prompt Baseline remains pinned to `awesome-qa-prompt` commit `554178fe9b93d851ec01388597ceb7996d22bd1c` (see the [Phase 0 source register](./PHASE_0_PROMPT_BASELINE_SOURCES_EN.md)). Candidate conclusions retain `MATCH` / `MERGE` / `ENHANCE` / `NEW`, while `decision_state` remains stage-specific as `REVIEWED_WITH_LIMITATION` / `REVIEWED` / `PROPOSED`. Project-specific semantic equivalence still needs requirements, Issue/PR, or test-asset review, so these records must not directly create or change a Skill. Phase 0 ran no model, external test target, or real quality evaluation, so Quality Score / Eval execution remain `NOT_SCORED` / `NOT_RUN`; Prompt semantic equivalence, runtime behavior, and effectiveness remain `UNASSESSED`.

The typical mapping review (2026-09-16) records 20 roadmap relationships in the Registry `match_reviews`: 13 candidate mappings and 7 Existing self-reviews. The [bilingual review views](./PHASE_0_MATCH_MERGE_REVIEW_EN.md) and the Matrix/Matching Register are generated. This review records relationships, target Skills, evidence paths, and follow-up actions only; it does not authorize duplicate directories or upgrade static relationship records into semantic-equivalence, runtime-effectiveness, model-evaluation, or release-approval evidence.

The [Phase 0 closeout view](./PHASE_0_V1_4_CLOSEOUT_EN.md) registers all 35 v1.4 Project cards. The [Deprecation contract](./DEPRECATION_DECISION_CONTRACT_EN.md), [bilingual consistency contract](./BILINGUAL_CONSISTENCY_CONTRACT_EN.md), [Quality Score/Eval contract](./QUALITY_SCORE_EVAL_CONTRACT_EN.md), [Workflow/Eval/installation checklist](./WORKFLOW_EVAL_INSTALL_SYNC_EN.md), [Enhancement Sprint](./ENHANCEMENT_SPRINT_EN.md), [15-step template](./CANDIDATE_SKILL_15_STEP_TEMPLATE_EN.md), and [Shift Left milestone](./SHIFT_LEFT_MILESTONE_EN.md) keep executable rules separate. The current v1.5–v1.9 schedule is recorded above; this historical closeout does not start later versions.

## Phase 1 current work item (2026-09-14)

`ACCEPTED_WITH_DEFERRED_EVAL`: the first five v1.1 requirement-quality Skills, the following ten quality-skill cards, and the current five test-design discovery Skills have passed unified implementation-scope acceptance; the corresponding 20 Project #4 cards move to `Done`. See the [Phase 1 requirement-quality record](./PHASE_1_REQUIREMENTS_QUALITY_EN.md) for scope, card IDs, input-audit boundaries, evidence limits, and acceptance commands. Real-model Evals are deferred by the user and remain `NOT_RUN`, so semantic effectiveness, quality scoring, and release completion must not be claimed.

## Phase 3 current work item (2026-09-15)

`ACCEPTED_WITH_DEFERRED_EVAL`: the Match, RED-contract, Skill-implementation, governance-sync, and quality-gate deliverables for v3-v4 Phase 3 Batch 1 (Reliability + Security, 17 cards) and Batch 2 (Quality Engineering + AI Native, 25 cards) are complete; the current Project snapshot shows all 42 cards as `Done`. The available Project query cannot prove that the historical `In Progress → Done` transition occurred, so the transition audit remains `UNASSESSED`. Batch 2 delivers 24 bilingual physical Skill packages and records `prompt-regression-testing` as an enhancement mode inside `prompt-testing`, with no alias directory. Real-model Eval, external-target execution, quality scores, and business acceptance remain `NOT_RUN` / `NOT_SCORED` / `INCOMPLETE`. See the [v3-v4 Phase 3 record](./PHASE_3_V3_V4_EN.md).

## Phase reviews

Each phase runs Coverage, Duplicate, Match, Merge, Enhancement, Eval, Usage, and Maintenance reviews. Findings distinguish verified, failed, not run, blocked, and not applicable; static checks are not runtime proof.

## 2026-12-24 local evidence follow-up

[Current evidence](../../evidence/skill-quality/2026-12-24-provenance/threshold-defaults.json): 84 local mock boundary controls verify default 0.7 for all 42 omitted thresholds. Five bilingual pairs now declare that same threshold and receive patch versions. Validation rejects versions other than 0.12.0. Derived profiles freeze effective Judge configuration, threshold source and rubric/context hashes; manifests record validator binary identity. Suite-level Judge inheritance is fixed. Real model identity still requires per-run observation; no model runs occur here.

DT-03: quality, CLI and Eval Shell entry points check Python >=3.12 first. Native 3.9 rejection and 3.12 regressions are verified, without claiming old-version compatibility. R01 [traceability](../../evidence/skill-quality/2026-12-24-provenance/r01-traceability.json) records 341 structural mappings; original design clauses and independent acceptance remain open. R05 [historical reconciliation](../../evidence/skill-quality/2026-12-24-provenance/r05-historical-reconciliation.json) preserves package/input/language/result observations, unknown causes and missing reports. [First risk samples](../../evidence/skill-quality/2026-12-24-provenance/risk-sample-freeze.json) are frozen but not executed.

EV-02 has six bilingual pilot drafts and blank independent-label submissions. Roles remain UNASSIGNED, independence unverified and no gold established. Holdout is not prepared; calibration NOT_RUN. A coordinator must review and distribute independent copies; author intent is not a human label. No formal quality scores change. The old 42 missing-threshold count describes the pre-fix snapshot only; current fields are explicit.

Validation: all 84 threshold controls across 42 cases, CLI, bilingual checks and 18 final focused tests pass. Initial full gate: 546 tests, 539 PASS, six FAIL, one SKIPPED. Two dependency failures were fixed and ten related regressions pass; four PowerShell failures remain blocked by missing temporary runtime modules. Full gate is not marked PASS. See [validation](../../evidence/skill-quality/2026-12-24-provenance/validation.json).

### 2026-12-24 verification and holdout follow-up

Missing PowerShell modules are restored using official v7.4.13 Unix Management/Utility manifests. Local installer regressions: eight PASS, one native Windows drive test SKIPPED. The repaired full gate passes: 546 PASS and one native Windows drive SKIP out of 547 tests; 624 Eval configurations are valid. The validation record retains the initial failure.

Of R01's 40 previously unresolved candidates, 12 already have Registry DEFER decisions; their rationale and current files are reconciled. This closes decision-tracing gaps only, not implementation acceptance. The other 28 need scope/owner decisions, without forced name-based matching. See [item triage](../../evidence/skill-quality/2026-12-24-provenance/r01-unresolved-triage.json).

EV-02 now includes 60 holdout drafts, 30 per language, from ten distinct synthetic source tasks separated from the pilot payment task. Outputs within a task are correlated, not 60 independent tasks. Six high-risk tasks span both languages. The proposed generic code-review rubric does not calibrate the existing 752 case criteria. Construction styles are not gold; human labels, independence and adjudication remain unestablished. Distribute only the [reviewer packet](../../evidence/skill-quality/2026-12-24-provenance/ev02-reviewer-packet.json) and separate blank forms, excluding construction notes, old Judge results and other annotators' answers. Model execution remains NOT_RUN. Holdout results cannot tune rubric or threshold.

See the [final validation index](../../evidence/skill-quality/2026-12-24-provenance/validation.json): PowerShell is unblocked; 28 R01 scope decisions remain. EV-02 materials are prepared, but rubric approval, independent labels and adjudication remain pending; models NOT_RUN.

## Priority follow-up · offline

All 28 R01 candidates now have recovered source clauses. These are proposed incremental designs, not original historical acceptance evidence; ownership decisions remain pending. R05 classifies 1,509 observations: 69 runner initialization failures, 112 authentication reports, 22 timeout reports, 1,079 other reported errors, 211 grading rejections needing semantic review, and 16 unknown. Classifications preserve historical failures and do not prove remediation. Directory suffix language evidence remains provisional.

BI/IS-05 removes machine paths from six reference stubs and uses canonical Skill names. BI-04 aligns English to the existing Chinese 600-second timeout because no documented basis supports 900 seconds; runtime adequacy remains unverified. Five paired packages receive patch versions. EV-03 adds an offline JSON/CSV/Office existence and basic-structure checker; runner integration, case-specific business contracts, and real model artifacts remain pending. BI-01/BI-02 semantic review is still open.

[Evidence / 证据](../../evidence/skill-quality/priority-followup/r01-review.json) · [R05](../../evidence/skill-quality/priority-followup/r05-review.json)

Follow-up verification: R01 records related candidate owners and bilingual entry-contract fingerprints, with equivalence unapproved. Three paired multi-turn cases align in turns, revisions, authorization and verdict semantics; substring grading still cannot prove complete reasoning and remains open. Full gate: 547 PASS, 1 SKIPPED out of 548; two artifact tests separately PASS. CLI and bilingual checks PASS. Models NOT_RUN. See [validation](../../evidence/skill-quality/priority-followup/validation.json).

## Historical workflow coverage

The ten numbered templates now have ten paired workflow coordinators. Daily, sprint and release retain their existing entries. Specialist scenario guides remain technical references; workflow packages own coordination. New packages are 1.0.0 and EXPERIMENTAL; model and host execution are NOT_RUN.

[Coverage / 覆盖映射](../../evidence/skill-quality/workflow-template-coverage.json)

## Multi-turn grading and artifact integration

Three paired multi-turn cases now grade bounded facts including revision turns, final state, missing conditions and authorized actions instead of verdict tokens. Reject token-only answers, prompt echo, wrong fields and contradictory extra prose; arbitrary narrative semantics remain unverified. R01 records limited repository planning decisions for recovered incremental designs in the Registry; all 28 original acceptances remain open, ENHANCE is unimplemented, and DEFER is not delivery. Hash-verified R05 review supersedes coarse classification with 850 HTTP 403 reports, 69 runner initialization failures, 19 timeouts, 9 invalid Judge JSON results, 211 semantic grading rejections, 335 other unresolved roots and 16 missing or changed evidence records. HTTP denial identifies a reported failure mechanism, without proving its upstream cause or a Skill business failure.

EV-03 uses repeatable `--require-artifact CASE=PATH` relative to the newly created output-dir. Manifests separate text_status, artifact_requirements and artifact_checks. Missing or invalid artifacts downgrade the corresponding PASS case and aggregate result. Basic structure does not prove business acceptance. This batch uses fake runners, offline graders and quality checks only; models NOT_RUN.

[R01](../../evidence/skill-quality/multiturn-artifact-followup/r01-decisions.json) · [R05](../../evidence/skill-quality/multiturn-artifact-followup/r05-root-review.json)

Verification: full gate 553 PASS and 1 SKIPPED out of 554, with 644 valid Eval configs; CLI, bilingual checks, 49 focused tests and 7 grading-contract tests passed. Models NOT_RUN. See [validation](../../evidence/skill-quality/multiturn-artifact-followup/validation.json).
