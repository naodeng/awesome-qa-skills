<div align="right"><a href="./QUICK_START.md">🇨🇳 中文</a> | <strong>🇬🇧 English</strong></div>

# SQET Quick Start

Follow one `functional-testing` review from risk through behavior, runtime evidence and a quality profile. Model runs may incur cost. This guide provides commands and does not claim that a run has occurred.

## 1. Set scope and risk

Copy the [Risk Profile template](./templates/SKILL_RISK_PROFILE_TEMPLATE.md). Record the language package, version, review scope and seven risk dimensions. Select checks using the [risk-based evaluation guide](./guides/RISK_BASED_EVALUATION_EN.md) and explain exclusions.

## 2. Link behavior to existing cases

Derive observable behavior from `SKILL.md` and its main prompt. Copy the [Behavior Contract template](./templates/SKILL_BEHAVIOR_CONTRACT_TEMPLATE.md). Record Behavior ID, severity, oracle and Case ID. Inspect existing Evals before adding cases.

## 3. Run static gates first

```bash
bash scripts/check_skills_quality.sh
```

Use the [level acceptance guide](./guides/LEVEL_ACCEPTANCE_EN.md) to determine the supported level. A valid configuration only establishes that its structure and assertions are valid.

## 4. Run with authorization and preserve evidence

```bash
SKILL_UP_WORKSPACE_ROOT=evidence/skill-quality/runs \
  bash scripts/run_skill_eval.sh skills/en/testing-types/functional-testing/evals/eval.yaml
```

The command invokes the model configured by the Eval and may incur cost. It writes the run directory under `evidence/skill-quality/runs/`. Inspect `run-manifest.json`, the raw report, case states and package fingerprint. Register report and profile references as shown in the [skill-up mapping guide](./guides/SKILL_UP_MAPPING_EN.md). Never mark an unrun case PASS.

## 5. Create and review a quality profile

Copy the [Quality Profile template](./templates/SKILL_QUALITY_PROFILE_TEMPLATE.md), then fill in the package fingerprint, scope, claims and evidence references.

```bash
python3 scripts/check_skill_quality_profile.py validate evidence/skill-quality/profiles/PROFILE.json
python3 scripts/check_skill_quality_profile.py summary evidence/skill-quality/profiles/PROFILE.json
```

`validate` checks structure and provenance. Reviewers still inspect source artifacts and conclusions. See the [guide index](./guides/README_EN.md) for Benchmark, Judge and evidence inheritance guidance.
