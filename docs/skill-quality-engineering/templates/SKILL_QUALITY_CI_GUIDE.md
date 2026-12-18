<div align="right"><a href="./SKILL_QUALITY_CI_GUIDE_ZH.md">🇨🇳 中文</a> | <strong>🇬🇧 English</strong></div>

# Skill Quality CI Guide

## Existing gates
Run `bash scripts/check_skills_quality.sh` for repository validation. Run `bash scripts/check_skills_cli_compatibility.sh` for distribution changes. Check whether skill-up was available or validation was skipped.

## Change-based review
| Change | Review and revalidate |
|---|---|
| Description | Natural selection, positive/negative and neighbor cases |
| Prompt | Affected behavior and regression |
| References | Domain correctness and affected outputs |
| Scripts | Runtime, permissions, artifacts and side effects |
| Eval or rubric | Controls, calibration and comparability |
| Runtime or model | Corresponding compatibility and behavior |

## Gate decisions
PR checks use existing static gates. Select behavior runs by risk and record scope. Required FAIL blocks the proposed gate; BLOCKED and NOT_RUN leave it unmet. Review unknown attribution before changing the Skill. Release decisions require the owner to review critical regressions, evidence and gaps. Schedule costly sampling only within an agreed budget.

These are recommended procedures. Runtime gates require explicit CI configuration and credentials.
