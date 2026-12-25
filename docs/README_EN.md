<div align="right"><a href="./README.md">🇨🇳 中文</a> | <strong>🇬🇧 English</strong></div>

# Documentation map

Browse project documentation by task and topic. New users can start with the root [README](../README_EN.md); contributors creating or updating Skills can start with the [authoring guide](../skills/SKILL_AUTHORING_EN.md).

## Scenarios, templates and examples

Open a package guide when needed. The standalone prompts have been consolidated into their namesake Skills. Use the main prompt for execution. Shared templates now live with the Skills that use them.

- [accessibility-testing](../skills/en/testing-types/accessibility-testing/references/scenario-guide.md) · Keyboard, screen reader and zoom
- [ai-assisted-testing](../skills/en/testing-types/ai-assisted-testing/references/scenario-guide.md) · Measure selection value
- [api-testing](../skills/en/testing-types/api-testing/references/scenario-guide.md) · Contract and version workflow
- [automation-testing](../skills/en/testing-types/automation-testing/references/scenario-guide.md) · Selection and payback
- [bug-reporting](../skills/en/testing-types/bug-reporting/references/scenario-guide.md) · Verify a fix or reopen
- [cross-system-e2e-testing](../skills/en/testing-types/cross-system-e2e-testing/references/scenario-guide.md) · Cross-system journey
- [daily-testing-workflow](../skills/en/testing-workflows/daily-testing-workflow/references/scenario-guide.md) · Daily report and health
- [functional-testing](../skills/en/testing-types/functional-testing/references/scenario-guide.md) · Decision and state coverage
- [manual-testing](../skills/en/testing-types/manual-testing/references/scenario-guide.md) · Exploration session
- [mobile-testing](../skills/en/testing-types/mobile-testing/references/scenario-guide.md) · Devices and interruptions
- [performance-testing](../skills/en/testing-types/performance-testing/references/scenario-guide.md) · Capacity and recovery
- [regression-test-selection](../skills/en/testing-types/regression-test-selection/references/scenario-guide.md) · Regression workflow
- [release-testing-workflow](../skills/en/testing-workflows/release-testing-workflow/references/scenario-guide.md) · Release and rollback rehearsal
- [requirement-to-test](../skills/en/testing-workflows/requirement-to-test/references/scenario-guide.md) · New feature handoff
- [requirements-analysis](../skills/en/testing-types/requirements-analysis/references/scenario-guide.md) · From rules to acceptance
- [security-testing](../skills/en/testing-types/security-testing/references/scenario-guide.md) · Control verification
- [skill-prose-review](../skills/en/skill-engineering/skill-prose-review/references/scenario-guide.md) · Tutorial and troubleshooting templates
- [sprint-testing-workflow](../skills/en/testing-workflows/sprint-testing-workflow/references/scenario-guide.md) · Sprint cadence and retrospective
- [test-case-reviewer](../skills/en/testing-types/test-case-reviewer/references/scenario-guide.md) · Close the review loop
- [test-case-writing](../skills/en/testing-types/test-case-writing/references/scenario-guide.md) · One decision per case
- [test-reporting](../skills/en/testing-types/test-reporting/references/scenario-guide.md) · Audience and denominators
- [test-strategy](../skills/en/testing-types/test-strategy/references/scenario-guide.md) · Adapt strategy to maturity
- [ui-test-selenium](../skills/en/testing-types/ui-test-selenium/references/scenario-guide.md) · Locators, waits and interactions

## Find and install Skills

