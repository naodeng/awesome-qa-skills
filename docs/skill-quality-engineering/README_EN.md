<div align="right"><a href="./README.md">🇨🇳 中文</a> | <strong>🇬🇧 English</strong></div>

# Skill Quality Engineering Toolkit (SQET)

> Version: 1.1<br>
> Core model: Skill Quality Evaluation Model (SQEM)<br>
> Current status: Pilot validation

SQET is the Skill quality-engineering methodology layer for Awesome QA Skills. It covers Agent Skill design, evaluation, validation, evolution, and review. It is documentation and standards, not an installable Skill and not a second Eval Engine.

## Documentation entrypoints

- [Skill Quality Evaluation Model (SQEM)](./SKILL_QUALITY_EVALUATION_MODEL_EN.md): seven quality domains, L1-L4 validation levels, E1-E4 evidence levels, and the Quality Claim Gate.
- [Skill Eval Contract](./SKILL_EVAL_CONTRACT_EN.md): case types, judges, run metadata, failure classification, and evidence states.
- [SQEM Pilot](./SKILL_QUALITY_PILOT_EN.md): five SQEM methodology Pilot candidates, stages, metrics, and exit criteria.
- [2026-10-03 Codex Pilot evidence](../../evidence/skill-quality/2026-10-03-codex-pilot/README_EN.md): real bilingual text runs, selected single-trial Benchmarks, second-model sampling, and explicit unverified items; not business or release approval.
- [2026-10-05 Benchmark repeated sampling](../../evidence/skill-quality/2026-10-05-codex-benchmark-repeat/README_EN.md): two more pairs per existing Chinese task, retaining per-sample differences, interrupted costs, and unfinished acceptance.

Start with the [Quick Start](./QUICK_START_EN.md) for a worked path from risk to evidence.

The [Practice Guide](./PRACTICE_GUIDE_EN.md) summarizes the full workflow. Topic guidance is in the [guide index](./guides/README_EN.md).

The [current evidence review](./CURRENT_EVIDENCE_REVIEW_EN.md) records differences from the historical snapshot.

The [analytical example](./examples/analytical-skill_EN.md) links behaviors to cases and historical evidence.

[Evaluation design](./EVALUATION_DESIGN_EN.md)

[Executable example](./examples/executable-skill_EN.md) · [Router example](./examples/router-skill_EN.md)

### Templates

- [Behavior Contract](./templates/SKILL_BEHAVIOR_CONTRACT_TEMPLATE.md)
- [Evidence Report](./templates/SKILL_EVIDENCE_REPORT_TEMPLATE.md)
- [Quality CI Guide](./templates/SKILL_QUALITY_CI_GUIDE.md)
- [Quality Profile](./templates/SKILL_QUALITY_PROFILE_TEMPLATE.md)
- [Quality Profile JSON starter](./templates/SKILL_QUALITY_PROFILE_STARTER.json): a language-neutral starter structure for the validator.
- [Risk Profile](./templates/SKILL_RISK_PROFILE_TEMPLATE.md)

- [BENCHMARK_PLAN_TEMPLATE](./templates/BENCHMARK_PLAN_TEMPLATE.md)
- [JUDGE_CALIBRATION_TEMPLATE](./templates/JUDGE_CALIBRATION_TEMPLATE.md)
- [PILOT_DECISION_TEMPLATE](./templates/PILOT_DECISION_TEMPLATE.md)

## Offline validation tool

`scripts/check_skill_quality_profile.py` validates quality profiles, claims, evidence hashes and package identity. It also creates a readable summary, recommends review scope from Git changes, fingerprints a Skill package and compares a package with a historical file manifest. It checks structure and provenance. Reviewers remain responsible for judging the conclusions.

```bash
python3 scripts/check_skill_quality_profile.py validate-all
python3 scripts/check_skill_quality_profile.py summary evidence/skill-quality/profiles/functional-testing-en.json
python3 scripts/check_skill_quality_profile.py impact --base main
```

## Relationship to other repository layers

- `skills/{zh,en}/skill-engineering/` contains callable Agent Skills. SQET describes quality methods and standards; it does not replace those Skills.
- `skills/{zh,en}/.../evals/` contains each Skill's Eval configuration and cases. The root `evals/` directory provides navigation and future adapter-asset boundaries only; SQET does not create a second repository-wide case store.
- `evidence/skill-quality/` contains reviewed or runner-generated quality evidence. Without runtime evidence, keep results at `NOT_RUN`, `BLOCKED`, `UNASSESSED`, `NOT_SCORED`, or `INSUFFICIENT_EVIDENCE`.
- Website articles are site content, not Toolkit methodology entrypoints.

## Existing sources of truth

SQET reuses the repository's existing governance contracts instead of redefining the same rules:

- [Quality Score and minimum Eval contract](../governance/QUALITY_SCORE_EVAL_CONTRACT_EN.md) owns upstream static Quality Score, legacy nine-dimensional history and minimum Eval requirements; new tasks no longer assign nine-dimensional manual scores.
- [Skill Evaluation Contract](../governance/SKILL_EVALUATION_CONTRACT_EN.md) owns evidence states, failure classification, and structured Router `skill.selection` / `selected_skills` evidence.
- [Skill Evaluation Quality Loop](../governance/SKILL_EVALUATION_DESIGN_EN.md) owns the existing `skill-up`, local trace rules, and evaluation workflow boundaries.
- [Existing Skill Evaluation Pilots](../governance/SKILL_EVALUATION_PILOTS_EN.md) records the existing `requirements-analysis`, `ui-test-playwright`, and `discover-testing` Pilots.

The current SQET conclusion is therefore **Pilot validation**, not repository-wide runtime-quality proof, cross-model compatibility proof, business acceptance, or release approval. The central rule is:

```text
Quality Claim <= Available Evidence
```

When real Agents, target environments, cross-model sampling, or business-acceptance evidence are unavailable, documents and reports must state the limitation. Static gates and `skill-up validate` must not be presented as runtime-effectiveness conclusions.
