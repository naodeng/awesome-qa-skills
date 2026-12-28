<div align="right"><a href="./executable-skill.md">🇨🇳 中文</a> | <strong>🇬🇧 English</strong></div>

# Executable Skill Example

This example reviews artifact generation for `ui-test-playwright`. Browser execution requires an authorized test application.

| Behavior ID | Case | Oracle | Evidence boundary |
|---|---|---|---|
| E01 | basic-script-artifact | Extract JavaScript and check test, navigation, assertions and syntax | Artifact checks cannot prove browser execution |
| E02 | edge-incomplete-input | Review missing inputs and assumptions | Check for invented pages or data |
| E03 | domain-method-regression | Review domain constraints and assertions | Separate script, environment and Skill failures |

The [case](../../../skills/en/testing-types/ui-test-playwright/evals/cases/basic-script-artifact.yaml) uses a [script grader](../../../skills/en/testing-types/ui-test-playwright/evals/fixtures/scripts/check_playwright_output.sh). Validate configuration first, then run the Eval in an authorized environment. Retain extracted artifacts, syntax results, exit codes and limitations.

The [existing Pilot](../../governance/SKILL_EVALUATION_CONTRACT_EN.md#pilot-contracts) describes static artifact checks. Current runtime, browser and business results remain NOT_RUN. Real execution needs target, before/after state and cleanup evidence.
