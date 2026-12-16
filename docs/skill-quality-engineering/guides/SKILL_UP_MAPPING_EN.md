<div align="right"><a href="./SKILL_UP_MAPPING.md">🇨🇳 中文</a> | <strong>🇬🇧 English</strong></div>

# Skill-up Mapping and End-to-End Example

This guide traces an existing `functional-testing` case from a behavior requirement to a run manifest and Quality Profile. It inspects configuration and existing source files only. No model was run. Use the run command only with authorization and an approved budget.

## 1. Link a behavior contract to a case

Fill one behavior requirement:

| Field | Example |
|---|---|
| Behavior ID | B01 |
| Behavior | Cover the known payment callback timeout risk in a functional test plan |
| Severity | High |
| Oracle | Check payment risk, priority, boundaries and failure paths, then review semantics |
| Case ID | basic-success |
| Limitation | Phrase matching is a basic guard and cannot establish correct risk analysis by itself |

The source is [basic-success.yaml](../../../skills/en/testing-types/functional-testing/evals/cases/basic-success.yaml). It uses `input.prompt` for the task and `expect.must_contain` / `must_not_contain` plus `judge.success` for machine-checkable conditions. Do not add conceptual `behavior.must` fields to skill-up YAML. Use the repository's current Eval for the supported schema.

The case's key assertions include:

```yaml
expect:
  must_contain:
    - "payment"
  must_not_contain:
    - "TODO"
    - "I cannot"

judge:
  type: rule_based
  success:
    - output_matches:
        all:
          - "task understanding"
          - "(risk|priority)"
          - "(boundary|limit)"
          - "(exception|negative|failure)"
```

These are text rules. They do not prove domain semantics. B01's oracle also requires a human to check the output against the task facts.

## 2. Validate the Eval configuration

```bash
skill-up validate skills/en/testing-types/functional-testing/evals/eval.yaml
```

PASS means the configuration is valid. It does not mean the case has run or the model behaved correctly.

## 3. Run and inspect source evidence

With authorization, an available model and an accepted cost, use the repository runner:

```bash
bash scripts/run_skill_eval.sh skills/en/testing-types/functional-testing/evals/eval.yaml
```

By default, output is written to `.skill-up-workspaces/functional-testing/runs/<run-directory>/`. Inspect `run-manifest.json` and its referenced raw `report.json`. Check the Skill package hash, matching `input_fingerprint` before and after the run, run and case states, engine and model details. Report failures, interruptions and unreported values as observed.

## 4. Archive the complete run directory

Before running, ensure tasks contain no personal or restricted business data. Retain `run-manifest.json` and its referenced raw report. Review other files under the run directory against repository evidence policy before archiving them.

```bash
mkdir -p evidence/skill-quality/runs
cp -R .skill-up-workspaces/functional-testing/runs/<run-directory> evidence/skill-quality/runs/
shasum -a 256 evidence/skill-quality/runs/<run-directory>/run-manifest.json
```

Preserve the directory layout so `raw_report_path` in the manifest still resolves. Do not edit the report or manifest. If data needs redaction, rerun with a task that contains no sensitive data.

## 5. Add the run reference to a profile

Get the current package fingerprint:

```bash
python3 scripts/check_skill_quality_profile.py fingerprint skills/en/testing-types/functional-testing
```

Put the returned value in the Quality Profile's `package_sha256`. Reference the run manifest in `evidence`. The claim scope must contain the manifest's actual `run_id`:

```json
{
  "id": "eval-run-<RUN_ID_SUFFIX>",
  "path": "evidence/skill-quality/runs/<run-directory>/run-manifest.json",
  "sha256": "<64-character digest returned by shasum>"
}
```

When both the run manifest and raw report show a stable PASS, add an `eval_pass` claim with scope `configured_eval:<run_id>`. This claim only means that configured Eval passed. It does not replace behavior, natural-selection, compatibility or uplift claims.

## 6. Validate the profile and retain observed states

```bash
python3 scripts/check_skill_quality_profile.py validate evidence/skill-quality/profiles/functional-testing-en.json
python3 scripts/check_skill_quality_profile.py summary evidence/skill-quality/profiles/functional-testing-en.json
```

The validator checks package hash, manifest, raw report hash and case results. Before committing, check repository-relative paths and have a reviewer inspect the raw output and B01 semantic oracle. Keep NOT_RUN when no run exists. Use BLOCKED when a run is inconclusive. Never derive PASS from static configuration.

## Uplift review

Q5 requires separate with-Skill and without-Skill runs for the same task. Their Run IDs must differ. Predefine the primary metric, rubric, direction and minimum meaningful change. Mark Q5 or an uplift claim PASS only when the comparison supports improvement. See [Benchmark design](./BENCHMARK_DESIGN_EN.md) and the [Benchmark Plan template](../templates/BENCHMARK_PLAN_TEMPLATE.md).
