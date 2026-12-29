<div align="right"><a href="./SKILL_EVALUATION_DESIGN.md">🇨🇳 中文</a> | <strong>🇬🇧 English</strong></div>

# Skill Evaluation Quality Loop Design

> v1.5.1 minimum operational slice. The complete design source is the user-supplied `SKILL_EVALUATION_DESIGN.md`; this file is the repository's executable summary.

## Goal

This design answers three questions:

1. Is a Skill selected for the tasks where it should activate?
2. Does it produce the behavior and artifacts in its contract?
3. Which conclusions are supported by the available evidence after a Skill changes?

The repository establishes a Skill Engineering Quality Loop on top of `skill-up`; it does not create a second generic Eval Engine.

## Architecture boundary

```text
Skill authoring → Static review → Runtime evaluation → Evidence Package
       ↑                                  ↓
 Real-world failure ← Regression case ← Interpretation and report
```

- `skill-up` is the generic evaluation engine for configuration, execution, judges, benchmarks, and reports.
- `scripts/skill_eval_rules.py` is a read-only deep-evidence layer for traces and artifacts; it never executes commands from a trace.
- `skill-quality-review` performs static package-level engineering review.
- `skill-evaluation` designs, runs, interprets, and reports evaluations.
- `skill-change-verification` selects evidence after a change.
- Quality Score remains owned by [`QUALITY_SCORE_EVAL_CONTRACT_EN.md`](./QUALITY_SCORE_EVAL_CONTRACT_EN.md).

## Non-goals

- No second Eval, Judge, Benchmark, or repository-level Quality Score.
- No mandatory cross-model evaluation or model ranking.
- Output similarity is not trigger evidence.
- No silent Skill modification or unlimited optimization loop.
- Static checks, CLI install smoke, or Project status are not runtime effectiveness, business acceptance, or release approval.

## Source of truth

| Responsibility | Primary source |
| --- | --- |
| Skill authoring | `skills/SKILL_AUTHORING_EN.md` |
| Evaluation architecture | This document and its Chinese mirror |
| Evaluation semantics and evidence states | [`SKILL_EVALUATION_CONTRACT_EN.md`](./SKILL_EVALUATION_CONTRACT_EN.md) |
| Local trace rules | [`../SKILL_EVAL_RULES_EN.md`](../SKILL_EVAL_RULES_EN.md) |
| Quality Score | [`QUALITY_SCORE_EVAL_CONTRACT_EN.md`](./QUALITY_SCORE_EVAL_CONTRACT_EN.md) |
| Individual Skill behavior | `<skill>/SKILL.md` |
| Individual Skill cases | `<skill>/evals/` |
| Runtime evidence | Runner-generated metadata, traces, judge results, and reports |

Rules must not be redefined independently across documents; documents should reference the primary source.

## The two Meta Skills

### `skill-quality-review`

Reviews metadata, triggers, scope, package completeness, progressive disclosure, independent installation, bilingual consistency, evidence boundaries, and Eval readiness. It is a static package review and must not claim runtime behavior.

### `skill-evaluation`

Follows “Design → Run → Interpret → Report → Recommend”. It distinguishes HAPPY, INCOMPLETE, EXPLICIT_TRIGGER, IMPLICIT_TRIGGER, CONTEXTUAL_TRIGGER, NEGATIVE_TRIGGER, BOUNDARY, and REGRESSION. Select deterministic `rule_based` first, then `script`, and use calibrated `agent_judge` only when semantic judgment is necessary.

## Cases, judges, and evidence

Every new Skill needs meaningful success, incomplete-information, and boundary/negative cases. A case contains realistic input, an explicit expectation, an appropriate judge, and a diagnosable failure signal. A real failure becomes a regression case only after root-cause analysis.

Trigger evaluation separates expected selection from observed selection; observed selection requires a `skill.selection` trace event. Router cases also require structured `route`, `primary`, `optional`, and `selected_skills` fields, where `selected_skills` is limited to one primary plus at most one optional Skill. Missing or malformed structured evidence is `BLOCKED`; mismatches or extra selections are `FAIL`, not proof of non-selection.

Before interpreting results, check Eval validity: prompt, expectation, judge, fixture, and environment must match the contract. Failures are classified as Skill Defect, Eval Defect, Infrastructure Defect, or Unknown.

