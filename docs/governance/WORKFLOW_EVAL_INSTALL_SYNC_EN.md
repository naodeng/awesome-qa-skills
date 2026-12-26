<div align="right"><a href="./WORKFLOW_EVAL_INSTALL_SYNC.md">🇨🇳 Chinese</a> | <strong>🇬🇧 English</strong></div>

# Workflow / Eval / Installation Synchronization Checklist

This checklist keeps the physical paths, bilingual directories, minimum Eval artifacts, and installation entry points for all `testing-workflows` packages together. They include a router, staged Workflows, and quality-perspective collections; this checklist is documentation and structural evidence, not proof that each package ran in a real project.

## `testing-workflows` packages

| Workflow | Chinese path | English path | Eval structure |
| --- | --- | --- | --- |
| `daily-testing-workflow` | `skills/zh/testing-workflows/daily-testing-workflow` | `skills/en/testing-workflows/daily-testing-workflow` | `eval.yaml` + three case classes |
| `ai-feature-release-workflow` | `skills/zh/testing-workflows/ai-feature-release-workflow` | `skills/en/testing-workflows/ai-feature-release-workflow` | `eval.yaml` + staged gates and evidence handoff cases |
| `discover-testing` | `skills/zh/testing-workflows/discover-testing` | `skills/en/testing-workflows/discover-testing` | `eval.yaml` + three case classes |
| `requirement-to-test` | `skills/zh/testing-workflows/requirement-to-test` | `skills/en/testing-workflows/requirement-to-test` | `eval.yaml` + normal/boundary/failure and handoff cases |
| `multi-role-quality-synthesis` | `skills/zh/testing-workflows/multi-role-quality-synthesis` | `skills/en/testing-workflows/multi-role-quality-synthesis` | `eval.yaml` + three case classes |
| `product-quality-perspective` | `skills/zh/testing-workflows/product-quality-perspective` | `skills/en/testing-workflows/product-quality-perspective` | `eval.yaml` + three case classes |
| `project-delivery-perspective` | `skills/zh/testing-workflows/project-delivery-perspective` | `skills/en/testing-workflows/project-delivery-perspective` | `eval.yaml` + three case classes |
| `pr-quality-review` | `skills/zh/testing-workflows/pr-quality-review` | `skills/en/testing-workflows/pr-quality-review` | `eval.yaml` + normal/boundary/failure, permission, handoff, and recovery cases |
| `change-to-regression` | `skills/zh/testing-workflows/change-to-regression` | `skills/en/testing-workflows/change-to-regression` | `eval.yaml` + normal/boundary/failure, permission, handoff, and recovery cases |
| `qa-quality-perspective` | `skills/zh/testing-workflows/qa-quality-perspective` | `skills/en/testing-workflows/qa-quality-perspective` | `eval.yaml` + three case classes |
| `release-testing-workflow` | `skills/zh/testing-workflows/release-testing-workflow` | `skills/en/testing-workflows/release-testing-workflow` | `eval.yaml` + three case classes |
| `sprint-testing-workflow` | `skills/zh/testing-workflows/sprint-testing-workflow` | `skills/en/testing-workflows/sprint-testing-workflow` | `eval.yaml` + three case classes |
| `tdd-quality-workflow` | `skills/zh/testing-workflows/tdd-quality-workflow` | `skills/en/testing-workflows/tdd-quality-workflow` | `eval.yaml` + three case classes |
| `technical-quality-perspective` | `skills/zh/testing-workflows/technical-quality-perspective` | `skills/en/testing-workflows/technical-quality-perspective` | `eval.yaml` + three case classes |
| `ux-quality-perspective` | `skills/zh/testing-workflows/ux-quality-perspective` | `skills/en/testing-workflows/ux-quality-perspective` | `eval.yaml` + three case classes |
| `new-feature-testing-workflow` | `skills/zh/testing-workflows/new-feature-testing-workflow` | `skills/en/testing-workflows/new-feature-testing-workflow` | `evals/eval.yaml` |
| `bug-fix-verification-workflow` | `skills/zh/testing-workflows/bug-fix-verification-workflow` | `skills/en/testing-workflows/bug-fix-verification-workflow` | `evals/eval.yaml` |
| `regression-testing-workflow` | `skills/zh/testing-workflows/regression-testing-workflow` | `skills/en/testing-workflows/regression-testing-workflow` | `evals/eval.yaml` |
| `api-testing-workflow` | `skills/zh/testing-workflows/api-testing-workflow` | `skills/en/testing-workflows/api-testing-workflow` | `evals/eval.yaml` |
| `exploratory-testing-workflow` | `skills/zh/testing-workflows/exploratory-testing-workflow` | `skills/en/testing-workflows/exploratory-testing-workflow` | `evals/eval.yaml` |
| `performance-testing-workflow` | `skills/zh/testing-workflows/performance-testing-workflow` | `skills/en/testing-workflows/performance-testing-workflow` | `evals/eval.yaml` |
| `security-testing-workflow` | `skills/zh/testing-workflows/security-testing-workflow` | `skills/en/testing-workflows/security-testing-workflow` | `evals/eval.yaml` |
| `mobile-testing-workflow` | `skills/zh/testing-workflows/mobile-testing-workflow` | `skills/en/testing-workflows/mobile-testing-workflow` | `evals/eval.yaml` |
| `e2e-testing-workflow` | `skills/zh/testing-workflows/e2e-testing-workflow` | `skills/en/testing-workflows/e2e-testing-workflow` | `evals/eval.yaml` |
| `automation-development-workflow` | `skills/zh/testing-workflows/automation-development-workflow` | `skills/en/testing-workflows/automation-development-workflow` | `evals/eval.yaml` |

## Installation entry points

```bash
# macOS / Linux
bash scripts/install-skills-mac.sh --tool codex --lang zh
bash scripts/install-skills-mac.sh --tool codex --lang en --dry-run

# Windows
powershell -ExecutionPolicy Bypass -File .\scripts\install-skills-windows.ps1 -Tool codex -Lang zh

# npx skills
npx skills add https://github.com/naodeng/awesome-qa-skills/tree/main/skills/en/testing-workflows/discover-testing -g -a codex -y
```

`--lang zh|en|all` selects the source language and `--skill` uses the physical slug. Install Chinese and English same-named packages separately to avoid overwriting each other. The root installers, Windows script, and per-Skill shortcuts are documented in the [installation guide](../../scripts/INSTALL_SKILLS_EN.md).

## Acceptance

- Bilingual directories, `SKILL.md`, `agents/openai.yaml`, `evals/eval.yaml`, and three case classes exist.
- Installer dry-runs parse language, tool, and Skill parameters; real installation and execution still require user-environment verification.
- Run `check_docs_bilingual.py`, `validate_skill_evals.sh`, and the full quality gate.

## Navigation

- [Quality Score and minimum Eval contract](./QUALITY_SCORE_EVAL_CONTRACT_EN.md)
- [Bilingual consistency contract](./BILINGUAL_CONSISTENCY_CONTRACT_EN.md)
- [v1.4 closeout](./PHASE_0_V1_4_CLOSEOUT_EN.md)
