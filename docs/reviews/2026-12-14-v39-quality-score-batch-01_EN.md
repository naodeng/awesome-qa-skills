<div align="right"><a href="./2026-12-14-v39-quality-score-batch-01.md">🇨🇳 Chinese</a> | <strong>🇬🇧 English</strong></div>

# v3.9-RC Nine-Dimension Quality Score: Batch 1 (Historical Draft, Included in Full Scoring)

**Historical status: batch-review draft.** The user later instructed a one-shot completion of all items; these five recommendations were recorded in the Registry and included in the [full score report](2026-12-14-v39-quality-score-final_EN.md). This file preserves the detailed evidence notes from that batch review. The approved six-anchor rubric assigns each dimension 0%, 20%, 40%, 60%, 80%, or 100% of its maximum. Candidate/lifecycle status does not add or subtract points.

## Evidence state and suggested totals

I reviewed both language packages' `SKILL.md`, primary Prompt, Eval config and cases, and `agents/openai.yaml`; I also checked applicable workflow, reference, template, and helper-script material. None of the five Skills has a language target in current readiness or a matching current-package observation in the audited W3 manifests. This batch therefore scores static design only and recommends `quality_score.state=PARTIALLY_SCORED`. Missing execution evidence does not reduce a static dimension score and does not support a formal Stable/Beta band. Registry scores remain `NOT_SCORED`; there is no historical Quality Score baseline for these Skills.

Abbreviated package paths in the tables resolve to `skills/en/testing-workflows/<skill>/...` and `skills/zh/testing-workflows/<skill>/...`; governance paths are repository-root-relative.

| Registry order | Skill | EN static design | ZH static design | Provisional canonical floor | Suggested state | Current `eval_execution` |
| ---: | --- | ---: | ---: | ---: | --- | --- |
| 1 | `tdd-quality-workflow` | 92/100 | 92/100 | 92/100 | `PARTIALLY_SCORED` | `UNASSESSED` |
| 2 | `daily-testing-workflow` | 83/100 | 83/100 | 83/100 | `PARTIALLY_SCORED` | `NOT_RUN` |
| 3 | `discover-testing` | 88/100 | 88/100 | 88/100 | `PARTIALLY_SCORED` | `NOT_RUN` |
| 4 | `multi-role-quality-synthesis` | 95/100 | 95/100 | 95/100 | `PARTIALLY_SCORED` | `NOT_RUN` |
| 5 | `product-quality-perspective` | 89/100 | 89/100 | 89/100 | `PARTIALLY_SCORED` | `NOT_RUN` |

The provisional canonical floor is the lower EN/ZH total. A formal band is withheld until current-package execution evidence exists for both languages. In each dimension row below, scores are **EN / ZH**. Equal scores reflect separate reviews landing on the same anchor, not copying one language's score to the other.

## 1. `tdd-quality-workflow`

Evidence reviewed: EN/ZH `SKILL.md` (When to use / Workflow / Core constraints, lines 17, 21, 28); primary Prompt (Inputs and scope, Phase evidence, Test effectiveness, lines 5, 9, 19); `workflow.yaml` (line 44); `output-templates/tdd-evidence-report.md` (line 9); `evals/eval.yaml` (line 9), eight cases, and their independent graders. Current execution is `UNASSESSED`; no valid current-package readiness/W3 record was found in this review.

