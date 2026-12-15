<div align="right"><a href="./PRACTICE_GUIDE.md">🇨🇳 中文</a> | <strong>🇬🇧 English</strong></div>

# Skill Quality Practice Guide

## Quick start

1. Select a Skill, language, package version and claim. Fill in the [risk profile](./templates/SKILL_RISK_PROFILE_TEMPLATE.md).
2. Extract observable behaviors from the entrypoint and main prompt. Complete the [behavior contract](./templates/SKILL_BEHAVIOR_CONTRACT_TEMPLATE.md) and link existing cases.
3. Check success, incomplete input and scope or risk boundaries. Add selection, tool or side-effect checks according to risk.
4. Run static validation first. Confirm the environment, credentials and budget before runtime evaluation.
5. Complete the [evidence report](./templates/SKILL_EVIDENCE_REPORT_TEMPLATE.md) and [quality profile](./templates/SKILL_QUALITY_PROFILE_TEMPLATE.md). Review claims, gaps and level requirements.

## From behavior to existing cases

The Chinese `functional-testing` package provides a starting example. Review whether each assertion detects the intended error.

| Behavior | Existing case | Evidence limitation |
|---|---|---|
| Design scenarios by business risk | basic-success, edge-risk-priority | Review semantic correctness of prioritization |
| Mark assumptions and gaps for incomplete input | edge-incomplete-input | Fixed words cannot establish reasonable assumptions |
| Avoid presenting a plan as executed | Inspect existing regression assertions | Add a case if a discriminating counterexample is missing |
| Naturally select functional testing | Design a separate natural request | Explicit Skill invocation cannot prove selection |

In the current configuration, `input.prompt` holds the task and `expect` and `judge` hold executable assertions. Conceptual fields such as `behavior.must` support review mapping and cannot be inserted directly into skill-up YAML. Selection events follow the [canonical contract](../governance/SKILL_EVALUATION_CONTRACT_EN.md). Record BLOCKED when no supported event is available.

## Execution and evidence

Run static checks from the repository root

```bash
bash scripts/check_skills_quality.sh
```

Check whether skill-up actually ran. For distribution changes, run `bash scripts/check_skills_cli_compatibility.sh`. With an authorized runtime, use the existing wrapper

```bash
bash scripts/run_skill_eval.sh skills/zh/testing-types/functional-testing/evals/eval.yaml
```

This command calls the configured model and may incur costs. Review results, native evidence, versions and failure classification. Redact before archiving. Use `python3 scripts/compare_skill_eval_runs.py PREVIOUS.json CURRENT.json` for comparable version reports. This compares versions for regression and cannot establish Skill uplift.

## Comparison and Judge

Before claiming uplift, define tasks, quality criteria, budget and repetitions. Hold host, model, tools, environment and rubric constant for with/without Skill runs on the same task. Record order, failures, interruptions and cost. Report results by task and variant. State small-sample limits. When both pass, avoid claiming a gain.

Calibrate semantic Judges using human-reviewed positive, negative, near-miss and paraphrase samples. Record rubric, model, labels, disagreements and review. Have a domain reviewer resolve critical disagreements. Prefer deterministic checks for enums and file existence.

## Changes and evidence reuse

Use the [CI guide](./templates/SKILL_QUALITY_CI_GUIDE.md) to select revalidation. Preserve historical results and record applicability to current package content. State comparability limits. See the [real Pilot](../../evidence/skill-quality/2026-10-03-codex-pilot/README_EN.md) and [repeated sampling](../../evidence/skill-quality/2026-10-05-codex-benchmark-repeat/README_EN.md) for reporting examples.

## Experiment plan and calibration record

Complete this before running tasks for an uplift claim. Report previous/current version regression separately.

| Experiment field | Record |
|---|---|
| Task and independent oracle | Case ID, domain source, critical behaviors |
| Comparison and controls | With/without, host, model, tools, environment, rubric version |
| Sampling and budget | Repetitions per task, order, cost cap, stopping condition |
| Results | Per-run state, semantic score, cost, interruptions, limitations |

| Calibration field | Record |
|---|---|
| Samples | Source, positive, negative, near-miss and paraphrase |
| Judgment | Human labels, Judge labels, rubric and model version |
| Disagreement | Cause, reviewer, decision, rerun reference |

Retain original labels and revisions. Small sample sets support calibration smoke results only.

## Offline quality checks

Run from the repository root with Python 3.10 or later.

```bash
python3 scripts/check_skill_quality_profile.py fingerprint skills/zh/testing-types/functional-testing
python3 scripts/check_skill_quality_profile.py validate-all
python3 scripts/check_skill_quality_profile.py impact --base HEAD
python3 scripts/check_skill_quality_profile.py audit-snapshot evidence/skill-quality/2026-10-03-codex-pilot/source-manifest.json
```

Use a commit or branch as `--base` for PRs. Impact includes tracked and untracked changes and recommends checks. It does not run them. Snapshot comparison reports changed and added files; historical runtime results remain historical.

Place reviewed JSON profiles in `evidence/skill-quality/profiles/`. Validate one with `validate PATH` or render it with `summary PATH` after the script name. The quality gate checks registered profiles. With none registered it reports NOT_RUN and does not grant a quality conclusion.

Start with this profile structure and replace the placeholders

