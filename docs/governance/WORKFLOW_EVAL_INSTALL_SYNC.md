<div align="right"><strong>🇨🇳 中文</strong> | <a href="./WORKFLOW_EVAL_INSTALL_SYNC_EN.md">🇬🇧 English</a></div>

# Workflow / Eval / 安装同步清单

本清单把全部 `testing-workflows` 包的物理路径、双语目录、最低 Eval 工件和安装入口放在同一处核对。它们包含路由器、阶段工作流和质量视角集合；本清单是文档与结构证据，不代表每个包都已在真实项目运行。

## `testing-workflows` 包

| Workflow | 中文路径 | English 路径 | Eval 结构 |
| --- | --- | --- | --- |
| `daily-testing-workflow` | `skills/zh/testing-workflows/daily-testing-workflow` | `skills/en/testing-workflows/daily-testing-workflow` | `eval.yaml` + 三类 case |
| `ai-feature-release-workflow` | `skills/zh/testing-workflows/ai-feature-release-workflow` | `skills/en/testing-workflows/ai-feature-release-workflow` | `eval.yaml` + 阶段门禁与证据交接 case |
| `discover-testing` | `skills/zh/testing-workflows/discover-testing` | `skills/en/testing-workflows/discover-testing` | `eval.yaml` + 三类 case |
| `requirement-to-test` | `skills/zh/testing-workflows/requirement-to-test` | `skills/en/testing-workflows/requirement-to-test` | `eval.yaml` + 正常/边界/失败与交接 case |
| `multi-role-quality-synthesis` | `skills/zh/testing-workflows/multi-role-quality-synthesis` | `skills/en/testing-workflows/multi-role-quality-synthesis` | `eval.yaml` + 三类 case |
| `product-quality-perspective` | `skills/zh/testing-workflows/product-quality-perspective` | `skills/en/testing-workflows/product-quality-perspective` | `eval.yaml` + 三类 case |
| `project-delivery-perspective` | `skills/zh/testing-workflows/project-delivery-perspective` | `skills/en/testing-workflows/project-delivery-perspective` | `eval.yaml` + 三类 case |
| `pr-quality-review` | `skills/zh/testing-workflows/pr-quality-review` | `skills/en/testing-workflows/pr-quality-review` | `eval.yaml` + 正常/边界/失败、权限、交接、恢复 case |
| `change-to-regression` | `skills/zh/testing-workflows/change-to-regression` | `skills/en/testing-workflows/change-to-regression` | `eval.yaml` + 正常/边界/失败、权限、交接、恢复 case |
| `qa-quality-perspective` | `skills/zh/testing-workflows/qa-quality-perspective` | `skills/en/testing-workflows/qa-quality-perspective` | `eval.yaml` + 三类 case |
| `release-testing-workflow` | `skills/zh/testing-workflows/release-testing-workflow` | `skills/en/testing-workflows/release-testing-workflow` | `eval.yaml` + 三类 case |
| `sprint-testing-workflow` | `skills/zh/testing-workflows/sprint-testing-workflow` | `skills/en/testing-workflows/sprint-testing-workflow` | `eval.yaml` + 三类 case |
| `tdd-quality-workflow` | `skills/zh/testing-workflows/tdd-quality-workflow` | `skills/en/testing-workflows/tdd-quality-workflow` | `eval.yaml` + 三类 case |
| `technical-quality-perspective` | `skills/zh/testing-workflows/technical-quality-perspective` | `skills/en/testing-workflows/technical-quality-perspective` | `eval.yaml` + 三类 case |
| `ux-quality-perspective` | `skills/zh/testing-workflows/ux-quality-perspective` | `skills/en/testing-workflows/ux-quality-perspective` | `eval.yaml` + 三类 case |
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

## 安装入口

```bash
# macOS / Linux
bash scripts/install-skills-mac.sh --tool codex --lang zh
bash scripts/install-skills-mac.sh --tool codex --lang en --dry-run

# Windows
powershell -ExecutionPolicy Bypass -File .\scripts\install-skills-windows.ps1 -Tool codex -Lang zh

# npx skills
npx skills add https://github.com/naodeng/awesome-qa-skills/tree/main/skills/zh/testing-workflows/discover-testing -g -a codex -y
```

`--lang zh|en|all` 只控制源语言，`--skill` 使用物理 slug；中文和英文同名包建议分开安装，避免互相覆盖。根安装脚本、Windows 脚本和每 Skill shortcut 均以 [安装说明](../../scripts/INSTALL_SKILLS.md) 为准。

## 验收

- 双语目录、`SKILL.md`、`agents/openai.yaml`、`evals/eval.yaml` 和三类 case 均存在。
- 安装器 dry-run 能解析语言、工具和 Skill 参数；真实安装/运行仍需用户环境验证。
- 运行 `check_docs_bilingual.py`、`validate_skill_evals.sh` 和完整质量门禁。

## 导航

- [Quality Score 与最低 Eval 契约](./QUALITY_SCORE_EVAL_CONTRACT.md)
- [双语一致性契约](./BILINGUAL_CONSISTENCY_CONTRACT.md)
- [v1.4 收口](./PHASE_0_V1_4_CLOSEOUT.md)