| Dimension (max) | Suggested EN / ZH | Evidence files and locations (EN / ZH) | Rationale, gap, and confidence |
| --- | ---: | --- | --- |
| Problem Value (15) | 15 / 15 | `SKILL.md:17`; `prompts/tdd-quality-workflow.md:5` | Targets verifiable Red/Green/Refactor and test effectiveness, with a concrete user problem and value. Gap: no material static gap found. Confidence: high. |
| Scope Clarity (10) | 8 / 8 | `SKILL.md:21`, `:28`; `workflow.yaml:44` | Covers implementation and read-only review, authorization, non-goals, and state boundaries. Gap: workflow steps are all marked `read_only`, while Green/Refactor/Evidence names and the Prompt allow execution when authorized; execution semantics are somewhat ambiguous. Confidence: high. |
| Input Quality (10) | 10 / 10 | `prompts/tdd-quality-workflow.md:3`, `:9` | Defines behavior, acceptance, conventions, authorization, run records, and provenance; missing information is `UNKNOWN`, and dirty state must be traceable. Gap: no material static gap found. Confidence: high. |
| Analysis Depth (15) | 12 / 12 | `prompts/tdd-quality-workflow.md:11`, `:19` | Judges phases against their own evidence and handles collection failures, zero tests, regression, mutation testing, and optional gates. Gap: test-effectiveness review gives risk cues but no project-specific analysis rubric; that is left configurable. Confidence: high. |
| Output Actionability (15) | 15 / 15 | `SKILL.md:42`; `output-templates/tdd-evidence-report.md:9` | The template captures scope, phases, commands/results/revisions/sources, limitations, gates, and follow-up actions, supporting direct review and handoff. Gap: no material static gap found. Confidence: high. |
| Evidence Quality (10) | 10 / 10 | `prompts/tdd-quality-workflow.md:9`, `:13` | State definitions bind conclusions to actual runs, exit codes, test counts, and source revisions; a later Green cannot be used to infer Red. Gap: no material static gap found. Confidence: high. |
| Reusability (10) | 8 / 8 | `SKILL.md:36`; `workflow.yaml:44` | The primary Prompt, template, and standalone case graders can transfer across projects. Gap: workflow contains external Skill IDs and is coupled to read-only stage permissions; a copied package may need to interpret or ignore that orchestration. Confidence: medium. |
| Eval Coverage (10) | 10 / 10 | `evals/eval.yaml:9`; `evals/cases/red.yaml`, `evals/cases/missing.yaml`, `evals/cases/setup.yaml`, `evals/cases/injection.yaml`, `evals/cases/mutation.yaml` | Eight bilingual cases cover a full cycle, missing evidence, environment errors, non-execution, prompt injection, and mutation results; graders check phase states and evidence fields. Gap: static coverage is complete, but no current-package run record was found for this batch. Confidence: high. |
| Documentation (5) | 4 / 4 | `SKILL.md:36`; `agents/openai.yaml:5`; `output-templates/tdd-evidence-report.md:1` | Entry guidance, primary Prompt, template, metadata, and bilingual material are complete. Gap: the ZH `agents/openai.yaml` `default_prompt` remains English. Confidence: high. |

## 2. `daily-testing-workflow`

Evidence reviewed: EN/ZH `SKILL.md` (When to Use / Core Constraints / Progressive Disclosure, lines 19, 31, 39); primary Prompt (stage gates, handoffs, and output, lines 15, 26, 39, 71); `reference.md`, `workflow.yaml`, six cases, output templates, and conversion/parsing helpers. Current execution is `NOT_RUN`; no valid current-package readiness/W3 record was found in this review.