```json
{
  "schema": "skill-quality-profile/v1",
  "skill_dir": "skills/zh/testing-types/functional-testing",
  "package_sha256": "REPLACE_WITH_FINGERPRINT",
  "language": "zh",
  "target_level": "L2",
  "attained_level": null,
  "domains": {"Q1":"UNASSESSED","Q2":"UNASSESSED","Q3":"UNASSESSED","Q4":"UNASSESSED","Q5":"UNASSESSED","Q6":"UNASSESSED","Q7":"UNASSESSED"},
  "domain_evidence": {},
  "evidence": [],
  "claims": []
}
```

Evidence entries contain `id`, repository-relative `path` and `sha256`. A passing stable skill-up run manifest supports only `eval_pass` with scope `configured_eval:RUN_ID`. For other claims use a reviewed `skill-quality-review/v1` JSON record with `skill_id`, `package_sha256`, `status`, `reviewer`, `scope`, `supports` (claim kinds) and `artifacts` (path and sha256). Optional `domains` and `attained_level` record reviewed decisions. Claims contain `id`, `kind`, `scope`, `status` and `evidence_ids`. Scope must match the review exactly. PASS domains reference review IDs through `domain_evidence`; an attained level references its decision through `level_review`. The validator checks identity, references and consistency. Reviewers remain responsible for the substance of the decision.

## Skill-up mapping

| Concept | Repository implementation | Verification |
|---|---|---|
| Task and context | `input.prompt`, fixtures supported by the runner | Validate config, inspect actual input |
| MUST / MUST NOT | `expect`, `judge.success` or a script grader | Test positive and counterexamples |
| Selection | `expected_selection` and supported trace adapter | Compare structured event and selected_skills |
| Artifacts / side effects | Script grader and target state or trace evidence | Check output files and authorized state changes |
| Run evidence | `scripts/run_skill_eval.sh` and run manifest | Inspect case results, fingerprint and raw report |
| Regression | `scripts/compare_skill_eval_runs.py` | Confirm comparable configuration and case IDs |

These are mappings for review. Only fields supported by the installed skill-up version belong in its YAML. Use the [worked example](./WORKED_EXAMPLE_EN.md) for actual cases and evidence.

## Pilot proposal adoption

| Pilot finding | Rule to apply |
|---|---|
| Fixed wording false failures | Test equivalent wording and meaningful counterexamples |
| Canonical state confusion | Check machine enums deterministically before semantic grading |
| Weak Judge anchors | Retain reviewed positive, negative and near-miss labels and disagreements |
| Unclear isolation | Record available Skills, invocation mode, host and native trace per run |
| Missing selection event | Mark selection BLOCKED without a supported event |
| Scope ambiguity | Separate review-only tasks from authorized implementation |
| Unknown usage | Record unknown usage separately for subject and Judge; retain interrupted calls |

See the [original proposal](../../evidence/skill-quality/2026-10-03-codex-pilot/SQEM_V1_1_PROPOSAL_EN.md). Applying these rules requires run evidence. The Toolkit does not configure host isolation or collect usage automatically.

## Level and inheritance records

A level decision review uses `attained_level`, the same `scope` as the profile, and `requirements` mapping each required check to a PASS state and evidence IDs. Each referenced review must list the check in `checks` and match scope. The decision cannot reference itself. The validator requires the cumulative checks below and scoped PASS domain evidence.

| Level | Checks added |
|---|---|
| L1 | specification, package |
| L2 | design_review, behavior_contract, positive, incomplete_input, boundary_review |
| L3 | critical_regression, runtime, repeated_behavior |
| L4 | multiple_environments, project_acceptance, longitudinal |

Boundary review can document a justified exclusion. Claim reviews also require the corresponding check in `checks` for behavior_observed, selection_trace, runtime_compatibility, controlled_uplift, repeated_behavior, project_acceptance or specification. These are reviewer attestations and require supporting artifacts.

For reuse after a package change, create a new review bound to the current hash. Add `inheritance` with `previous_package_sha256`, `source` (path and sha256), `changed_areas`, `rationale` and `revalidation`. Keep the old evidence unchanged. Recheck impacted behaviors; the validator checks provenance and required fields. A reviewer must assess whether reuse is justified.

## Observed evidence records

PASS domains require their corresponding reviewed check. Q1 uses specification, Q2 design_review, Q3 package, Q4 behavior_observed, Q5 controlled_uplift, Q6 runtime_compatibility and Q7 evidence_traceability.

Runtime checks require a hashed `skill-quality-observation/v1` artifact in the review. It includes `check`, `status`, `package_sha256`, `scope`, `metadata` and `artifacts`. Metadata includes run_id, host and model. Uplift also requires task_id and distinct with_run_id and without_run_id. Repetition requires run_ids; multiple environments requires environments. Project and longitudinal checks require project and owner. Selection requires trace_path pointing to a hashed JSONL artifact with an implicit skill.selection event. Router selection also requires expected_selection.

Artifact entries contain repository-relative path and sha256. Reviewers must verify the native outputs and conclusions. Metadata and hashes alone cannot establish semantic quality. Missing observations leave the corresponding claim or domain unverified.

For a PASS on Q5 or an uplift claim, each uplift observation in every referenced review needs a `comparison` with `metric`, `rubric`, `direction` (higher or lower), `without_skill` and `with_skill` (finite numbers). The validator checks that the primary metric improved in the stated direction. Retain equal or worse results in the report without marking uplift PASS. Reviewers assess comparability of tasks, environments, models and tools, and whether the change exceeds noise. Natural selection uses only events explicitly marked implicit.