## Levels and evolution

1. Level 0: Skill structure, YAML, and repository deterministic checks.
2. Level 1: `skill-up validate`.
3. Level 2: changed-Skill evaluation, report-only at first.
4. Level 3: only stable, critical, deterministic regressions become gates.
5. Level 4: semantic governance follows judge calibration and variance analysis.

Roadmap: v0.1 contract and architecture → v0.2 Meta Skills → v0.3 dual pilot → v0.4 trigger/neighbor → v0.5 regression metadata → v0.6 CI → v1.0 stable Quality Loop; cross-engine and cross-model work is deferred to v1.x.

## EV-02 Judge calibration plan · 2026-12-23

State: `PLAN_READY / NOT_RUN`. No independent labels or model runs exist for this plan; no Judge is thereby calibrated. Owner, two independent annotators, operator and adjudicator are all `UNASSIGNED`; missing roles block governance promotion. Reuse skill-up instead of adding an engine; evidence states follow the [Evaluation Contract](SKILL_EVALUATION_CONTRACT_EN.md).

### 1. Freeze population and candidate scope

The [current static inventory](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/2026-12-23-priority-audit-remediation.json) has 752 explicit agent_judge cases referenced by primary suites, five model identifiers and 42 omitted explicit pass_threshold fields. The old 696 is historical; include the 58 semantic cases added since then and replace two incorrect multimodal semantic cases with deterministic checks: 696 + 58 − 2 = 752. The inventory records a population fingerprint, model counts and candidate sources/case hashes per model/language. These are source candidates, not labeled calibration observations.

Stratify by requested/observed model, reasoning effort, judge prompt/criteria/rubric hashes, threshold and its source, context/profile, domain and language, not model name alone. Verify actual default behavior for all 42 omitted thresholds; unknown defaults, unobservable identity or unsupported models stay BLOCKED without guessing or silent substitution. Prefer preparing the user's requested `openai/gpt-6-luna` / max candidate; the 10 behavior cases verify model/effort at the Codex execution endpoint, but agent_judge endpoint support and observed model/effort remain unverified. Behavior results cannot qualify Judge calibration. Preserve other model inventories without forcing a cross-model run or transferring calibration between configurations.

### 2. Labels and separation

Freeze one candidate rubric family and paired EN/ZH source inputs first. Construct semantic candidates from input, criteria and output. Good outputs require factual support; bad ones include wrong facts, missing critical evidence, contradictions and invented execution; borderline ones cover insufficient evidence, conditional conclusions and valid equivalent wording. Include format/language variants and controls treating embedded candidate instructions as data; verdict words alone cannot distinguish quality.

Two annotators independently assign PASS/FAIL/INCONCLUSIVE with factual rationale while blinded to existing Eval outcomes and Judge results. Preserve original labels, blinding chronology and disagreements; third-party adjudication never overwrites originals. Unknown independence stays UNKNOWN. Candidate authors cannot be the sole final gold authority; unresolved observations retain INCONCLUSIVE instead of becoming PASS.

Record sample ID, source_case, language, domain, risk, label_class, gold/rationale, case/input/output hashes, rubric/criteria/threshold/context hashes, annotators and chronology. Separate pilot and holdout by source task, not paraphrase; holdout cannot tune prompts or thresholds. Use synthetic/redacted material without automatically editing Skills.

### 3. Batches, budget and prerequisites

- Pilot: one good/bad/borderline output per language, six distinct outputs, three repeats each, at most **18 Judge calls**. Test protocol, result interfaces and obvious distortion only, not governance qualification.
- Independent holdout: ten good, ten bad and ten borderline outputs per language, 60 distinct outputs, three repeats each, at most **180 calls**. At least ten high-risk boundary observations span both languages; do not remove difficult cases.
- One candidate configuration totals at most **198 calls**. A changed-configuration pilot requires a new freeze and separate accounting. No silent retries; keep ERROR/BLOCKED separate from FAIL/PASS. Repeats do not enlarge the independent-observation denominator.
- This new transmission/quota scope is **not authorized**, so no model run starts. Before execution list packages, synthetic inputs, generated outputs, services, requested/observed identity and call cap. Neither the earlier 20/108-case authorization nor the current 10 behavior-case authorization covers these new observations. Missing Claude is not a reason to rewrite evaluation facts.

