<div align="right"><a href="./QUALITY_SCORE_EVAL_CONTRACT.md">🇨🇳 Chinese</a> | <strong>🇬🇧 English</strong></div>

# Quality Score and Minimum Eval Contract

Historical background: this contract previously defined nine-dimensional Quality Score and minimum Eval artifacts; the current policy below governs new static scores. Quality Score rates Skill-package design; it does not certify runtime effectiveness, business acceptance, or release approval. v3.9-RC permits static scoring from reviewable Skill, Prompt, Eval, and documentation evidence. Without current-package execution evidence, `eval_execution` remains `NOT_RUN` and `quality_score` can be at most `PARTIALLY_SCORED`; do not claim runtime effectiveness from a static score.

## Current static scoring policy (2026-12-25)

New tasks use NVIDIA SkillEvaluator **1.5.0** native `quality-check` with default rules. Stop duplicating nine-dimensional manual point assignment, project-specific weights or a second static total. See the [integration and migration guide](../integrations/SKILLEVALUATOR_INTEGRATION_EN.md) for execution, CI, four-dimensional weights and artifacts.

- Retain native scores, grades, findings, tool version, threshold and package-content hashes separately for full EN/ZH package paths. Do not convert grades to Stable/Beta or calculate deltas against legacy nine-dimensional scores.
- Native run reports are the source for new static scores. Existing Registry `quality_score`, historical reports and their SCORED/PARTIALLY_SCORED states retain their historical meaning. Do not overwrite them with four-dimensional data or use them to gate new static scoring tasks.
- A score PASS means only that static rules meet the run's threshold. Without model execution, `eval_execution` remains NOT_RUN. Behavior assertions, artifact content, semantic Judges, human calibration, business acceptance and release approval remain separate.
- Initial CI is advisory to collect a baseline: low scores remain FAIL, execution/evidence gaps remain BLOCKED. Review full-catalog findings and false positives before strict score enforcement.

The nine-dimensional rules and Phase 0 notes below explain historical records and no longer require new point assignment. Human-calibration, minimum-Eval and evidence-retention requirements remain effective.

## Historical nine-dimensional scoring (no new assignment)

| Dimension | Points |
| --- | ---: |
| Problem Value | 15 |
| Scope Clarity | 10 |
| Input Quality | 10 |
| Analysis Depth | 15 |
| Output Actionability | 15 |
| Evidence Quality | 10 |
| Reusability | 10 |
| Eval Coverage | 10 |
| Documentation | 5 |

Thresholds are `>=80 Stable`, `70–79 Beta`, `60–69 Experimental`, and `<60 Reject / Redesign`. The total and band describe Skill-package design quality, not runtime stability or business effectiveness.

### v3.9-RC scoring anchors

Use six anchors for each dimension, scaled by that dimension's maximum. The current weights produce integer point values at each anchor.

| Anchor | Ratio | Evidence interpretation |
| --- | ---: | --- |
| 0 | 0% | Inspected evidence directly shows the dimension is absent, contradictory, or unusable; missing information alone is not a zero. |
| 1 | 20% | Some relevant material exists, but major gaps block the dimension's primary use. |
| 2 | 40% | Partially meets the dimension, with multiple material gaps. |
| 3 | 60% | Meets the minimum usable bar, with meaningful limitations or improvement needs. |
| 4 | 80% | Strong evidence and performance, with only bounded minor gaps. |
| 5 | 100% | Complete, consistent, reviewable evidence with no material gap found for the dimension. |

When evidence is insufficient, a file is missing, or the dimension cannot be judged, mark it `UNASSESSED`, not zero. Each score cites relative paths and headings/line numbers from both language packages and records rationale, gaps, and confidence.

### Dimension review cues

