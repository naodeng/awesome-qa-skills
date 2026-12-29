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

Start with the [Quick Start](./QUICK_START_EN.md) for a worked path from risk to evidence.

The [Practice Guide](./PRACTICE_GUIDE_EN.md) summarizes the full workflow. Topic guidance is in the [guide index](./guides/README_EN.md).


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
python3 scripts/check_skill_quality_profile.py summary docs/governance/data/skill-quality-profiles/functional-testing-en.json
python3 scripts/check_skill_quality_profile.py impact --base main
```

## Relationship to other repository layers

- `skills/{zh,en}/skill-engineering/` contains callable Agent Skills. SQET describes quality methods and standards; it does not replace those Skills.
- Each Skill owns its configuration and cases in `skills/{zh,en}/.../evals/`. Keep cross-Skill test inputs in `scripts/tests/fixtures/` and document their source, owner, scope and validation. Never require these fixtures at installation or runtime.
- The governance-owned [BM-01/BM-03 fixtures](../../scripts/tests/fixtures/v39-m0/fixtures.json) turn the review package’s synthetic designs into focused controls for two Skills. They do not replace Skill-local Evals. Run `python3 scripts/run_v39_m0_spike.py` to check the reference assertions and record state. Render a Codex input with `python3 scripts/render_v39_m0_codex_input.py BM-03-P01-r2`. Results and limits are in the [M0 evidence follow-up](https://github.com/naodeng/awesome-qa-skills/blob/ef49d0da844cbb2f1f7e20964896e59d4872c1bc/docs/reviews/2026-12-15-v39-m0-evidence-followup_EN.md).
- `docs/governance/data/skill-quality-profiles/` stores quality profiles bound to package fingerprints. Without runtime evidence, keep results at `NOT_RUN`, `BLOCKED`, `UNASSESSED`, `NOT_SCORED`, or `INSUFFICIENT_EVIDENCE`.
- Website articles are site content, not Toolkit methodology entrypoints.

## Existing sources of truth

SQET reuses the repository's existing governance contracts instead of redefining the same rules:

- [Quality Score and minimum Eval contract](../governance/QUALITY_SCORE_EVAL_CONTRACT_EN.md) owns upstream static Quality Score, legacy nine-dimensional history and minimum Eval requirements; new tasks no longer assign nine-dimensional manual scores.
- [Skill Evaluation Contract](../governance/SKILL_EVALUATION_CONTRACT_EN.md) owns evidence states, failure classification, and structured Router `skill.selection` / `selected_skills` evidence.
- [Skill Evaluation Quality Loop](../governance/SKILL_EVALUATION_DESIGN_EN.md) owns the existing `skill-up`, local trace rules, and evaluation workflow boundaries.
- [Existing Skill Evaluation Pilots](../governance/SKILL_EVALUATION_CONTRACT_EN.md#pilot-contracts) records the existing `requirements-analysis`, `ui-test-playwright`, and `discover-testing` Pilots.

The current SQET conclusion is therefore **Pilot validation**, not repository-wide runtime-quality proof, cross-model compatibility proof, business acceptance, or release approval. The central rule is:

```text
Quality Claim <= Available Evidence
```

When real Agents, target environments, cross-model sampling, or business-acceptance evidence are unavailable, documents and reports must state the limitation. Static gates and `skill-up validate` must not be presented as runtime-effectiveness conclusions.

## Evidence and scope

Use the [evidence report](./templates/SKILL_EVIDENCE_REPORT_TEMPLATE.md) to record the exact package, case, environment, requested and observed models, verdict and limits. Mark unknown fields `unknown`. Keep raw runs in the ignored `.skill-up-workspaces/` directory or restricted CI artifacts. Commit only sanitized, reproducible conclusions and necessary baselines.

- Copy a single package into an empty directory before checking its local imports, templates and commands. Static checks cannot establish host behavior.
- Pair a valid result with a keyword echo and a wrong decision. For generated files, check contents against the input and expected schema, including failure cases. Sample behavior only when a change warrants it and execution is authorized.
- [Workflow mapping](../../scripts/tests/fixtures/workflows/workflow-template-coverage.json) and [rule replay](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/2026-12-22-ev01-final.json) cover specific offline checks. [Historical model samples](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/2026-12-20-v22-business-batches/luna-max/index.json) and [artifact checks](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/artifact-cost-batch1/validation.json) apply only to the recorded versions and cases. Preserve failures and untested items.
- [October experiments and reruns](https://github.com/naodeng/awesome-qa-skills/tree/ef49d0da844cbb2f1f7e20964896e59d4872c1bc/evidence/skill-quality) remain in Git. All ten language packages across five Skills had changed by the [snapshot review](https://github.com/naodeng/awesome-qa-skills/blob/ef49d0da844cbb2f1f7e20964896e59d4872c1bc/docs/skill-quality-engineering/CURRENT_EVIDENCE_REVIEW_EN.md). Repeated sampling of three Chinese tasks cannot establish current behavior or statistical uplift.