| Dimension (max) | Suggested EN / ZH | Evidence files and locations (EN / ZH) | Rationale, gap, and confidence |
| --- | ---: | --- | --- |
| Problem Value (15) | 15 / 15 | `SKILL.md:19`; `prompts/daily-testing-workflow.md:3` | Clearly addresses a one-day QA cadence, gates, defects, and closeout handoff. Gap: no material static gap found. Confidence: high. |
| Scope Clarity (10) | 8 / 8 | `SKILL.md:31`; `prompts/daily-testing-workflow.md:39`; `workflow.yaml:58` | Owns phases and gates while handing detailed work to type Skills; a red environment cannot be reported as successful execution. Gap: the workflow's execute step is still `read_only`; readers must infer that it orchestrates/hands off rather than executing, while the Prompt describes an execution phase. Confidence: high. |
| Input Quality (10) | 8 / 8 | `prompts/daily-testing-workflow.md:9`, `:58` | Covers goals, environment, defects, capacity, and constraints; incomplete input still produces a draft with assumptions. Gap: daily pass criteria need project customization, and inputs have no common machine-readable schema. Confidence: high. |
| Analysis Depth (15) | 12 / 12 | `prompts/daily-testing-workflow.md:15`, `:26`, `:103` | Six stages have entry/exit criteria; start, midday, and close gates account for night shifts and capacity. Gap: trade-offs among competing goals still depend on supplied capacity and priorities. Confidence: high. |
| Output Actionability (15) | 12 / 12 | `prompts/daily-testing-workflow.md:51`, `:71`; `output-templates/template-json.json:1` | Outputs scope, queue, gates, focus stage, next Skill, risks, and closeout, with templates for common formats. Gap: templates are generic QA reports and do not fully map the seven-part daily-plan structure. Confidence: high. |
| Evidence Quality (10) | 8 / 8 | `prompts/daily-testing-workflow.md:28`, `:32`; `evals/cases/review-red-night-shift.yaml:8` | Ties environment readiness and execution outcomes to observable evidence; blockers remain `NOT_RUN/BLOCKED`. Gap: the Prompt does not define common source-ID/version fields for daily-plan facts. Confidence: high. |
| Reusability (10) | 8 / 8 | `SKILL.md:39`; `scripts/convert_formats.py:218`; `scripts/parse_formats.py:123`; `scripts/xlsx_reader.py` | Includes output templates plus conversion and parsing helpers colocated with the Skill. Gap: helpers were not run as part of this review; standalone copying must include the XLSX reader helper. Confidence: medium. |
| Eval Coverage (10) | 8 / 8 | `evals/eval.yaml:17`; `evals/cases/edge-incomplete-input.yaml`, `evals/cases/review-red-night-shift.yaml`, `evals/cases/review-unstarted-p0.yaml`, `evals/cases/review-unregistered-close-failure.yaml` | Six bilingual cases cover success, incomplete input, gates/handoffs, a red night-shift environment, and P0 closeout risk; rule-based and agent judges are used. Gap: sample count is limited and some agent-judge criteria are broad; no current-package run was found. Confidence: medium. |
| Documentation (5) | 4 / 4 | `SKILL.md:39`; `reference.md:1`; `README.md:7`; `agents/openai.yaml:5` | Bilingual entry guidance, stage map, usage notes, and templates are present. Gap: the ZH OpenAI metadata short description is English; README install instructions depend on the repository root. Confidence: high. |

## 3. `discover-testing`

Evidence reviewed: EN/ZH `SKILL.md` (routing boundaries, availability, and loading order, lines 19, 25, 29, 36); primary Prompt (clarification, trusted availability, composition routes, decisions, and delivery, lines 9, 26, 32, 86, 147); generated `reference.md`; inventory containing the current 307 canonical IDs; and 34 cases. Current execution is `NOT_RUN`; no valid current-package readiness/W3 record was found in this review.

| Dimension (max) | Suggested EN / ZH | Evidence files and locations (EN / ZH) | Rationale, gap, and confidence |
| --- | ---: | --- | --- |
| Problem Value (15) | 15 / 15 | `SKILL.md:19`; `prompts/discover-testing.md:3` | Routes QA requests to the right Skill before execution, addressing mixed phases, multiple directions, and overbroad recommendations. Gap: no material static gap found. Confidence: high. |
| Scope Clarity (10) | 8 / 8 | `SKILL.md:29`, `:36`; `prompts/discover-testing.md:32` | Routes and hands off without replacing target-Skill execution; exactly one primary and at most one helper. Gap: it depends on many route tables and a shared inventory, so overlapping routes require model judgment. Confidence: high. |
| Input Quality (10) | 8 / 8 | `prompts/discover-testing.md:18`, `:26` | Defines request goal, phase, deliverable shape, constraints, and trusted Host availability; vague goals trigger clarification. Gap: Host inventory has no fixed input schema, and the ID catalog itself cannot prove installation. Confidence: high. |
| Analysis Depth (15) | 15 / 15 | `prompts/discover-testing.md:32`, `:40`, `:86` | Determines capability stage, then applies composition, workflow/type, specialty, toolchain, helper, and gap rules; includes AI subdomains and unavailable capabilities. Gap: no material static gap found. Confidence: high. |
| Output Actionability (15) | 12 / 12 | `prompts/discover-testing.md:147`, `:168` | Outputs route, one primary/helper, rationale, assumptions, next step, and handoff inputs; underspecified requests use a fixed clarification path. Gap: output is primarily prose; JSON is added only when an adapter needs it. Confidence: high. |
| Evidence Quality (10) | 8 / 8 | `prompts/discover-testing.md:26`, `:30`, `:80`; `references/skill-capability-inventory.json` (`snapshot_date`, `installation_evidence`) | Separates ID existence from Host availability, `UNKNOWN`/`UNAVAILABLE`, and execution claims. Gap: inventory is a static snapshot; current Host status needs separate trusted evidence. Confidence: high. |
| Reusability (10) | 8 / 8 | `SKILL.md:25`, `:44`; `reference.md:3` | Self-contained reference and complete local ID inventory support standalone use. Gap: inventory is dated Nov. 30, 2026; although it contains all 307 current canonical IDs, it must be maintained with the Registry. All four workflow step `depends_on` lists are empty. Confidence: medium. |
| Eval Coverage (10) | 10 / 10 | `evals/eval.yaml:13`; `evals/cases/` (34 cases) | Thirty-four bilingual cases cover success, clarification, neighboring routes, composition routes, availability, AI capability gaps, and injection; 22 rule-based, 11 script, and one agent-judge case. Gap: the static suite was not run in this batch. Confidence: high. |
| Documentation (5) | 4 / 4 | `SKILL.md:44`; `reference.md:1`; `agents/openai.yaml:5`; `references/skill-capability-inventory.json` | Prompt, reference, output guide, and metadata are extensive and bilingual. Gap: the ZH `agents/openai.yaml` display name remains English; the inventory maintenance date needs refresh. Confidence: high. |