- [Complete Skill index](./catalog/skills-index_EN.md): browse names and purposes by category.
- [Composition routes](./catalog/skills-composition_EN.md): see five structured task routes, primary/optional Skills, and navigation relationships. These routes guide selection; they do not orchestrate or execute Skills automatically.
- [Skill relationship graph](./catalog/skills-graph_EN.md): browse directory and capability relationships.
- [Skills CLI integration guide](./integrations/SKILLS_CLI_INTEGRATION_EN.md): CLI distribution contract, compatibility gate, and validation boundaries.
- [Agent compatibility matrix](./integrations/AGENT_COMPATIBILITY_MATRIX_EN.md): separates installer, CLI, and in-Host execution evidence.
- [Installation guide](../scripts/INSTALL_SKILLS_EN.md): CLI, repository installers, per-Skill shortcuts, cloning, submodules, and manual copying.
- [Supported AI tools](../README_EN.md#supported-ai-tools): review installation methods by tool.

## Author and evaluate Skills

- [Skill Authoring Guide](../skills/SKILL_AUTHORING_EN.md): directory layout, prompts, metadata, and Eval cases.
- [Skill Style Guide](../skills/SKILL_STYLE_GUIDE_EN.md): entry files, primary prompts, and progressive loading.
- [Skill Design Guide](./SKILL_DESIGN_GUIDE_EN.md): scope and structure for new Skills.
- [NVIDIA SkillEvaluator integration and scoring migration](./integrations/SKILLEVALUATOR_INTEGRATION_EN.md): static scoring, local/CI reports and behavior-evaluation boundaries.
- [Skill Quality Gate](./SKILL_QUALITY_GATE_EN.md): repository structure checks and quality-gate entry points.
- [Local Skill Eval Rules](./SKILL_EVAL_RULES_EN.md): deterministic checks over `codex exec --json` traces.
- [Skill Quality Engineering Toolkit](./skill-quality-engineering/README_EN.md): quality engineering concepts, scoring, and evaluation references.

## Governance and maintenance

- [v3.9-RC plan and review evidence](./governance/V39_RC_MASTER_PLAN_EN.md)
- [Bilingual documentation policy](./governance/DOCUMENTATION_POLICY_EN.md): which documents need bilingual mirrors and the exceptions.
- [Bilingual consistency contract](./governance/BILINGUAL_CONSISTENCY_CONTRACT_EN.md): reproducible checks for paths, entry points, directories, and links.
- [QA Skills evolution roadmap](./governance/QA_SKILLS_EVOLUTION_ROADMAP_EN.md): capability stages and R&D/testing lifecycle navigation.
- [Current decisions, backlog and release criteria](./governance/SKILL_GOVERNANCE_ROADMAP_EN.md) · [Detailed tasks](./governance/V39_RC_FOLLOWUP_PLAN_EN.md)
- [Audit and installer fixes](./reviews/2026-12-19-v22-audit-remediation_EN.md) · [Business case evidence](./reviews/2026-12-20-v22-business-eval-batches_EN.md) · [Original audit baseline](../evidence/skill-quality/2026-12-18-audit-baseline.json)
- [Skill governance baseline](./governance/SKILL_GOVERNANCE_V1_EN.md): source-structure records and evidence boundaries.
- [Skill deprecation guide](./SKILL_DEPRECATION_GUIDE_EN.md): deprecation, archiving, and replacement paths.
- [Workflow / Eval / installation checklist](./governance/WORKFLOW_EVAL_INSTALL_SYNC_EN.md): synchronization requirements for workflows and bilingual installation/Eval entry points.
- [Skill Lifecycle Governance](./governance/SKILL_LIFECYCLE_POLICY_EN.md): lifecycle states, adoption evidence, retirement, and read-only residual install checks.
- [Workflow Reliability Enhancement v1.0](./governance/WORKFLOW_RELIABILITY_ENHANCEMENT_V1_EN.md): baseline audit, 12 implementation decisions, and completion criteria.
- [Workflow Contract](./workflows/WORKFLOW_CONTRACT_EN.md): Workflow, evidence, and recovery data contracts and validator.
- [Local Workflow State CLI](./workflows/WORKFLOW_STATE_RUNTIME_EN.md): Run State, checkpoints, stale detection, approval records, and host-runtime boundaries.
- [Governance and version documents](./governance/): quality contracts, version closeouts, plans, and other governance material.

## Reviews and generated material

- [Project reviews](./reviews/): dated audits and research reports.
- [Documentation governance and cleanup traceability](./governance/DOCUMENTATION_POLICY_EN.md#cleanup-ledger): repository-wide dependency inventory, removals and evidence retention.
- [Skill distribution performance review (2026-12-19)](./reviews/2026-12-19-skill-distribution-performance-review_EN.md): transfer samples, sparse fallback reproduction and P1 recommendations.
- [v3.9-RC candidate reconciliation (2026-11-30)](./reviews/2026-11-30-v3.9-rc-candidate-reconciliation_EN.md): six-dimension evidence reconciliation of 341 review candidates against the current 176 logical Skills; approves no candidate.
- [v3.9-RC first batch semantic review and implementation (2026-11-30)](./reviews/2026-11-30-v3.9-rc-first-batch_EN.md): six-dimension review and bilingual delivery for QA-003/004, plus review decisions for four more candidates.
- [v3.9-RC batch 2: fake test detection (2026-11-30)](./reviews/2026-11-30-v3.9-rc-batch-2_EN.md): bilingual QA-013 implementation, `FTD-##` contract, and false-positive boundaries.
- [v3.9-RC batch 3: assertion discrimination and obligation coverage (2026-11-30)](./reviews/2026-11-30-v3.9-rc-batch-3_EN.md): QA-014 enhances `test-effectiveness-analysis`; QA-016 is `MATCH`.
- [v3.9-RC batch 4: agent task success evaluation (2026-11-30)](./reviews/2026-11-30-v3.9-rc-batch-4_EN.md): QA-037 delivery, `ATSE-##` contract, and the agent benchmark contract.
- [v3.9-RC evidence-phase status (2026-11-30)](./reviews/2026-11-30-v3.9-rc-evidence-readiness_EN.md): 198 targets / 614 cases executed; 96 P1 cases pending.
- [v3.9-RC unified eval results (2026-11-30)](./reviews/2026-11-30-v3.9-rc-eval-results_EN.md): 614/614 PASS on the DeepSeek endpoint; 96 P1 cases pending.
- [v3.9-RC M0 closeout (2026-11-30)](./reviews/2026-11-30-v3.9-rc-m0-closeout_EN.md): 30 QD contract alignments, the implementation DAG, and approval records; approves no new contract.
- [v3.9-RC batch 5: test evidence integrity (2026-11-30)](./reviews/2026-11-30-v3.9-rc-batch-5_EN.md): collection, provenance, and integrity-review Skills with TEC/TPR/TEI contracts.
- [v3.9-RC batch 6: repair safety (2026-11-30)](./reviews/2026-11-30-v3.9-rc-batch-6_EN.md): triage, repair proposal, repair validation, and self-healing review.
- [GitHub landscape and QA Skills iteration research (2026-10-25)](./reviews/2026-10-25-github-qa-skills-iteration-research_EN.md): adjacent-project comparison, README/Topics review, and prioritized roadmap.
- [AI Native QA opportunities (2026-10-16)](./reviews/2026-10-16-ai-native-qa-development-landscape_EN.md): a historical snapshot of workflow-loop design and project extension directions.
- [Generated documents](./generated/): created from source-of-truth files by scripts; do not edit generated files directly.
- [Historical documents](./archive/) and [design and implementation records](./superpowers/): reference material, not current policy or a claim that work remains open.

## Other references

- [Skill matching guide](./SKILL_MATCHING_GUIDE_EN.md)
- [Skill lifecycle guide](./SKILL_LIFECYCLE_EN.md)
- [Skill matching register](./SKILL_MATCHING_REGISTER_EN.md)
- [Skill matrix](./SKILL_MATRIX_EN.md)
- [Skill deprecation guide](./SKILL_DEPRECATION_GUIDE_EN.md)
- [Agent workflow and handoff](../AGENTS.md) · [Feedback](https://github.com/naodeng/awesome-qa-skills/issues)

For project entry points, license, and contribution steps, see the root [README](../README_EN.md) and [contribution guide](../CONTRIBUTING_EN.md).

## Specialist workflow scenario guides

- [new-feature-testing-workflow](../skills/en/testing-workflows/new-feature-testing-workflow/references/scenario-guide.md) · `skills/en/testing-workflows/new-feature-testing-workflow/references/scenario-guide.md`
- [bug-fix-verification-workflow](../skills/en/testing-workflows/bug-fix-verification-workflow/references/scenario-guide.md) · `skills/en/testing-workflows/bug-fix-verification-workflow/references/scenario-guide.md`
- [regression-testing-workflow](../skills/en/testing-workflows/regression-testing-workflow/references/scenario-guide.md) · `skills/en/testing-workflows/regression-testing-workflow/references/scenario-guide.md`
- [api-testing-workflow](../skills/en/testing-workflows/api-testing-workflow/references/scenario-guide.md) · `skills/en/testing-workflows/api-testing-workflow/references/scenario-guide.md`
- [exploratory-testing-workflow](../skills/en/testing-workflows/exploratory-testing-workflow/references/scenario-guide.md) · `skills/en/testing-workflows/exploratory-testing-workflow/references/scenario-guide.md`
- [performance-testing-workflow](../skills/en/testing-workflows/performance-testing-workflow/references/scenario-guide.md) · `skills/en/testing-workflows/performance-testing-workflow/references/scenario-guide.md`
- [security-testing-workflow](../skills/en/testing-workflows/security-testing-workflow/references/scenario-guide.md) · `skills/en/testing-workflows/security-testing-workflow/references/scenario-guide.md`
- [mobile-testing-workflow](../skills/en/testing-workflows/mobile-testing-workflow/references/scenario-guide.md) · `skills/en/testing-workflows/mobile-testing-workflow/references/scenario-guide.md`
- [e2e-testing-workflow](../skills/en/testing-workflows/e2e-testing-workflow/references/scenario-guide.md) · `skills/en/testing-workflows/e2e-testing-workflow/references/scenario-guide.md`
- [automation-development-workflow](../skills/en/testing-workflows/automation-development-workflow/references/scenario-guide.md) · `skills/en/testing-workflows/automation-development-workflow/references/scenario-guide.md`
