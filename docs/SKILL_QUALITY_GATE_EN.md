<div align="right"><a href="./SKILL_QUALITY_GATE.md">🇨🇳 Chinese</a> | <strong>🇬🇧 English</strong></div>

# Skill Quality Gate

## Static scoring and project gates

New static scores invoke NVIDIA SkillEvaluator 1.5.0 `quality-check` with default rules. The project no longer maintains another static weighting system or requires manual nine-dimensional rescoring. Scores, grades and findings come directly from native reports; legacy scores and bands remain historical and are not converted to new scores.

```bash
python3 -m pip install -r requirements-skillevaluator.txt
python3 scripts/run_skillevaluator.py --all
```

The upstream default threshold, 70, applies only to this static quality check. Initial CI is advisory: score FAIL remains visible without blocking; tool/evidence failures remain BLOCKED. Actual outputs, artifact content, semantic judgments and release approval keep their own verification requirements; static PASS cannot replace them.

Bilingual parity, independent installation, versions, metadata and repository structure remain checked by `bash scripts/check_skills_quality.sh` without creating a second score. `python3 scripts/generate_skill_governance_matrix.py --check` still checks Registry and historical Matrix/Register consistency; legacy quality_score does not gate new static scoring tasks.

See the [SkillEvaluator integration guide](integrations/SKILLEVALUATOR_INTEGRATION_EN.md) for commands, native reports and migration boundaries.

## Minimum Eval standard

Every new or modified Skill has `evals/eval.yaml` and at least success, insufficient-information, and scope/risk-boundary cases. Evals verify output contracts and evidence boundaries. Missing environments, dependencies, or permissions are `blocked`, never passed.

See the [Quality Score and minimum Eval contract](governance/QUALITY_SCORE_EVAL_CONTRACT_EN.md) for reviewable fields and boundaries; current governance records remain `NOT_SCORED` / `NOT_RUN` without real evaluation.