- **Problem Value:** Specific target users, problem, and bounded expected value.
- **Scope Clarity:** Clear triggers, scope, non-goals, authorization, and risk boundaries.
- **Input Quality:** Defined sources, missing/conflicting-input handling, assumptions, and validation.
- **Analysis Depth:** Methods, steps, decision logic, risks, and exceptions sufficient for the stated goal.
- **Output Actionability:** Clear, executable, traceable outputs that guide next actions.
- **Evidence Quality:** Conclusions trace to inputs, evidence, and constraints without fabrication or unsupported inference.
- **Reusability:** Transferable/configurable rules that work in an independently installable Skill package.
- **Eval Coverage:** Eval artifacts cover success, incomplete-information, and scope/risk-boundary paths, with assertions that distinguish correct behavior from key errors.
- **Documentation:** SKILL, Prompt, metadata, references, and bilingual content are complete, consistent, and usable.

### Bilingual aggregation and evidence state

- Include all 307 canonical Skills in the Registry. Candidate, Planned, Existing, and Experimental status does not itself add or subtract points.
- Score EN and ZH separately across all nine dimensions and compute each language total. The canonical total is the lower of the two language totals; assign the band from that lower total so one language cannot mask a gap in the other.
- `quality_score.state` may be `SCORED` when all nine dimensions have evidence for both languages. If any dimension is `UNASSESSED` or current-package execution evidence is missing, use `PARTIALLY_SCORED`; retain assessed dimensions and language scores, but do not infer a canonical band for the incomplete record.
- Missing current-package execution does not prevent review of static Skill/Eval design. Score `Eval Coverage` from the Eval artifacts themselves; record execution separately in `eval_execution` / readiness. A single run proves one terminal result for that input; it does not establish stability or a flake rate.
- Preserve semantic FAILs as limitations and evidence; never rewrite them as PASS or treat Eval PASS as a nine-dimension score.
- After an Enhance/Merge change, retain before/after scores and unassessed dimensions; if no prior score exists, record `no prior score`.

### Independent human-judge calibration

For v3.9-RC, perform one blinded human review of 60 existing W3 case IDs; do not rerun skill-up. Select 30 EN and 30 ZH case IDs, with 10 per language from `basic-success`, `edge-incomplete-input`, and `edge-scope-boundary`. Include up to five FAILs per stratum; include all boundary FAILs when fewer than five exist, then fill remaining slots with PASS cases selected using fixed random seed `20261214`. Force the EN `production-trace-to-eval/basic-success` PASS/FAIL conflict into the same case ID and retain both input fingerprints and outputs for separate blinded judgments; the sample therefore contains 60 case IDs and 61 output observations.

The human reviewer judges each output independently without seeing its existing PASS/FAIL, using the frozen Skill and Eval input. Acceptance is calculated over 61 output observations: at least 90% raw agreement overall, Cohen's κ of at least 0.80, and 100% agreement on sampled scope/safety-boundary outputs. If κ is undefined because of label distribution, report `INCONCLUSIVE`. Report case-ID sample sizes by stratum and explain the 61-observation counting rule. Do not extrapolate this stratified sample to overall accuracy, stability, or flake rate across all 806 cases. Preserve disagreements and original labels; record human adjudication without silently rewriting Eval results.

## Minimum Eval

Every new or modified Skill requires:

- `evals/eval.yaml`;
- a success-path case;
- an incomplete-information case;
- a scope-or-risk-boundary case.

Eval may verify only the declared output contract, input audit, and evidence boundary. Without a model, dependency, real target, or permission, record `blocked` / `NOT_RUN`; do not call it passing.

## Current Phase 0 state

The current v1.4 governance work verified package structure, documentation, generators, and local quality rules. That phase did not run models or real test targets, so it produced no Quality Score and did not upgrade any Skill's runtime-effectiveness conclusion; the Registry remained `NOT_SCORED` at that Phase 0 checkpoint. v3.9-RC scoring follows the separate design-quality rules above, updates the Registry only after each batch is confirmed, and must not be written as runtime-effectiveness evidence.

```bash
bash scripts/validate_skill_evals.sh
python3 scripts/validate_skill_eval_rules.py
bash scripts/check_skills_quality.sh
```

- [Skill Quality Gate](../SKILL_QUALITY_GATE_EN.md)
- [Skill Lifecycle](../SKILL_LIFECYCLE_EN.md)
- [v1.4 Release DoD](./RELEASE_DOD_V1_4_EN.md)
