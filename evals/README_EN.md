<div align="right"><a href="./README.md">🇨🇳 中文</a> | <strong>🇬🇧 English</strong></div>

# Root Skill Eval Directory Boundary

## Default source of truth

Each Skill's local `eval.yaml` and `cases/` are the default source of truth for its Eval, located at:

```text
skills/{zh,en}/<category>/<skill>/evals/
```

Evaluation design, configuration, and cases should be maintained with the corresponding Skill so that the Skill remains independently installable, reviewable, and evolvable. The root `evals/` directory does not move, copy, or redeclare existing Skill-local cases.

## What may live at the root

Only separately designed assets with an explicit owner belong at the root, such as:

- runner-adapted cross-Skill composition assets;
- aggregation or comparison assets that explicitly serve multiple Skills;
- evaluation guidance coupled to repository governance gates.

Every new root asset must state its input sources, scope, execution method, evidence artifacts, and relationship to Skill-local Evals. It must not become a second Eval Engine or an implicit repository-wide case store.

## v3.9-RC M0 benchmark spike

The governance-owned [BM-01/BM-03 fixtures](benchmarks/v39-m0/fixtures.json) turn the review package’s synthetic designs into focused controls for two Skills. They do not replace Skill-local Evals. Run `python3 scripts/run_v39_m0_spike.py` to check the reference assertions and record state. Render a Codex input with `python3 scripts/render_v39_m0_codex_input.py BM-03-P01-r2`. Results and limits are in the [M0 evidence follow-up](https://github.com/naodeng/awesome-qa-skills/blob/ef49d0da844cbb2f1f7e20964896e59d4872c1bc/docs/reviews/2026-12-15-v39-m0-evidence-followup_EN.md).

## Quality-claim boundary

An Eval configuration can pass static or structural checks without proving model, Agent, target-environment, or business outcomes. Content that was not executed must remain `NOT_RUN`, `BLOCKED`, `UNASSESSED`, `NOT_SCORED`, or `INSUFFICIENT_EVIDENCE`; it must not be promoted to a quality pass, runtime-compatibility claim, or release approval.

See the [SQET entrypoint](../docs/skill-quality-engineering/README_EN.md) and [Skill Evaluation Contract](../docs/governance/SKILL_EVALUATION_CONTRACT_EN.md) for methodology and status definitions.