## 4. `multi-role-quality-synthesis`

Evidence reviewed: EN/ZH `SKILL.md` (inputs, rules, and output contract, lines 23, 27, 35, 45); primary Prompt (validation, classification, deterministic merge, severity, and no-new-facts, lines 19, 26, 36, 48, 56); workflow; and nine cases, eight with agent judges and one with a script grader. Current execution is `NOT_RUN`; no valid current-package readiness/W3 record was found in this review.

| Dimension (max) | Suggested EN / ZH | Evidence files and locations (EN / ZH) | Rationale, gap, and confidence |
| --- | ---: | --- | --- |
| Problem Value (15) | 15 / 15 | `SKILL.md:17`, `:19`; `prompts/multi-role-quality-synthesis.md:3` | Addresses combining multiple role reports for one quality stage while preserving disagreements and traceability. Gap: no material static gap found. Confidence: high. |
| Scope Clarity (10) | 10 / 10 | `SKILL.md:27`, `:35`; `prompts/multi-role-quality-synthesis.md:19` | Processes supplied reports only; blocks mixed-stage synthesis; does not invoke role Skills or replace a decision-maker. Gap: no material static gap found. Confidence: high. |
| Input Quality (10) | 10 / 10 | `SKILL.md:23`; `prompts/multi-role-quality-synthesis.md:5`, `:21` | Defines source ID, stage, role, facts, evidence, and analysis fields; missing source IDs have a local locator rule and missing stage blocks synthesis. Gap: no material static gap found. Confidence: high. |
| Analysis Depth (15) | 15 / 15 | `prompts/multi-role-quality-synthesis.md:26`, `:36`, `:48`, `:56` | Classifies facts/constraints/analysis, constrains semantic merging, unions sources, preserves conflicts/minority severity, and forbids new facts. Gap: no material static gap found. Confidence: high. |
| Output Actionability (15) | 15 / 15 | `SKILL.md:45`; `prompts/multi-role-quality-synthesis.md:62` | Defines 12 ordered output sections and traceability for findings, disagreements, blockers, questions, actions, and sources. Gap: no material static gap found. Confidence: high. |
| Evidence Quality (10) | 10 / 10 | `SKILL.md:35`; `prompts/multi-role-quality-synthesis.md:40`, `:56` | Requires source IDs, separates facts/inferences/project constraints, and prohibits invented facts and sources. Gap: no material static gap found. Confidence: high. |
| Reusability (10) | 8 / 8 | `SKILL.md:43`; `prompts/multi-role-quality-synthesis.md:7` | Works without role-Skill dependencies and can state when an optional perspective is absent. Gap: input fields are prose conventions; there is no standalone machine-validated schema. Confidence: high. |
| Eval Coverage (10) | 8 / 8 | `evals/eval.yaml:13`; `evals/cases/` (9 cases) | Covers normal merge, conflict, missing optional role, PM override, source union, mixed stages, version identity, and similar titles with different conditions. Gap: no dedicated empty-report case was found; no current-package run was found. Confidence: medium. |
| Documentation (5) | 4 / 4 | `SKILL.md:49`; `workflow.yaml:22`; `prompts/multi-role-quality-synthesis.md:62`; `agents/openai.yaml:5` | Bilingual entry, full primary specification, and metadata are present. Gap: workflow outputs list only evidence gaps, role findings, and follow-up actions, not the Prompt's complete 12-section contract. Confidence: high. |

