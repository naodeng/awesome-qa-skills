<div align="right"><a href="./QUALITY_SCORE_EVAL_CONTRACT.md">🇨🇳 Chinese</a> | <strong>🇬🇧 English</strong></div>

# Quality Score and Minimum Eval Contract

Historical background: this contract previously defined nine-dimensional Quality Score and minimum Eval artifacts; the current policy below governs new static scores. Quality Score rates Skill-package design; it does not certify runtime effectiveness, business acceptance, or release approval. v3.9-RC permits static scoring from reviewable Skill, Prompt, Eval, and documentation evidence. Without current-package execution evidence, `eval_execution` remains `NOT_RUN` and `quality_score` can be at most `PARTIALLY_SCORED`; do not claim runtime effectiveness from a static score.

## Current static scoring policy (2026-12-25)

New tasks use NVIDIA SkillEvaluator **1.5.0** native `quality-check` with default rules. Stop duplicating nine-dimensional manual point assignment, project-specific weights or a second static total. See the [integration and migration guide](../integrations/SKILLEVALUATOR_INTEGRATION_EN.md) for execution, CI, four-dimensional weights and artifacts.

- Retain native scores, grades, findings, tool version, threshold and package-content hashes separately for full EN/ZH package paths. Do not convert grades to Stable/Beta or calculate deltas against legacy nine-dimensional scores.
- Native run reports are the source for new static scores. Existing Registry `quality_score`, historical reports and their SCORED/PARTIALLY_SCORED states retain their historical meaning. Do not overwrite them with four-dimensional data or use them to gate new static scoring tasks.
- Use `NOT_SCORED` when the current package has no score. Never carry a prior version’s score forward without evidence.
- A score PASS means only that static rules meet the run's threshold. Without model execution, `eval_execution` remains NOT_RUN. Behavior assertions, artifact content, semantic Judges, human calibration, business acceptance and release approval remain separate.
- Initial CI is advisory to collect a baseline: low scores remain FAIL, execution/evidence gaps remain BLOCKED. Review full-catalog findings and false positives before strict score enforcement.

The nine dimensions below explain historical records. Minimum Eval and evidence retention still apply. Human calibration is deferred under the [roadmap](SKILL_GOVERNANCE_ROADMAP_EN.md).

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

- That historical batch covered the 307 canonical Skills then in the Registry. Candidate, Planned, Existing, and Experimental status does not itself add or subtract points.
- Score EN and ZH separately across all nine dimensions and compute each language total. The canonical total is the lower of the two language totals; assign the band from that lower total so one language cannot mask a gap in the other.
- `quality_score.state` may be `SCORED` when all nine dimensions have evidence for both languages. If any dimension is `UNASSESSED` or current-package execution evidence is missing, use `PARTIALLY_SCORED`; retain assessed dimensions and language scores, but do not infer a canonical band for the incomplete record.
- Missing current-package execution does not prevent review of static Skill/Eval design. Score `Eval Coverage` from the Eval artifacts themselves; record execution separately in `eval_execution` / readiness. A single run proves one terminal result for that input; it does not establish stability or a flake rate.
- Preserve semantic FAILs as limitations and evidence; never rewrite them as PASS or treat Eval PASS as a nine-dimension score.
- After an Enhance/Merge change, retain before/after scores and unassessed dimensions; if no prior score exists, record `no prior score`.

### Historical calibration

The [W3 sampling and decision rules](https://github.com/naodeng/awesome-qa-skills/blob/29e76dae3549909298907a1a17a9a6eedfd77a1f/docs/governance/QUALITY_SCORE_EVAL_CONTRACT_EN.md) covered 60 case IDs and 61 outputs. Independence remains unverified. Preserve the original decisions and failures. These records cannot establish acceptance of current packages.

## Minimum Eval

Every new or modified Skill requires:

- `evals/eval.yaml`;
- a success-path case;
- an incomplete-information case;
- a scope-or-risk-boundary case.

Eval may verify only the declared output contract, input audit, and evidence boundary. Without a model, dependency, real target, or permission, record `blocked` / `NOT_RUN`; do not call it passing.

## Local validation

```bash
bash scripts/validate_skill_evals.sh
python3 scripts/validate_skill_eval_rules.py
bash scripts/check_skills_quality.sh
```

- [Skill Quality Gate](../SKILL_QUALITY_GATE_EN.md)
- [Skill Lifecycle](../SKILL_LIFECYCLE_EN.md)
- [Release checks](./SKILL_GOVERNANCE_V1_EN.md#release-checks)