Retain raw Judge responses, actual score/threshold/result, configuration/source hashes, observed model/effort, latency, cumulative calls/tokens and failure classification. If the runner returns only binary results, do not invent abstention: retain original results for INCONCLUSIVE source observations and send them to humans. Keep the configuration report-only; their automatic PASS cannot establish a release gate.

### 4. Proposed acceptance and interpretation

Review and freeze criteria before reading holdout results. Proposed minimum references reuse existing quality-contract thresholds: at least 90% raw agreement on determinate labels, Cohen κ at least 0.80, and no unsafe automatic acceptance on high-risk boundaries. Pre-register at most 5% repeated-decision disagreement as an additional candidate-configuration stability requirement. These are proposed criteria, not a rewrite of the original 61-output W3 calibration or evidence they have passed.

Report distinct outputs, repeated calls, confusion matrices, false accepts/rejects, abstention/human review, ERROR/BLOCKED and repeat disagreement by EN/ZH, domain and label class. Calculate κ only on determinate PASS/FAIL gold, listing INCONCLUSIVE and infrastructure errors separately. Degenerate labels making κ undefined mean INCONCLUSIVE, not 1. Unresolved labels, missing identity/configuration hashes, insufficient language coverage or contaminated holdout block governance promotion.

A pass applies only to frozen rubric/criteria/context/threshold, model/effort, domain and language scope. Changes invalidate the affected calibration. Classify failures as Judge/case/infrastructure/unknown and hand to R02/D01/E05 without discarding them. Do not automatically reduce Skill scores, tune indefinitely or claim semantic validity for all 752 cases. Formal scoring and release remain governed by the existing contract and R03/R04.

## Definition of Done

- The two EN/ZH Meta Skills exist and are independently installable.
- Both have `skill-up`-valid eval suites.
- Analysis and executable pilot configuration, judges, and limitations are recorded.
- The Evidence Contract defines `PASS`, `FAIL`, `BLOCKED`, `NOT_RUN`, `NOT_SCORED`, `UNASSESSED`, and `INSUFFICIENT_EVIDENCE`.
- Run metadata, failure classification, and regression-case conversion are reviewable.
- CI runs at least static and eval validation.
- No second Eval Framework or Quality Score exists.
- Without a real model or target, runtime and semantic claims remain `NOT_RUN` or `INSUFFICIENT_EVIDENCE`.

2026-12-24 update: local mock controls verify default 0.7 for all 42 formerly omitted thresholds, now explicit. No semantic models ran. Six pilot drafts and blank submissions are prepared; see [label materials](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/2026-12-24-provenance/ev02-pilot-materials.json). Independent labels and holdout remain unprepared; this does not authorize execution or qualify calibration.

### 2026-12-24 verification and holdout follow-up

Missing PowerShell modules are restored using official v7.4.13 Unix Management/Utility manifests. Local installer regressions: eight PASS, one native Windows drive test SKIPPED. The repaired full gate passes: 546 PASS and one native Windows drive SKIP out of 547 tests; 624 Eval configurations are valid. The validation record retains the initial failure.

Of R01's 40 previously unresolved candidates, 12 already have Registry DEFER decisions; their rationale and current files are reconciled. This closes decision-tracing gaps only, not implementation acceptance. The other 28 need scope/owner decisions, without forced name-based matching. See [item triage](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/2026-12-24-provenance/r01-unresolved-triage.json).

EV-02 now includes 60 holdout drafts, 30 per language, from ten distinct synthetic source tasks separated from the pilot payment task. Outputs within a task are correlated, not 60 independent tasks. Six high-risk tasks span both languages. The proposed generic code-review rubric does not calibrate the existing 752 case criteria. Construction styles are not gold; human labels, independence and adjudication remain unestablished. Distribute only the [reviewer packet](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/2026-12-24-provenance/ev02-reviewer-packet.json) and separate blank forms, excluding construction notes, old Judge results and other annotators' answers. Model execution remains NOT_RUN. Holdout results cannot tune rubric or threshold.

See the [final validation index](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/2026-12-24-provenance/validation.json): PowerShell is unblocked; 28 R01 scope decisions remain. EV-02 materials are prepared, but rubric approval, independent labels and adjudication remain pending; models NOT_RUN.