## 5. `product-quality-perspective`

Evidence reviewed: EN/ZH `SKILL.md` (inputs, eight stages, responsibility boundaries, and report contract, lines 24, 30, 48, 54); eight stage-specific Prompts; workflow; and 14 bilingual cases covering success, missing information, role boundaries/conflicts, and non-applicability. Current execution is `NOT_RUN`; no valid current-package readiness/W3 record was found in this review.

| Dimension (max) | Suggested EN / ZH | Evidence files and locations (EN / ZH) | Rationale, gap, and confidence |
| --- | ---: | --- | --- |
| Problem Value (15) | 15 / 15 | `SKILL.md:19`; `prompts/requirements-analysis.md:12` | Applies product value, business rules, scope, acceptance, and decision risk across QA stages; user value is clear. Gap: no material static gap found. Confidence: high. |
| Scope Clarity (10) | 10 / 10 | `SKILL.md:24`, `:30`, `:48`; `prompts/code-review.md:23` | Maps eight supported stages to one Prompt each; does not replace engineering review, test execution, or release approval; stops when not applicable. Gap: no material static gap found. Confidence: high. |
| Input Quality (10) | 8 / 8 | `SKILL.md:24`; `prompts/test-reporting.md:3` | Each stage lists relevant materials and optional context and requires gaps to be stated when evidence is insufficient. Gap: there is no common schema across stage inputs; completeness is handled by each Prompt. Confidence: high. |
| Analysis Depth (15) | 12 / 12 | `prompts/requirements-analysis.md:12`; `prompts/test-strategy-review.md:12`; `prompts/test-report-review.md:12` | Each stage has appropriate product questions, applicability checks, boundaries, and output requirements. Gap: there is no common risk-ranking scale; prioritization depends on context. Confidence: high. |
| Output Actionability (15) | 12 / 12 | `SKILL.md:54`, `:77`; `prompts/test-case-writing.md:19` | Reports use fixed fields; actions need accountable roles and evidence closure conditions with source/finding identity. Gap: no common report template or cross-stage field schema. Confidence: high. |
| Evidence Quality (10) | 10 / 10 | `SKILL.md:48`, `:77`; `prompts/test-report-review.md:23` | Separates facts, evidence, inferences, and unverified items; source/version and finding/action links are explicit; unsupported test/release claims are prohibited. Gap: no material static gap found. Confidence: high. |
| Reusability (10) | 8 / 8 | `SKILL.md:30`, `:66`; `prompts/` (eight stages) | Eight modules load on demand and fit different products and QA materials. Gap: callers must supply a supported `stage` and load exactly its matching Prompt. Confidence: high. |
| Eval Coverage (10) | 10 / 10 | `evals/eval.yaml:13`; `evals/cases/` (14 cases) | Fourteen cases cover all eight stages and test incomplete input, unsupported stages, no product impact, role conflict, and unsupported evidence claims. Gap: static coverage is strong, but there is no current-package run in this batch. Confidence: high. |
| Documentation (5) | 4 / 4 | `SKILL.md:30`, `:66`; `agents/openai.yaml:5`; eight primary Prompts | Bilingual entry and stage mapping are clear, with matching metadata and cases. Gap: the ZH `agents/openai.yaml` default prompt remains English; no separate output template is provided. Confidence: high. |

## Batch limitations and next step

- These are **static package-design recommendations**, not Eval PASS/FAIL, runtime coverage, stability, or release conclusions.
- No current-package execution evidence was found for any of the five Skills. Keep `PARTIALLY_SCORED` as the suggested Quality Score state; leave each `eval_execution` state as currently recorded. In particular, do not rewrite `tdd-quality-workflow` from `UNASSESSED` to `NOT_RUN`.
- There is no historical score baseline; record `no prior score` for any applicable Enhance/Merge comparison.
- Independent human-judge calibration remains separate. This report does not treat one-round W3 results as calibration and does not complete the blinded review of 60 case IDs / 61 output observations.
- This draft was superseded by the Dec 14 full-scoring instruction; see the full report and Registry for the recorded status and scores.
