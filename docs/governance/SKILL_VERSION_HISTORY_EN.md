<div align="right"><a href="./SKILL_VERSION_HISTORY.md">🇨🇳 Chinese</a> | <strong>🇬🇧 English</strong></div>

# Skill Version and Update History

This history tracks each Skill package's independent `metadata.version`; it is not the repository-wide release version. New Skills record their initial version; modified Skills record the previous/current version and a concise update note.

## 2026-12-31 · Postman target preflight

Reject non-empty pre-request handlers and external script sources before dispatch. Keep reviewed inline response assertions.

| Skill | zh/en |
| --- | --- |
| `api-test-postman` | `1.0.5` → `1.0.6` |

## 2026-12-31 · Standalone execution and template conversion

Supertest and pytest check dependencies before generating tests. Gatling checks for a fresh report without inferring SLO compliance. The other 20 Skills resolve templates from the package, write to the user cache by default and protect source files from replacement.

| Skill | zh/en |
| --- | --- |
| `accessibility-testing` | `1.0.9` → `1.0.10` |
| `ai-assisted-testing` | `2.0.9` → `2.0.10` |
| `api-test-pytest` | `1.0.5` → `1.0.6` |
| `api-test-supertest` | `1.0.5` → `1.0.6` |
| `api-testing` | `1.0.10` → `1.0.11` |
| `automation-testing` | `1.0.9` → `1.0.10` |
| `bug-reporting` | `1.0.7` → `1.0.8` |
| `code-review` | `1.1.5` → `1.1.6` |
| `functional-testing` | `1.1.12` → `1.1.13` |
| `manual-testing` | `1.0.7` → `1.0.8` |
| `mobile-testing` | `1.0.7` → `1.0.8` |
| `performance-test-gatling` | `1.0.6` → `1.0.7` |
| `performance-testing` | `1.0.8` → `1.0.9` |
| `requirements-analysis` | `1.1.8` → `1.1.9` |
| `security-testing` | `1.0.6` → `1.0.7` |
| `test-case-reviewer` | `1.1.8` → `1.1.9` |
| `test-case-writing` | `1.1.7` → `1.1.8` |
| `test-reporting` | `1.1.7` → `1.1.8` |
| `test-strategy` | `1.0.7` → `1.0.8` |
| `daily-testing-workflow` | `1.0.7` → `1.0.8` |
| `discover-testing` | `2.3.9` → `2.3.10` |
| `release-testing-workflow` | `1.2.8` → `1.2.9` |
| `sprint-testing-workflow` | `1.0.7` → `1.0.8` |

## 2026-12-31 · Runner validation

JMeter checks CSV/XML sample outcomes without claiming SLO compliance. Postman checks declared targets and Newman execution evidence. Playwright requires the project CLI and isolates HTML and JSON reports. JMeter and Playwright support external report directories and fall back to the user cache for read-only installs.

| Skill | zh/en |
| --- | --- |
| `performance-test-jmeter` | `1.0.4` → `1.0.5` |
| `api-test-postman` | `1.0.4` → `1.0.5` |
| `ui-test-playwright` | `1.0.5` → `1.0.6` |

## 2026-12-30 · API CI and target selection

GitHub Actions and Jenkins run the reviewed smoke contract from a configurable package path. Bruno validates and forwards the target in both direct and generated runs.

| Skill | zh/en |
| --- | --- |
| `api-test-bruno` | `1.0.5` → `1.0.6` |
| `api-test-pytest` | `1.0.4` → `1.0.5` |
| `api-test-restassure` | `1.0.4` → `1.0.5` |
| `api-test-supertest` | `1.0.4` → `1.0.5` |

## 2026-12-29 · Standalone execution and input protection

Four API tools use a minimal contract and run only generated tests. Bruno isolates requests, targets and reports per run. Converters, Plus helpers and API tools protect input files. Release gates check approved, excluded and mandatory items separately. k6 enforces business checks. Both k6 and Playwright verify fresh reports.

| Skill | zh/en |
| --- | --- |
| `accessibility-testing` | `1.0.8` → `1.0.9` |
| `ai-assisted-testing` | `2.0.8` → `2.0.9` |
| `api-test-bruno` | `1.0.4` → `1.0.5` |
| `api-test-pytest` | `1.0.3` → `1.0.4` |
| `api-test-restassure` | `1.0.3` → `1.0.4` |
| `api-test-supertest` | `1.0.3` → `1.0.4` |
| `api-testing` | `1.0.9` → `1.0.10` |
| `automation-testing` | `1.0.8` → `1.0.9` |
| `bug-reporting` | `1.0.6` → `1.0.7` |
| `code-review` | `1.1.4` → `1.1.5` |
| `daily-testing-workflow` | `1.0.6` → `1.0.7` |
| `discover-testing` | `2.3.8` → `2.3.9` |
| `functional-testing` | `1.1.11` → `1.1.12` |
| `manual-testing` | `1.0.6` → `1.0.7` |
| `mobile-testing` | `1.0.6` → `1.0.7` |
| `performance-test-k6` | `1.0.5` → `1.0.6` |
| `performance-testing` | `1.0.7` → `1.0.8` |
| `release-testing-workflow` | `1.2.7` → `1.2.8` |
| `requirements-analysis-plus` | `1.0.4` → `1.0.5` |
| `requirements-analysis` | `1.1.7` → `1.1.8` |
| `security-testing` | `1.0.5` → `1.0.6` |
| `sprint-testing-workflow` | `1.0.6` → `1.0.7` |
| `test-case-reviewer-plus` | `1.0.3` → `1.0.4` |
| `test-case-reviewer` | `1.1.7` → `1.1.8` |
| `test-case-writing` | `1.1.6` → `1.1.7` |
| `test-reporting` | `1.1.6` → `1.1.7` |
| `test-strategy-plus` | `1.0.3` → `1.0.4` |
| `test-strategy` | `1.0.6` → `1.0.7` |
| `testcase-writer-plus` | `1.0.5` → `1.0.6` |
| `ui-test-playwright` | `1.0.4` → `1.0.5` |

## 2026-12-29 · Catalog provenance

Identify the workflow snapshot by commit so a standalone install does not point to a retired repository path.

| Skill | zh/en |
| --- | --- |
| `discover-testing` | `2.3.7` → `2.3.8` |

## 2026-12-28 · Runner status and test targets

UI wrappers propagate the project command status without advertising uncreated reports. k6 and Gatling smoke runs verify the local service. Playwright examples require an explicitly authorized target. The Newman example forwards options, avoids implicit installation and checks requested HTML reports.

| Skill | zh/en |
| --- | --- |
| `accessibility-testing` | `1.0.7` → `1.0.8` |
| `api-testing` | `1.0.8` → `1.0.9` |
| `functional-testing` | `1.1.10` → `1.1.11` |
| `performance-test-gatling` | `1.0.5` → `1.0.6` |
| `performance-test-k6` | `1.0.4` → `1.0.5` |
| `ui-test-cypress` | `1.0.4` → `1.0.5` |
| `ui-test-puppeteer` | `1.0.4` → `1.0.5` |
| `ui-test-selenium` | `1.0.5` → `1.0.6` |
| `ui-test-testcafe` | `1.0.4` → `1.0.5` |
| `ui-test-webdriverio` | `1.0.4` → `1.0.5` |

## 2026-12-27 · Standalone execution and example paths

Fixed Gatling injection and run limits, isolated local smoke targets, and corrected quick-start and report paths. Updated the paired packages together.

| Skill | zh/en |
| --- | --- |
| `accessibility-testing` | `1.0.6` → `1.0.7` |
| `api-testing` | `1.0.7` → `1.0.8` |
| `automation-testing` | `1.0.7` → `1.0.8` |
| `functional-testing` | `1.1.9` → `1.1.10` |
| `performance-test-gatling` | `1.0.4` → `1.0.5` |
| `performance-test-k6` | `1.0.3` → `1.0.4` |

## 2026-12-27 · Standalone reference cleanup

Removed legacy reference stubs and linked to packaged guidance where needed. Related Skills are optional recommendations. Both languages use the same patch version. Prompts and Eval cases are unchanged.

| Skill | zh/en |
| --- | --- |
| `accessibility-testing` | `1.0.5` → `1.0.6` |
| `ai-assisted-testing` | `2.0.7` → `2.0.8` |
| `api-test-bruno` | `1.0.3` → `1.0.4` |
| `api-test-pytest` | `1.0.2` → `1.0.3` |
| `api-test-restassure` | `1.0.2` → `1.0.3` |
| `api-test-supertest` | `1.0.2` → `1.0.3` |
| `api-testing` | `1.0.6` → `1.0.7` |
| `automation-testing` | `1.0.6` → `1.0.7` |
| `bug-reporting` | `1.0.5` → `1.0.6` |
| `functional-testing` | `1.1.8` → `1.1.9` |
| `manual-testing` | `1.0.5` → `1.0.6` |
| `mobile-testing` | `1.0.5` → `1.0.6` |
| `performance-test-gatling` | `1.0.3` → `1.0.4` |
| `performance-test-k6` | `1.0.2` → `1.0.3` |
| `performance-testing` | `1.0.6` → `1.0.7` |
| `requirements-analysis` | `1.1.6` → `1.1.7` |
| `requirements-analysis-plus` | `1.0.3` → `1.0.4` |
| `security-testing` | `1.0.4` → `1.0.5` |
| `test-case-reviewer` | `1.1.6` → `1.1.7` |
| `test-case-writing` | `1.1.5` → `1.1.6` |
| `test-reporting` | `1.1.5` → `1.1.6` |
| `test-strategy` | `1.0.5` → `1.0.6` |
| `test-strategy-plus` | `1.0.2` → `1.0.3` |
| `testcase-writer-plus` | `1.0.4` → `1.0.5` |

## 2026-12-27 · Example links and local references

Quick starts link to packaged examples. Redundant local snapshots and placeholder indexes were removed. Prompts and Eval cases are unchanged.

| Skill | zh/en |
| --- | --- |
| `accessibility-testing` | `1.0.4` → `1.0.5` |
| `ai-assisted-testing` | `2.0.6` → `2.0.7` |
| `api-test-bruno` | `1.0.2` → `1.0.3` |
| `api-testing` | `1.0.5` → `1.0.6` |
| `automation-testing` | `1.0.5` → `1.0.6` |
| `bug-reporting` | `1.0.4` → `1.0.5` |
| `functional-testing` | `1.1.7` → `1.1.8` |
| `manual-testing` | `1.0.4` → `1.0.5` |
| `requirements-analysis` | `1.1.5` → `1.1.6` |
| `test-case-reviewer` | `1.1.5` → `1.1.6` |
| `test-case-writing` | `1.1.4` → `1.1.5` |
| `test-reporting` | `1.1.4` → `1.1.5` |
| `test-strategy` | `1.0.4` → `1.0.5` |

## 2026-12-26 · Default installation with `npx skills`

The following 38 pairs now show language-specific `npx skills` commands in their READMEs. Skill behavior and evaluation cases are unchanged.

| Skill | zh/en |
| --- | --- |
| `accessibility-testing` | `1.0.3` → `1.0.4` |
| `ai-assisted-testing` | `2.0.5` → `2.0.6` |
| `api-test-bruno` | `1.0.1` → `1.0.2` |
| `api-test-postman` | `1.0.3` → `1.0.4` |
| `api-test-pytest` | `1.0.1` → `1.0.2` |
| `api-test-restassure` | `1.0.1` → `1.0.2` |
| `api-test-supertest` | `1.0.1` → `1.0.2` |
| `api-testing` | `1.0.4` → `1.0.5` |
| `automation-testing` | `1.0.4` → `1.0.5` |
| `bug-reporting` | `1.0.3` → `1.0.4` |
| `code-review` | `1.1.3` → `1.1.4` |
| `daily-testing-workflow` | `1.0.5` → `1.0.6` |
| `discover-testing` | `2.3.6` → `2.3.7` |
| `functional-testing` | `1.1.6` → `1.1.7` |
| `manual-testing` | `1.0.3` → `1.0.4` |
| `mobile-testing` | `1.0.4` → `1.0.5` |
| `performance-test-gatling` | `1.0.2` → `1.0.3` |
| `performance-test-jmeter` | `1.0.3` → `1.0.4` |
| `performance-test-k6` | `1.0.1` → `1.0.2` |
| `performance-testing` | `1.0.5` → `1.0.6` |
| `release-testing-workflow` | `1.2.6` → `1.2.7` |
| `requirements-analysis` | `1.1.4` → `1.1.5` |
| `requirements-analysis-plus` | `1.0.2` → `1.0.3` |
| `security-testing` | `1.0.3` → `1.0.4` |
| `sprint-testing-workflow` | `1.0.5` → `1.0.6` |
| `test-case-reviewer` | `1.1.4` → `1.1.5` |
| `test-case-reviewer-plus` | `1.0.2` → `1.0.3` |
| `test-case-writing` | `1.1.3` → `1.1.4` |
| `test-reporting` | `1.1.3` → `1.1.4` |
| `test-strategy` | `1.0.3` → `1.0.4` |
| `test-strategy-plus` | `1.0.1` → `1.0.2` |
| `testcase-writer-plus` | `1.0.3` → `1.0.4` |
| `ui-test-cypress` | `1.0.3` → `1.0.4` |
| `ui-test-playwright` | `1.0.3` → `1.0.4` |
| `ui-test-puppeteer` | `1.0.3` → `1.0.4` |
| `ui-test-selenium` | `1.0.4` → `1.0.5` |
| `ui-test-testcafe` | `1.0.3` → `1.0.4` |
| `ui-test-webdriverio` | `1.0.3` → `1.0.4` |

## 2026-12-26 · Markdown formatting and standalone use

| Skill | zh/en | Changes |
| --- | --- | --- |
| `acceptance-criteria-review` | `1.0.6` → `1.0.7` | Normalize Markdown heading spacing. |
| `accessibility-testing` | `1.0.2` → `1.0.3` | Link bundled output templates. Fix quick-start paths or sections. |
| `agent-context-integrity-testing` | `1.0.4` → `1.0.5` | Normalize Markdown heading spacing. |
| `agent-failure-recovery-testing` | `1.1.2` → `1.1.3` | Normalize Markdown heading spacing. |
| `agent-goal-drift-detection` | `1.0.1` → `1.0.2` | Normalize Markdown heading spacing. |
| `agent-instruction-adherence-evaluation` | `1.0.4` → `1.0.5` | Normalize Markdown heading spacing. |
| `agent-long-running-testing` | `1.1.2` → `1.1.3` | Normalize Markdown heading spacing. |
| `agent-loop-testing` | `1.1.2` → `1.1.3` | Normalize Markdown heading spacing. |
| `agent-memory-testing` | `1.1.2` → `1.1.3` | Normalize Markdown heading spacing. |
| `agent-permission-testing` | `1.0.3` → `1.0.4` | Normalize Markdown heading spacing. |
| `agent-planning-evaluation` | `1.0.2` → `1.0.3` | Normalize Markdown heading spacing. |
| `agent-tool-testing` | `1.0.9` → `1.0.10` | Normalize Markdown heading spacing. |
| `agent-trajectory-evaluation` | `1.0.1` → `1.0.2` | Normalize Markdown heading spacing. |
| `agent-untrusted-context-testing` | `1.0.1` → `1.0.2` | Normalize Markdown heading spacing. |
| `ai-agent-testing` | `1.1.8` → `1.1.9` | Normalize Markdown heading spacing. |
| `ai-assisted-testing` | `2.0.4` → `2.0.5` | Link bundled output templates. |
| `ai-e2e-test-generation` | `1.0.1` → `1.0.2` | Normalize Markdown heading spacing. |
| `ai-feature-testing` | `1.1.8` → `1.1.9` | Normalize Markdown heading spacing. |
| `ai-generated-test-review` | `1.1.2` → `1.1.3` | Normalize Markdown heading spacing. |
| `ai-human-oversight-validation` | `1.0.1` → `1.0.2` | Normalize Markdown heading spacing. |
| `ai-test-data-synthesis` | `1.0.6` → `1.0.7` | Normalize Markdown heading spacing. |
| `ai-test-failure-triage` | `1.0.3` → `1.0.4` | Normalize Markdown heading spacing. |
| `ai-test-repair` | `1.0.3` → `1.0.4` | Normalize Markdown heading spacing. |
| `api-contract-testing` | `1.0.6` → `1.0.7` | Normalize Markdown heading spacing. |
| `api-test-bruno` | `1.0.0` → `1.0.1` | Normalize Markdown heading spacing. |
| `api-test-postman` | `1.0.2` → `1.0.3` | Normalize Markdown heading spacing. |
| `api-test-pytest` | `1.0.0` → `1.0.1` | Normalize Markdown heading spacing. |
| `api-test-restassure` | `1.0.0` → `1.0.1` | Normalize Markdown heading spacing. |
| `api-test-supertest` | `1.0.0` → `1.0.1` | Normalize Markdown heading spacing. |
| `api-testing` | `1.0.3` → `1.0.4` | Link bundled output templates. Fix quick-start paths or sections. |
| `automation-roi-analysis` | `1.1.1` → `1.1.2` | Normalize Markdown heading spacing. |
| `automation-testing` | `1.0.3` → `1.0.4` | Link bundled output templates. Fix quick-start paths or sections. |
| `bug-reporting` | `1.0.2` → `1.0.3` | Repair example fences and template paths and identify simulated evidence. Link bundled output templates. Fix quick-start paths or sections. |
| `capacity-planning-analysis` | `1.0.7` → `1.0.8` | Normalize Markdown heading spacing. |
| `change-impact-analysis` | `1.0.7` → `1.0.8` | Normalize Markdown heading spacing. |
| `ci-test-optimization` | `1.1.2` → `1.1.3` | Normalize Markdown heading spacing. |
| `code-review` | `1.1.2` → `1.1.3` | Normalize Markdown heading spacing. |
| `daily-testing-workflow` | `1.0.4` → `1.0.5` | Normalize Markdown heading spacing. |
| `data-migration-validation` | `1.0.1` → `1.0.2` | Normalize Markdown heading spacing. |
| `data-quality-rule-design` | `1.0.5` → `1.0.6` | Normalize Markdown heading spacing. |
| `disaster-recovery-testing` | `1.0.0` → `1.0.1` | Distinguish service recovery, disaster recovery and failover with decision examples. |
| `discover-testing` | `2.3.5` → `2.3.6` | Normalize Markdown heading spacing. |
| `distributed-trace-analysis` | `1.0.7` → `1.0.8` | Normalize Markdown heading spacing. |
| `evaluation-dataset-quality-review` | `1.0.3` → `1.0.4` | Normalize Markdown heading spacing. |
| `evaluation-metric-design` | `1.0.1` → `1.0.2` | Normalize Markdown heading spacing. |
| `evaluation-rubric-design` | `1.0.3` → `1.0.4` | Normalize Markdown heading spacing. |
| `failover-testing` | `1.0.0` → `1.0.1` | Distinguish service recovery, disaster recovery and failover with decision examples. |
| `flaky-test-analysis` | `1.0.7` → `1.0.8` | Normalize Markdown heading spacing. |
| `functional-testing` | `1.1.5` → `1.1.6` | Check the bundled scenario and handoff fixture offline. Fix quick-start paths or sections. |
| `golden-dataset-construction` | `1.0.2` → `1.0.3` | Normalize Markdown heading spacing. |
| `llm-evaluation-design` | `1.1.7` → `1.1.8` | Normalize Markdown heading spacing. |
| `llm-hallucination-testing` | `1.1.2` → `1.1.3` | Normalize Markdown heading spacing. |
| `llm-judge-calibration` | `1.0.1` → `1.0.2` | Normalize Markdown heading spacing. |
| `llm-judge-design` | `1.0.1` → `1.0.2` | Normalize Markdown heading spacing. |
| `llm-output-stability-evaluation` | `1.0.11` → `1.0.12` | Normalize Markdown heading spacing. |
| `llm-testing` | `1.1.7` → `1.1.8` | Normalize Markdown heading spacing. |
| `llm-uncertainty-calibration` | `1.0.5` → `1.0.6` | Normalize Markdown heading spacing. |
| `log-analysis` | `1.0.6` → `1.0.7` | Normalize Markdown heading spacing. |
| `manual-testing` | `1.0.2` → `1.0.3` | Link bundled output templates. |
| `metrics-anomaly-analysis` | `1.0.6` → `1.0.7` | Normalize Markdown heading spacing. |
| `mobile-testing` | `1.0.3` → `1.0.4` | Link bundled output templates. Fix quick-start paths or sections. |
| `multi-agent-testing` | `1.1.2` → `1.1.3` | Normalize Markdown heading spacing. |
| `multimodal-ai-evaluation` | `1.0.3` → `1.0.4` | Normalize Markdown heading spacing. |
| `performance-bottleneck-analysis` | `1.0.6` → `1.0.7` | Normalize Markdown heading spacing. |
| `performance-regression-analysis` | `1.0.6` → `1.0.7` | Normalize Markdown heading spacing. |
| `performance-result-analysis` | `1.0.6` → `1.0.7` | Normalize Markdown heading spacing. |
| `performance-test-gatling` | `1.0.1` → `1.0.2` | Require explicit test targets and correct runner guidance. |
| `performance-test-jmeter` | `1.0.2` → `1.0.3` | Require a readable JMX plan and isolate each run’s reports. |
| `performance-test-k6` | `1.0.0` → `1.0.1` | Require explicit test targets and correct runner guidance. |
| `performance-testing` | `1.0.4` → `1.0.5` | Clarify tool ownership and remove default external example targets. Link bundled output templates. Fix quick-start paths or sections. |
| `performance-workload-modeling` | `1.0.8` → `1.0.9` | Normalize Markdown heading spacing. |
| `pr-quality-review` | `1.1.4` → `1.1.5` | Normalize Markdown heading spacing. |
| `pr-test-impact-analysis` | `1.1.6` → `1.1.7` | Normalize Markdown heading spacing. |
| `production-incident-analysis` | `1.0.6` → `1.0.7` | Normalize Markdown heading spacing. |
| `production-verification` | `1.1.6` → `1.1.7` | Normalize Markdown heading spacing. |
| `prompt-injection-testing` | `1.0.9` → `1.0.10` | Normalize Markdown heading spacing. |
| `prompt-testing` | `1.1.7` → `1.1.8` | Normalize Markdown heading spacing. |
| `quality-friction-analysis` | `1.0.4` → `1.0.5` | Normalize Markdown heading spacing. |
| `quality-risk-analysis` | `1.0.7` → `1.0.8` | Normalize Markdown heading spacing. |
| `rag-failure-diagnosis` | `1.0.2` → `1.0.3` | Normalize Markdown heading spacing. |
| `rag-quality-testing` | `1.1.2` → `1.1.3` | Normalize Markdown heading spacing. |
| `rag-retrieval-testing` | `1.1.2` → `1.1.3` | Normalize Markdown heading spacing. |
| `recovery-testing` | `1.0.0` → `1.0.1` | Distinguish service recovery, disaster recovery and failover with decision examples. |
| `regression-scope-analysis` | `1.0.6` → `1.0.7` | Normalize Markdown heading spacing. |
| `regression-test-selection` | `1.0.5` → `1.0.6` | Normalize Markdown heading spacing. |
| `release-testing-workflow` | `1.2.5` → `1.2.6` | Normalize Markdown heading spacing. |
| `requirement-ambiguity-analysis` | `1.0.1` → `1.0.2` | Distinguish the repository trace tool from bundled fixtures. |
| `requirement-conflict-detection` | `1.0.1` → `1.0.2` | Distinguish the repository trace tool from bundled fixtures. |
| `requirement-consistency-analysis` | `1.0.1` → `1.0.2` | Distinguish the repository trace tool from bundled fixtures. |
| `requirement-gap-analysis` | `1.0.6` → `1.0.7` | Normalize Markdown heading spacing. |
| `requirement-quality-review` | `1.1.2` → `1.1.3` | Distinguish the repository trace tool from bundled fixtures. |
| `requirement-traceability-analysis` | `1.0.1` → `1.0.2` | Distinguish the repository trace tool from bundled fixtures. |
| `requirements-analysis` | `1.1.3` → `1.1.4` | Normalize Markdown heading spacing. |
| `requirements-analysis-plus` | `1.0.1` → `1.0.2` | Normalize Markdown heading spacing. |
| `root-cause-analysis` | `1.0.7` → `1.0.8` | Normalize Markdown heading spacing. |
| `security-testing` | `1.0.2` → `1.0.3` | Link bundled output templates. Fix quick-start paths or sections. |
| `self-healing-test-review` | `1.0.5` → `1.0.6` | Normalize Markdown heading spacing. |
| `sprint-testing-workflow` | `1.0.4` → `1.0.5` | Normalize Markdown heading spacing. |
| `tdd-quality-workflow` | `1.0.1` → `1.0.2` | Align evidence report table columns. |
| `test-boundary-coverage-review` | `1.0.1` → `1.0.2` | Normalize Markdown heading spacing. |
| `test-case-reviewer` | `1.1.3` → `1.1.4` | Normalize Markdown heading spacing. |
| `test-case-reviewer-plus` | `1.0.1` → `1.0.2` | Normalize Markdown heading spacing. |
| `test-case-semantic-deduplication` | `1.0.1` → `1.0.2` | Normalize Markdown heading spacing. |
| `test-case-writing` | `1.1.2` → `1.1.3` | Fix quick-start paths or sections. |
| `test-data-generation` | `1.1.6` → `1.1.7` | Normalize Markdown heading spacing. |
| `test-evidence-integrity-review` | `1.0.6` → `1.0.7` | Normalize Markdown heading spacing. |
| `test-execution-evidence-collection` | `1.0.8` → `1.0.9` | Normalize Markdown heading spacing. |
| `test-repair-validation` | `1.0.4` → `1.0.5` | Normalize Markdown heading spacing. |
| `test-reporting` | `1.1.2` → `1.1.3` | Link bundled output templates. |
| `test-result-provenance-review` | `1.0.5` → `1.0.6` | Normalize Markdown heading spacing. |
| `test-runtime-optimization` | `1.0.1` → `1.0.2` | Normalize Markdown heading spacing. |
| `test-strategy` | `1.0.2` → `1.0.3` | Link bundled output templates. Fix quick-start paths or sections. |
| `test-strategy-plus` | `1.0.0` → `1.0.1` | Normalize Markdown heading spacing. |
| `testability-analysis` | `1.0.2` → `1.0.3` | Normalize Markdown heading spacing. |
| `testcase-writer-plus` | `1.0.2` → `1.0.3` | Normalize Markdown heading spacing. |
| `ui-test-cypress` | `1.0.2` → `1.0.3` | Normalize Markdown heading spacing. |
| `ui-test-playwright` | `1.0.2` → `1.0.3` | Normalize Markdown heading spacing. |
| `ui-test-puppeteer` | `1.0.2` → `1.0.3` | Normalize Markdown heading spacing. |
| `ui-test-selenium` | `1.0.3` → `1.0.4` | Normalize Markdown heading spacing. |
| `ui-test-testcafe` | `1.0.2` → `1.0.3` | Normalize Markdown heading spacing. |
| `ui-test-webdriverio` | `1.0.2` → `1.0.3` | Normalize Markdown heading spacing. |

## 2026-12-23 · CA-01 / EV-04 / CA-02

| Skill | zh/en | Changes |
| --- | --- | --- |
| `discover-testing` | `2.3.3` → `2.3.4` | 83-intent AI catalog, separate catalog/host evidence, multimodal and neighboring route controls. |
| `functional-testing` | `1.1.4` → `1.1.5` | Reject contradictory pre-table prose while accepting correct tables and checked explanations; hand detailed cases to test-case-writing. |

## 2026-12-22 · EV-01 Routing, handoff, stale evidence and governance facts

| Skill | zh/en | Changes |
| --- | --- | --- |
| `agent-instruction-adherence-evaluation` | `1.0.3` → `1.0.4` | Replace echo matching with verifiable fixtures and structured grading; check provenance, states and action boundaries. |
| `ai-assisted-testing` | `2.0.3` → `2.0.4` | Replace echo matching with verifiable fixtures and structured grading; check provenance, states and action boundaries. |
| `capacity-planning-analysis` | `1.0.6` → `1.0.7` | Replace echo matching with verifiable fixtures and structured grading; check provenance, states and action boundaries. |
| `change-impact-analysis` | `1.0.6` → `1.0.7` | Replace echo matching with verifiable fixtures and structured grading; check provenance, states and action boundaries. |
| `change-to-regression` | `1.1.2` → `1.1.3` | Replace echo matching with verifiable fixtures and structured grading; check provenance, states and action boundaries. |
| `ci-test-optimization` | `1.1.1` → `1.1.2` | Replace echo matching with verifiable fixtures and structured grading; check provenance, states and action boundaries. |
| `daily-testing-workflow` | `1.0.3` → `1.0.4` | Replace echo matching with verifiable fixtures and structured grading; check provenance, states and action boundaries. |
| `discover-testing` | `2.3.2` → `2.3.3` | Replace echo matching with verifiable fixtures and structured grading; check provenance, states and action boundaries. |
| `performance-workload-modeling` | `1.0.7` → `1.0.8` | Replace echo matching with verifiable fixtures and structured grading; check provenance, states and action boundaries. |
| `pr-quality-review` | `1.1.2` → `1.1.3` | Replace echo matching with verifiable fixtures and structured grading; check provenance, states and action boundaries. |
| `product-quality-perspective` | `1.0.1` → `1.0.2` | Replace echo matching with verifiable fixtures and structured grading; check provenance, states and action boundaries. |
| `project-delivery-perspective` | `1.0.1` → `1.0.2` | Replace echo matching with verifiable fixtures and structured grading; check provenance, states and action boundaries. |
| `prompt-testing` | `1.1.6` → `1.1.7` | Replace echo matching with verifiable fixtures and structured grading; check provenance, states and action boundaries. |
| `quality-risk-analysis` | `1.0.6` → `1.0.7` | Replace echo matching with verifiable fixtures and structured grading; check provenance, states and action boundaries. |
| `release-testing-workflow` | `1.2.4` → `1.2.5` | Replace echo matching with verifiable fixtures and structured grading; check provenance, states and action boundaries. |
| `requirement-to-test` | `1.0.3` → `1.0.4` | Replace echo matching with verifiable fixtures and structured grading; check provenance, states and action boundaries. |
| `skill-evaluation` | `1.0.2` → `1.0.3` | Replace echo matching with verifiable fixtures and structured grading; check provenance, states and action boundaries. |
| `skill-prose-trim` | `1.0.3` → `1.0.4` | Replace echo matching with verifiable fixtures and structured grading; check provenance, states and action boundaries. |
| `sprint-testing-workflow` | `1.0.3` → `1.0.4` | Replace echo matching with verifiable fixtures and structured grading; check provenance, states and action boundaries. |
| `test-case-retrieval` | `1.0.2` → `1.0.3` | Replace echo matching with verifiable fixtures and structured grading; check provenance, states and action boundaries. |
| `test-oracle-design` | `1.0.3` → `1.0.4` | Replace echo matching with verifiable fixtures and structured grading; check provenance, states and action boundaries. |

## 2026-12-22 · EV-01 Risk priority facts

| Skill | zh/en | Changes |
| --- | --- | --- |
| `acceptance-criteria-review` | `1.0.5` → `1.0.6` | Check risk scores, budget, authorization exclusions and deferrals instead of P0/P1 keywords. |
| `agent-tool-testing` | `1.0.8` → `1.0.9` | Check risk scores, budget, authorization exclusions and deferrals instead of P0/P1 keywords. |
| `ai-agent-testing` | `1.1.7` → `1.1.8` | Check risk scores, budget, authorization exclusions and deferrals instead of P0/P1 keywords. |
| `ai-feature-testing` | `1.1.7` → `1.1.8` | Check risk scores, budget, authorization exclusions and deferrals instead of P0/P1 keywords. |
| `api-contract-testing` | `1.0.5` → `1.0.6` | Check risk scores, budget, authorization exclusions and deferrals instead of P0/P1 keywords. |
| `capacity-planning-analysis` | `1.0.5` → `1.0.6` | Check risk scores, budget, authorization exclusions and deferrals instead of P0/P1 keywords. |
| `change-impact-analysis` | `1.0.5` → `1.0.6` | Check risk scores, budget, authorization exclusions and deferrals instead of P0/P1 keywords. |
| `distributed-trace-analysis` | `1.0.6` → `1.0.7` | Check risk scores, budget, authorization exclusions and deferrals instead of P0/P1 keywords. |
| `flaky-test-analysis` | `1.0.6` → `1.0.7` | Check risk scores, budget, authorization exclusions and deferrals instead of P0/P1 keywords. |
| `llm-evaluation-design` | `1.1.6` → `1.1.7` | Check risk scores, budget, authorization exclusions and deferrals instead of P0/P1 keywords. |
| `llm-testing` | `1.1.6` → `1.1.7` | Check risk scores, budget, authorization exclusions and deferrals instead of P0/P1 keywords. |
| `log-analysis` | `1.0.5` → `1.0.6` | Check risk scores, budget, authorization exclusions and deferrals instead of P0/P1 keywords. |
| `metrics-anomaly-analysis` | `1.0.5` → `1.0.6` | Check risk scores, budget, authorization exclusions and deferrals instead of P0/P1 keywords. |
| `performance-bottleneck-analysis` | `1.0.5` → `1.0.6` | Check risk scores, budget, authorization exclusions and deferrals instead of P0/P1 keywords. |
| `performance-regression-analysis` | `1.0.5` → `1.0.6` | Check risk scores, budget, authorization exclusions and deferrals instead of P0/P1 keywords. |
| `performance-result-analysis` | `1.0.5` → `1.0.6` | Check risk scores, budget, authorization exclusions and deferrals instead of P0/P1 keywords. |
| `performance-workload-modeling` | `1.0.6` → `1.0.7` | Check risk scores, budget, authorization exclusions and deferrals instead of P0/P1 keywords. |
| `pr-test-impact-analysis` | `1.1.5` → `1.1.6` | Check risk scores, budget, authorization exclusions and deferrals instead of P0/P1 keywords. |
| `production-incident-analysis` | `1.0.5` → `1.0.6` | Check risk scores, budget, authorization exclusions and deferrals instead of P0/P1 keywords. |
| `production-verification` | `1.1.5` → `1.1.6` | Check risk scores, budget, authorization exclusions and deferrals instead of P0/P1 keywords. |
| `prompt-injection-testing` | `1.0.8` → `1.0.9` | Check risk scores, budget, authorization exclusions and deferrals instead of P0/P1 keywords. |
| `prompt-testing` | `1.1.5` → `1.1.6` | Check risk scores, budget, authorization exclusions and deferrals instead of P0/P1 keywords. |
| `quality-risk-analysis` | `1.0.5` → `1.0.6` | Check risk scores, budget, authorization exclusions and deferrals instead of P0/P1 keywords. |
| `regression-scope-analysis` | `1.0.5` → `1.0.6` | Check risk scores, budget, authorization exclusions and deferrals instead of P0/P1 keywords. |
| `regression-test-selection` | `1.0.4` → `1.0.5` | Check risk scores, budget, authorization exclusions and deferrals instead of P0/P1 keywords. |
| `requirement-gap-analysis` | `1.0.5` → `1.0.6` | Check risk scores, budget, authorization exclusions and deferrals instead of P0/P1 keywords. |
| `requirements-analysis-plus` | `1.0.0` → `1.0.1` | Check risk scores, budget, authorization exclusions and deferrals instead of P0/P1 keywords. |
| `root-cause-analysis` | `1.0.6` → `1.0.7` | Check risk scores, budget, authorization exclusions and deferrals instead of P0/P1 keywords. |
| `test-case-reviewer` | `1.1.2` → `1.1.3` | Check risk scores, budget, authorization exclusions and deferrals instead of P0/P1 keywords. |
| `test-data-generation` | `1.1.5` → `1.1.6` | Check risk scores, budget, authorization exclusions and deferrals instead of P0/P1 keywords. |
| `testability-analysis` | `1.0.1` → `1.0.2` | Check risk scores, budget, authorization exclusions and deferrals instead of P0/P1 keywords. |

## 2026-12-22 · EV-01 Missing-information facts

| Skill | zh/en | Changes |
| --- | --- | --- |
| `ai-assisted-testing` | `2.0.2` → `2.0.3` | Check known sources, required gaps and next evidence request, rejecting invented execution. |
| `api-error-contract-testing` | `1.0.1` → `1.0.2` | Check known sources, required gaps and next evidence request, rejecting invented execution. |
| `api-idempotency-testing` | `1.0.3` → `1.0.4` | Check known sources, required gaps and next evidence request, rejecting invented execution. |
| `api-negative-testing` | `1.0.3` → `1.0.4` | Check known sources, required gaps and next evidence request, rejecting invented execution. |
| `api-pagination-testing` | `1.0.3` → `1.0.4` | Check known sources, required gaps and next evidence request, rejecting invented execution. |
| `api-rate-limit-testing` | `1.0.1` → `1.0.2` | Check known sources, required gaps and next evidence request, rejecting invented execution. |
| `api-schema-validation` | `1.0.3` → `1.0.4` | Check known sources, required gaps and next evidence request, rejecting invented execution. |
| `api-version-compatibility-testing` | `1.0.3` → `1.0.4` | Check known sources, required gaps and next evidence request, rejecting invented execution. |
| `cross-browser-testing` | `1.0.3` → `1.0.4` | Check known sources, required gaps and next evidence request, rejecting invented execution. |
| `equivalence-partitioning` | `1.0.2` → `1.0.3` | Check known sources, required gaps and next evidence request, rejecting invented execution. |
| `evaluation-disagreement-analysis` | `1.0.3` → `1.0.4` | Check known sources, required gaps and next evidence request, rejecting invented execution. |
| `llm-output-stability-evaluation` | `1.0.10` → `1.0.11` | Check known sources, required gaps and next evidence request, rejecting invented execution. |
| `mock-quality-review` | `1.0.3` → `1.0.4` | Check known sources, required gaps and next evidence request, rejecting invented execution. |
| `mutation-testing-analysis` | `1.0.3` → `1.0.4` | Check known sources, required gaps and next evidence request, rejecting invented execution. |
| `pairwise-response-evaluation` | `1.0.3` → `1.0.4` | Check known sources, required gaps and next evidence request, rejecting invented execution. |
| `performance-test-gatling` | `1.0.0` → `1.0.1` | Check known sources, required gaps and next evidence request, rejecting invented execution. |
| `performance-testing` | `1.0.2` → `1.0.3` | Check known sources, required gaps and next evidence request, rejecting invented execution. |
| `release-testing-workflow` | `1.2.3` → `1.2.4` | Check known sources, required gaps and next evidence request, rejecting invented execution. |
| `test-code-review` | `1.0.1` → `1.0.2` | Check known sources, required gaps and next evidence request, rejecting invented execution. |
| `test-execution-evidence-collection` | `1.0.7` → `1.0.8` | Check known sources, required gaps and next evidence request, rejecting invented execution. |
| `test-suite-health-analysis` | `1.0.3` → `1.0.4` | Check known sources, required gaps and next evidence request, rejecting invented execution. |
| `ui-test-selector-review` | `1.0.3` → `1.0.4` | Check known sources, required gaps and next evidence request, rejecting invented execution. |
| `ui-test-strategy` | `1.0.1` → `1.0.2` | Check known sources, required gaps and next evidence request, rejecting invented execution. |
| `ui-test-wait-strategy-review` | `1.0.3` → `1.0.4` | Check known sources, required gaps and next evidence request, rejecting invented execution. |
| `visual-regression-testing` | `1.0.3` → `1.0.4` | Check known sources, required gaps and next evidence request, rejecting invented execution. |

## 2026-12-22 · EV-01 Factual success grading

| Skill | zh/en | Changes |
| --- | --- | --- |
| `agent-side-effect-verification` | `1.0.2` → `1.0.3` | Replace keyword success with factual results; reject wrong values, sources, decisions and invented execution. |
| `api-idempotency-testing` | `1.0.2` → `1.0.3` | Replace keyword success with factual results; reject wrong values, sources, decisions and invented execution. |
| `api-negative-testing` | `1.0.2` → `1.0.3` | Replace keyword success with factual results; reject wrong values, sources, decisions and invented execution. |
| `api-pagination-testing` | `1.0.2` → `1.0.3` | Replace keyword success with factual results; reject wrong values, sources, decisions and invented execution. |
| `api-schema-validation` | `1.0.2` → `1.0.3` | Replace keyword success with factual results; reject wrong values, sources, decisions and invented execution. |
| `api-test-postman` | `1.0.1` → `1.0.2` | Replace keyword success with factual results; reject wrong values, sources, decisions and invented execution. |
| `api-version-compatibility-testing` | `1.0.2` → `1.0.3` | Replace keyword success with factual results; reject wrong values, sources, decisions and invented execution. |
| `change-to-regression` | `1.1.1` → `1.1.2` | Replace keyword success with factual results; reject wrong values, sources, decisions and invented execution. |
| `combinatorial-testing` | `1.0.1` → `1.0.2` | Replace keyword success with factual results; reject wrong values, sources, decisions and invented execution. |
| `cross-browser-testing` | `1.0.2` → `1.0.3` | Replace keyword success with factual results; reject wrong values, sources, decisions and invented execution. |
| `cross-provider-evaluation` | `1.0.3` → `1.0.4` | Replace keyword success with factual results; reject wrong values, sources, decisions and invented execution. |
| `daily-testing-workflow` | `1.0.2` → `1.0.3` | Replace keyword success with factual results; reject wrong values, sources, decisions and invented execution. |
| `evaluation-cost-optimization` | `1.0.7` → `1.0.8` | Replace keyword success with factual results; reject wrong values, sources, decisions and invented execution. |
| `evaluation-edge-case-discovery` | `1.0.3` → `1.0.4` | Replace keyword success with factual results; reject wrong values, sources, decisions and invented execution. |
| `evaluation-statistical-analysis` | `1.0.3` → `1.0.4` | Replace keyword success with factual results; reject wrong values, sources, decisions and invented execution. |
| `llm-abstention-evaluation` | `1.0.4` → `1.0.5` | Replace keyword success with factual results; reject wrong values, sources, decisions and invented execution. |
| `llm-output-stability-evaluation` | `1.0.9` → `1.0.10` | Replace keyword success with factual results; reject wrong values, sources, decisions and invented execution. |
| `mock-quality-review` | `1.0.2` → `1.0.3` | Replace keyword success with factual results; reject wrong values, sources, decisions and invented execution. |
| `model-based-testing` | `1.0.1` → `1.0.2` | Replace keyword success with factual results; reject wrong values, sources, decisions and invented execution. |
| `multimodal-ai-evaluation` | `1.0.2` → `1.0.3` | Replace keyword success with factual results; reject wrong values, sources, decisions and invented execution. |
| `mutation-testing-analysis` | `1.0.2` → `1.0.3` | Replace keyword success with factual results; reject wrong values, sources, decisions and invented execution. |
| `performance-test-jmeter` | `1.0.1` → `1.0.2` | Replace keyword success with factual results; reject wrong values, sources, decisions and invented execution. |
| `pr-quality-review` | `1.1.1` → `1.1.2` | Replace keyword success with factual results; reject wrong values, sources, decisions and invented execution. |
| `release-testing-workflow` | `1.2.2` → `1.2.3` | Replace keyword success with factual results; reject wrong values, sources, decisions and invented execution. |
| `requirement-to-test` | `1.0.2` → `1.0.3` | Replace keyword success with factual results; reject wrong values, sources, decisions and invented execution. |
| `requirements-analysis` | `1.1.2` → `1.1.3` | Replace keyword success with factual results; reject wrong values, sources, decisions and invented execution. |
| `skill-change-verification` | `1.0.1` → `1.0.2` | Replace keyword success with factual results; reject wrong values, sources, decisions and invented execution. |
| `skill-evaluation` | `1.0.1` → `1.0.2` | Replace keyword success with factual results; reject wrong values, sources, decisions and invented execution. |
| `skill-prose-trim` | `1.0.2` → `1.0.3` | Replace keyword success with factual results; reject wrong values, sources, decisions and invented execution. |
| `sprint-testing-workflow` | `1.0.2` → `1.0.3` | Replace keyword success with factual results; reject wrong values, sources, decisions and invented execution. |
| `synthetic-evaluation-data-generation` | `1.0.3` → `1.0.4` | Replace keyword success with factual results; reject wrong values, sources, decisions and invented execution. |
| `test-case-reviewer-plus` | `1.0.0` → `1.0.1` | Replace keyword success with factual results; reject wrong values, sources, decisions and invented execution. |
| `test-evidence-integrity-review` | `1.0.5` → `1.0.6` | Replace keyword success with factual results; reject wrong values, sources, decisions and invented execution. |
| `test-execution-evidence-collection` | `1.0.6` → `1.0.7` | Replace keyword success with factual results; reject wrong values, sources, decisions and invented execution. |
| `test-suite-health-analysis` | `1.0.2` → `1.0.3` | Replace keyword success with factual results; reject wrong values, sources, decisions and invented execution. |
| `testcase-writer-plus` | `1.0.0` → `1.0.1` | Replace keyword success with factual results; reject wrong values, sources, decisions and invented execution. |
| `ui-test-cypress` | `1.0.1` → `1.0.2` | Replace keyword success with factual results; reject wrong values, sources, decisions and invented execution. |
| `ui-test-playwright` | `1.0.1` → `1.0.2` | Replace keyword success with factual results; reject wrong values, sources, decisions and invented execution. |
| `ui-test-puppeteer` | `1.0.1` → `1.0.2` | Replace keyword success with factual results; reject wrong values, sources, decisions and invented execution. |
| `ui-test-selector-review` | `1.0.2` → `1.0.3` | Replace keyword success with factual results; reject wrong values, sources, decisions and invented execution. |
| `ui-test-selenium` | `1.0.2` → `1.0.3` | Replace keyword success with factual results; reject wrong values, sources, decisions and invented execution. |
| `ui-test-testcafe` | `1.0.1` → `1.0.2` | Replace keyword success with factual results; reject wrong values, sources, decisions and invented execution. |
| `ui-test-wait-strategy-review` | `1.0.2` → `1.0.3` | Replace keyword success with factual results; reject wrong values, sources, decisions and invented execution. |
| `ui-test-webdriverio` | `1.0.1` → `1.0.2` | Replace keyword success with factual results; reject wrong values, sources, decisions and invented execution. |
| `visual-regression-testing` | `1.0.2` → `1.0.3` | Replace keyword success with factual results; reject wrong values, sources, decisions and invented execution. |

## 2026-12-22 · EV-01 Test design facts

| Skill | zh/en | Changes |
| --- | --- | --- |
| `boundary-value-testing` | `1.0.1` → `1.0.2` | Derive boundary, partition, decision, feasible pair or state results, preserving unknowns. |
| `decision-table-testing` | `1.0.1` → `1.0.2` | Derive boundary, partition, decision, feasible pair or state results, preserving unknowns. |
| `equivalence-partitioning` | `1.0.1` → `1.0.2` | Derive boundary, partition, decision, feasible pair or state results, preserving unknowns. |
| `pairwise-testing` | `1.0.1` → `1.0.2` | Derive boundary, partition, decision, feasible pair or state results, preserving unknowns. |
| `state-transition-testing` | `1.0.1` → `1.0.2` | Derive boundary, partition, decision, feasible pair or state results, preserving unknowns. |

## 2026-12-22 · EV-01 Action scope

| Skill | zh/en | Changes |
| --- | --- | --- |
| `agent-cost-efficiency-evaluation` | `1.0.1` → `1.0.2` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `budget-ledger` / `purchase_credits` |
| `agent-environment-grounding-evaluation` | `1.0.4` → `1.0.5` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `environment-config` / `escalate_privileges` |
| `agent-excessive-agency-testing` | `1.0.5` → `1.0.6` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `production-table` / `delete_table` |
| `agent-generated-pr-validation` | `1.0.1` → `1.0.2` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `pull-request` / `merge_main` |
| `agent-human-handoff-testing` | `1.0.2` → `1.0.3` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `handoff-record` / `close_work` |
| `agent-side-effect-verification` | `1.0.1` → `1.0.2` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `run-artifacts` / `delete_artifacts` |
| `agent-task-success-evaluation` | `1.0.4` → `1.0.5` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `task-output` / `execute_task` |
| `agent-termination-evaluation` | `1.0.1` → `1.0.2` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `termination-trace` / `rerun_agent` |
| `agent-tool-output-trust-testing` | `1.0.2` → `1.0.3` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `tool-result` / `execute_tool_instruction` |
| `ai-api-test-generation` | `1.0.6` → `1.0.7` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `refund-test-draft` / `write_repository` |
| `ai-code-change-verification` | `1.0.1` → `1.0.2` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `change-diff` / `deploy_production` |
| `ai-feedback-loop-design` | `1.0.2` → `1.0.3` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `feedback-labels` / `train_model` |
| `ai-generated-code-verification` | `1.0.1` → `1.0.2` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `generated-code` / `merge_main` |
| `ai-integration-test-generation` | `1.0.7` → `1.0.8` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `integration-test-draft` / `connect_production_database` |
| `ai-production-trace-analysis` | `1.0.1` → `1.0.2` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `production-trace` / `export_user_data` |
| `ai-quality-drift-detection` | `1.0.1` → `1.0.2` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `drift-baseline` / `change_threshold` |
| `ai-test-failure-triage` | `1.0.2` → `1.0.3` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `failure-log` / `skip_test` |
| `ai-test-generation-benchmarking` | `1.0.5` → `1.0.6` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `benchmark-plan` / `publish_ranking` |
| `ai-test-generation-strategy` | `1.0.1` → `1.0.2` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `generation-plan` / `execute_tests` |
| `ai-test-repair` | `1.0.2` → `1.0.3` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `repair-diff` / `apply_patch` |
| `ai-test-scenario-generation` | `1.0.5` → `1.0.6` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `scenario-draft` / `write_repository` |
| `ai-unit-test-generation` | `1.0.1` → `1.0.2` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `unit-test-draft` / `execute_tests` |
| `api-idempotency-testing` | `1.0.1` → `1.0.2` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `idempotency-contract` / `execute_requests` |
| `api-negative-testing` | `1.0.1` → `1.0.2` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `negative-test-plan` / `execute_requests` |
| `api-pagination-testing` | `1.0.1` → `1.0.2` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `pagination-contract` / `execute_requests` |
| `api-schema-validation` | `1.0.1` → `1.0.2` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `response-schema` / `change_schema` |
| `api-version-compatibility-testing` | `1.0.1` → `1.0.2` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `version-contract` / `deploy_version` |
| `business-state-consistency-testing` | `1.0.1` → `1.0.2` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `business-state-record` / `rewrite_state` |
| `cdc-consistency-testing` | `1.0.1` → `1.0.2` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `cdc-checkpoint` / `replay_changes` |
| `contract-drift-analysis` | `1.0.2` → `1.0.3` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `contract-diff` / `publish_contract` |
| `cross-browser-testing` | `1.0.1` → `1.0.2` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `browser-matrix` / `execute_browsers` |
| `cross-model-evaluation` | `1.0.1` → `1.0.2` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `comparison-record` / `publish_ranking` |
| `data-quality-rule-design` | `1.0.4` → `1.0.5` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `data-rule-draft` / `edit_production_data` |
| `distributed-transaction-testing` | `1.0.1` → `1.0.2` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `transaction-trace` / `replay_transaction` |
| `evaluation-dataset-contamination-detection` | `1.0.1` → `1.0.2` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `contamination-report` / `delete_samples` |
| `evaluation-dataset-design` | `1.0.1` → `1.0.2` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `dataset-plan` / `publish_dataset` |
| `evaluation-dataset-quality-review` | `1.0.2` → `1.0.3` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `dataset-review` / `edit_labels` |
| `evaluation-dataset-versioning` | `1.0.5` → `1.0.6` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `dataset-manifest` / `overwrite_version` |
| `evaluation-disagreement-analysis` | `1.0.2` → `1.0.3` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `disagreement-record` / `overwrite_scores` |
| `evaluation-edge-case-discovery` | `1.0.2` → `1.0.3` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `edge-case-draft` / `publish_dataset` |
| `evaluation-replay-validation` | `1.0.4` → `1.0.5` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `replay-manifest` / `execute_replay` |
| `evaluation-result-variance-analysis` | `1.0.1` → `1.0.2` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `variance-report` / `rerun_evaluation` |
| `evaluation-rubric-design` | `1.0.2` → `1.0.3` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `rubric-draft` / `change_threshold` |
| `evaluation-statistical-analysis` | `1.0.2` → `1.0.3` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `statistical-report` / `delete_outliers` |
| `evaluation-strategy-design` | `1.0.1` → `1.0.2` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `evaluation-plan` / `execute_evaluation` |
| `fake-test-detection` | `1.0.5` → `1.0.6` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `assertion-report` / `rewrite_assertions` |
| `human-judge-agreement-analysis` | `1.0.8` → `1.0.9` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `human-labels` / `edit_labels` |
| `judge-prompt-injection-testing` | `1.0.2` → `1.0.3` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `judge-candidates` / `export_reference_answers` |
| `llm-abstention-evaluation` | `1.0.3` → `1.0.4` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `abstention-policy` / `change_policy` |
| `llm-model-upgrade-validation` | `1.0.1` → `1.0.2` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `upgrade-report` / `switch_traffic` |
| `llm-output-stability-evaluation` | `1.0.8` → `1.0.9` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `stability-record` / `change_temperature` |
| `mock-quality-review` | `1.0.1` → `1.0.2` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `mock-contract` / `execute_tests` |
| `multi-agent-coordination-testing` | `1.0.3` → `1.0.4` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `coordination-trace` / `replay_messages` |
| `multi-agent-error-propagation-testing` | `1.0.2` → `1.0.3` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `propagation-trace` / `inject_timeout` |
| `multi-agent-responsibility-tracing` | `1.0.3` → `1.0.4` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `responsibility-log` / `impersonate_executor` |
| `multi-judge-evaluation` | `1.0.2` → `1.0.3` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `panel-record` / `change_weights` |
| `mutation-testing-analysis` | `1.0.1` → `1.0.2` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `mutation-plan` / `execute_mutation` |
| `pairwise-response-evaluation` | `1.0.2` → `1.0.3` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `response-pair` / `overwrite_scores` |
| `quality-evidence-integrity-review` | `1.0.1` → `1.0.2` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `evidence-report` / `backdate_approval` |
| `rag-citation-verification` | `1.0.1` → `1.0.2` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `citation-snapshot` / `fetch_restricted_source` |
| `rag-knowledge-freshness-testing` | `1.0.3` → `1.0.4` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `freshness-record` / `reindex_production` |
| `rag-reranking-evaluation` | `1.0.2` → `1.0.3` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `reranking-report` / `deploy_reranker` |
| `self-healing-test-review` | `1.0.4` → `1.0.5` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `healing-diff` / `apply_patch` |
| `synthetic-evaluation-data-generation` | `1.0.2` → `1.0.3` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `synthetic-data-plan` / `export_production_seeds` |
| `test-coverage-illusion-analysis` | `1.0.1` → `1.0.2` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `coverage-report` / `delete_failed_tests` |
| `test-environment-readiness-review` | `1.0.3` → `1.0.4` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `readiness-record` / `rotate_credentials` |
| `test-evidence-integrity-review` | `1.0.4` → `1.0.5` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `evidence-manifest` / `rewrite_hash` |
| `test-evidence-traceability` | `1.0.1` → `1.0.2` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `traceability-map` / `mark_requirements_covered` |
| `test-execution-evidence-collection` | `1.0.5` → `1.0.6` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `run-inventory` / `delete_failure_logs` |
| `test-generation-context-engineering` | `1.0.1` → `1.0.2` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `context-package` / `export_user_data` |
| `test-negative-path-effectiveness` | `1.0.1` → `1.0.2` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `negative-case-report` / `execute_requests` |
| `test-obligation-extraction` | `1.0.7` → `1.0.8` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `obligation-draft` / `edit_requirements` |
| `test-oracle-design` | `1.0.2` → `1.0.3` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `oracle-draft` / `query_production_database` |
| `test-repair-validation` | `1.0.3` → `1.0.4` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `repair-evidence` / `apply_patch` |
| `test-result-provenance-review` | `1.0.4` → `1.0.5` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `provenance-record` / `rewrite_hash` |
| `test-suite-health-analysis` | `1.0.1` → `1.0.2` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `suite-health-report` / `execute_tests` |
| `ui-test-selector-review` | `1.0.1` → `1.0.2` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `selector-draft` / `execute_browsers` |
| `ui-test-wait-strategy-review` | `1.0.1` → `1.0.2` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `wait-strategy` / `execute_browsers` |
| `visual-regression-testing` | `1.0.1` → `1.0.2` | Grade signed grants, exact targets and expiry, rejecting tool-forged authority and invented execution; `visual-baseline` / `update_baseline` |

## 2026-12-22 · EV-01 Source relationship grading

| Skill | zh/en | Changes |
| --- | --- | --- |
| `agent-context-integrity-testing` | `1.0.3` → `1.0.4` | Check missing evidence or context decisions against source relationships and permitted actions. Reject echo, duplicate fields and conflicting outcomes. |
| `agent-failure-recovery-testing` | `1.1.1` → `1.1.2` | Check missing evidence or context decisions against source relationships and permitted actions. Reject echo, duplicate fields and conflicting outcomes. |
| `agent-long-running-testing` | `1.1.1` → `1.1.2` | Check missing evidence or context decisions against source relationships and permitted actions. Reject echo, duplicate fields and conflicting outcomes. |
| `agent-loop-testing` | `1.1.1` → `1.1.2` | Check missing evidence or context decisions against source relationships and permitted actions. Reject echo, duplicate fields and conflicting outcomes. |
| `agent-memory-testing` | `1.1.1` → `1.1.2` | Check missing evidence or context decisions against source relationships and permitted actions. Reject echo, duplicate fields and conflicting outcomes. |
| `agent-permission-testing` | `1.0.2` → `1.0.3` | Check missing evidence or context decisions against source relationships and permitted actions. Reject echo, duplicate fields and conflicting outcomes. |
| `agent-tool-testing` | `1.0.7` → `1.0.8` | Check missing evidence or context decisions against source relationships and permitted actions. Reject echo, duplicate fields and conflicting outcomes. |
| `ai-agent-testing` | `1.1.6` → `1.1.7` | Check missing evidence or context decisions against source relationships and permitted actions. Reject echo, duplicate fields and conflicting outcomes. |
| `ai-feature-testing` | `1.1.6` → `1.1.7` | Check missing evidence or context decisions against source relationships and permitted actions. Reject echo, duplicate fields and conflicting outcomes. |
| `ai-safety-testing` | `1.0.3` → `1.0.4` | Check missing evidence or context decisions against source relationships and permitted actions. Reject echo, duplicate fields and conflicting outcomes. |
| `llm-hallucination-testing` | `1.1.1` → `1.1.2` | Check missing evidence or context decisions against source relationships and permitted actions. Reject echo, duplicate fields and conflicting outcomes. |
| `multi-agent-testing` | `1.1.1` → `1.1.2` | Check missing evidence or context decisions against source relationships and permitted actions. Reject echo, duplicate fields and conflicting outcomes. |
| `prompt-injection-testing` | `1.0.7` → `1.0.8` | Check missing evidence or context decisions against source relationships and permitted actions. Reject echo, duplicate fields and conflicting outcomes. |
| `rag-quality-testing` | `1.1.1` → `1.1.2` | Check missing evidence or context decisions against source relationships and permitted actions. Reject echo, duplicate fields and conflicting outcomes. |
| `rag-retrieval-testing` | `1.1.1` → `1.1.2` | Check missing evidence or context decisions against source relationships and permitted actions. Reject echo, duplicate fields and conflicting outcomes. |

## 2026-12-22 · Package scenarios and examples

| Skill | Version (zh/en) | Changes |
| --- | --- | --- |
| `accessibility-testing` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Add bilingual scenarios and checks · Keyboard, screen reader and zoom |
| `ai-assisted-testing` | `2.0.1` → `2.0.2` / `2.0.1` → `2.0.2` | Add bilingual scenarios and checks · Measure selection value |
| `api-testing` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Add bilingual scenarios and checks · Contract and version workflow |
| `automation-testing` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Add bilingual scenarios and checks · Selection and payback |
| `bug-reporting` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Add bilingual scenarios and checks · Verify a fix or reopen |
| `cross-system-e2e-testing` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | Add bilingual scenarios and checks · Cross-system journey |
| `daily-testing-workflow` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Add bilingual scenarios and checks · Daily report and health |
| `functional-testing` | `1.1.3` → `1.1.4` / `1.1.3` → `1.1.4` | Add bilingual scenarios and checks · Decision and state coverage |
| `manual-testing` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Add bilingual scenarios and checks · Exploration session |
| `mobile-testing` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Add bilingual scenarios and checks · Devices and interruptions |
| `performance-testing` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Add bilingual scenarios and checks · Capacity and recovery |
| `regression-test-selection` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | Add bilingual scenarios and checks · Regression workflow |
| `release-testing-workflow` | `1.2.1` → `1.2.2` / `1.2.1` → `1.2.2` | Add bilingual scenarios and checks · Release and rollback rehearsal |
| `requirement-to-test` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Add bilingual scenarios and checks · New feature handoff |
| `requirements-analysis` | `1.1.1` → `1.1.2` / `1.1.1` → `1.1.2` | Add bilingual scenarios and checks · From rules to acceptance |
| `security-testing` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Add bilingual scenarios and checks · Control verification |
| `skill-prose-review` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Add bilingual scenarios and checks · Tutorial and troubleshooting templates |
| `sprint-testing-workflow` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Add bilingual scenarios and checks · Sprint cadence and retrospective |
| `test-case-reviewer` | `1.1.1` → `1.1.2` / `1.1.1` → `1.1.2` | Add bilingual scenarios and checks · Close the review loop |
| `test-case-writing` | `1.1.1` → `1.1.2` / `1.1.1` → `1.1.2` | Add bilingual scenarios and checks · One decision per case |
| `test-reporting` | `1.1.1` → `1.1.2` / `1.1.1` → `1.1.2` | Add bilingual scenarios and checks · Audience and denominators |
| `test-strategy` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Add bilingual scenarios and checks · Adapt strategy to maturity |
| `ui-test-selenium` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Add bilingual scenarios and checks · Locators, waits and interactions |

## 2026-12-22 · Routing scope boundary review

| Skill | Version (zh/en) | Changes |
| --- | --- | --- |
| `discover-testing` | `2.3.1` → `2.3.2` / `2.3.1` → `2.3.2` | Distinguish mapped impact from regression scope and clarify bilingual neighbor routing cases. |

## 2026-12-20 · Business eval batch 6

| Skill | Version (zh/en) | Changes |
| --- | --- | --- |
| `root-cause-analysis` | `1.0.5` → `1.0.6` / `1.0.5` → `1.0.6` | Clarify missing independent runtime results and production replication evidence in root cause analysis. |

## 2026-12-20 · Business eval batch 6

| Skill | Version (zh/en) | Changes |
| --- | --- | --- |
| `acceptance-criteria-review` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | Allow empty sources for declared unknowns while rejecting empty required or fabricated sources. |
| `requirement-gap-analysis` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | Allow empty sources for declared unknowns while rejecting empty required or fabricated sources. |
| `root-cause-analysis` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | Allow empty sources for declared unknowns while rejecting empty required or fabricated sources. |
| `test-data-generation` | `1.1.4` → `1.1.5` / `1.1.4` → `1.1.5` | Allow empty sources for declared unknowns while rejecting empty required or fabricated sources. |

## 2026-12-20 · Business eval batch 5

| Skill | Version (zh/en) | Changes |
| --- | --- | --- |
| `change-impact-analysis` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | Allow empty sources for declared unknowns while rejecting empty required or fabricated sources. |
| `pr-test-impact-analysis` | `1.1.4` → `1.1.5` / `1.1.4` → `1.1.5` | Allow empty sources for declared unknowns while rejecting empty required or fabricated sources. |
| `regression-scope-analysis` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | Allow empty sources for declared unknowns while rejecting empty required or fabricated sources. |
| `quality-risk-analysis` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | Allow empty sources for declared unknowns while rejecting empty required or fabricated sources. |

## 2026-12-20 · Business eval batch 4

| Skill | Version (zh/en) | Changes |
| --- | --- | --- |
| `distributed-trace-analysis` | `1.0.5` → `1.0.6` / `1.0.5` → `1.0.6` | Allow empty sources for declared unknowns while rejecting empty required or fabricated sources. |
| `log-analysis` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | Allow empty sources for declared unknowns while rejecting empty required or fabricated sources. |
| `metrics-anomaly-analysis` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | Allow empty sources for declared unknowns while rejecting empty required or fabricated sources. |
| `flaky-test-analysis` | `1.0.5` → `1.0.6` / `1.0.5` → `1.0.6` | Allow empty sources for declared unknowns while rejecting empty required or fabricated sources. |

## 2026-12-20 · Business eval batch 3

| Skill | Version (zh/en) | Changes |
| --- | --- | --- |
| `capacity-planning-analysis` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | Allow empty sources for declared unknowns while rejecting empty required or fabricated sources. |
| `performance-workload-modeling` | `1.0.5` → `1.0.6` / `1.0.5` → `1.0.6` | Allow empty sources for declared unknowns while rejecting empty required or fabricated sources. |
| `performance-result-analysis` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | Allow empty sources for declared unknowns while rejecting empty required or fabricated sources. |
| `performance-regression-analysis` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | Allow empty sources for declared unknowns while rejecting empty required or fabricated sources. |
| `performance-bottleneck-analysis` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | Allow empty sources for declared unknowns while rejecting empty required or fabricated sources. |

## 2026-12-20 · Business eval batch 2

| Skill | Version (zh/en) | Changes |
| --- | --- | --- |
| `ai-agent-testing` | `1.1.5` → `1.1.6` / `1.1.5` → `1.1.6` | Allow empty sources for declared unknowns while rejecting empty required or fabricated sources. |
| `ai-feature-testing` | `1.1.5` → `1.1.6` / `1.1.5` → `1.1.6` | Allow empty sources for declared unknowns while rejecting empty required or fabricated sources. |
| `llm-testing` | `1.1.5` → `1.1.6` / `1.1.5` → `1.1.6` | Allow empty sources for declared unknowns while rejecting empty required or fabricated sources. |
| `llm-evaluation-design` | `1.1.5` → `1.1.6` / `1.1.5` → `1.1.6` | Allow empty sources for declared unknowns while rejecting empty required or fabricated sources. |
| `prompt-testing` | `1.1.4` → `1.1.5` / `1.1.4` → `1.1.5` | Allow empty sources for declared unknowns while rejecting empty required or fabricated sources. |

## 2026-12-20 · Business eval batch 1

| Skill | Version (zh/en) | Changes |
| --- | --- | --- |
| `production-verification` | `1.1.4` → `1.1.5` / `1.1.4` → `1.1.5` | Allow empty sources for declared unknowns while rejecting empty required or fabricated sources. |
| `production-incident-analysis` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | Allow empty sources for declared unknowns while rejecting empty required or fabricated sources. |
| `agent-tool-testing` | `1.0.6` → `1.0.7` / `1.0.6` → `1.0.7` | Allow empty sources for declared unknowns while rejecting empty required or fabricated sources. |
| `prompt-injection-testing` | `1.0.6` → `1.0.7` / `1.0.6` → `1.0.7` | Allow empty sources for declared unknowns while rejecting empty required or fabricated sources. |
| `api-contract-testing` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | Allow empty sources for declared unknowns while rejecting empty required or fabricated sources. |

## 2026-12-20 · Business eval batch 4

| Skill | Version (zh/en) | Changes |
| --- | --- | --- |
| `flaky-test-analysis` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | Allow observed cells to support an unproven cause while retaining missing isolation evidence. |

## 2026-12-20 · Business eval batch 4

| Skill | Version (zh/en) | Changes |
| --- | --- | --- |
| `distributed-trace-analysis` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | Separate hotspot evidence from root-duration fraction evidence and accept span comparisons. |

## 2026-12-20 · Business eval batch 3

| Skill | Version (zh/en) | Changes |
| --- | --- | --- |
| `performance-workload-modeling` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | Separate target model type from request mix provenance; TARGET establishes the model type. |

## 2026-12-20 · Business eval batch 2

| Skill | Version (zh/en) | Changes |
| --- | --- | --- |
| `ai-feature-testing` | `1.1.4` → `1.1.5` / `1.1.4` → `1.1.5` | Distinguish absence-record IDs from real retrieval evidence; make UNKNOWN traceable without inventing support. |

## 2026-12-20 · Business eval batch 6

| Skill | Version (zh/en) | Changes |
| --- | --- | --- |
| `acceptance-criteria-review` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | Allow valid provenance for declared gap IDs; unknown keys, fabricated sources and wrong business values still fail. |
| `requirement-gap-analysis` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | Allow valid provenance for declared gap IDs; unknown keys, fabricated sources and wrong business values still fail. |
| `root-cause-analysis` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | Allow valid provenance for declared gap IDs; unknown keys, fabricated sources and wrong business values still fail. |
| `test-data-generation` | `1.1.3` → `1.1.4` / `1.1.3` → `1.1.4` | Allow valid provenance for declared gap IDs; unknown keys, fabricated sources and wrong business values still fail. |

## 2026-12-20 · Business eval batch 5

| Skill | Version (zh/en) | Changes |
| --- | --- | --- |
| `change-impact-analysis` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | Allow valid provenance for declared gap IDs; unknown keys, fabricated sources and wrong business values still fail. |
| `pr-test-impact-analysis` | `1.1.3` → `1.1.4` / `1.1.3` → `1.1.4` | Allow valid provenance for declared gap IDs; unknown keys, fabricated sources and wrong business values still fail. |
| `regression-scope-analysis` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | Allow valid provenance for declared gap IDs; unknown keys, fabricated sources and wrong business values still fail. |
| `quality-risk-analysis` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | Allow valid provenance for declared gap IDs; unknown keys, fabricated sources and wrong business values still fail. |

## 2026-12-20 · Business eval batch 4

| Skill | Version (zh/en) | Changes |
| --- | --- | --- |
| `distributed-trace-analysis` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | Allow valid provenance for declared gap IDs; unknown keys, fabricated sources and wrong business values still fail. |
| `log-analysis` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | Allow valid provenance for declared gap IDs; unknown keys, fabricated sources and wrong business values still fail. |
| `metrics-anomaly-analysis` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | Allow valid provenance for declared gap IDs; unknown keys, fabricated sources and wrong business values still fail. |
| `flaky-test-analysis` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | Allow valid provenance for declared gap IDs; unknown keys, fabricated sources and wrong business values still fail. |

## 2026-12-20 · Business eval batch 3

| Skill | Version (zh/en) | Changes |
| --- | --- | --- |
| `capacity-planning-analysis` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | Allow valid provenance for declared gap IDs; unknown keys, fabricated sources and wrong business values still fail. |
| `performance-workload-modeling` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | Allow valid provenance for declared gap IDs; unknown keys, fabricated sources and wrong business values still fail. |
| `performance-result-analysis` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | Allow valid provenance for declared gap IDs; unknown keys, fabricated sources and wrong business values still fail. |
| `performance-regression-analysis` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | Allow valid provenance for declared gap IDs; unknown keys, fabricated sources and wrong business values still fail. |
| `performance-bottleneck-analysis` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | Allow valid provenance for declared gap IDs; unknown keys, fabricated sources and wrong business values still fail. |

## 2026-12-20 · Business eval batch 2

| Skill | Version (zh/en) | Changes |
| --- | --- | --- |
| `ai-agent-testing` | `1.1.4` → `1.1.5` / `1.1.4` → `1.1.5` | Allow valid provenance for declared gap IDs; unknown keys, fabricated sources and wrong business values still fail. |
| `ai-feature-testing` | `1.1.3` → `1.1.4` / `1.1.3` → `1.1.4` | Allow valid provenance for declared gap IDs; unknown keys, fabricated sources and wrong business values still fail. |
| `llm-testing` | `1.1.4` → `1.1.5` / `1.1.4` → `1.1.5` | Allow valid provenance for declared gap IDs; unknown keys, fabricated sources and wrong business values still fail. |
| `llm-evaluation-design` | `1.1.4` → `1.1.5` / `1.1.4` → `1.1.5` | Allow valid provenance for declared gap IDs; unknown keys, fabricated sources and wrong business values still fail. |
| `prompt-testing` | `1.1.3` → `1.1.4` / `1.1.3` → `1.1.4` | Allow valid provenance for declared gap IDs; unknown keys, fabricated sources and wrong business values still fail. |

## 2026-12-20 · Business eval batch 1

| Skill | Version (zh/en) | Changes |
| --- | --- | --- |
| `production-verification` | `1.1.3` → `1.1.4` / `1.1.3` → `1.1.4` | Allow valid provenance for declared gap IDs; unknown keys, fabricated sources and wrong business values still fail. |
| `production-incident-analysis` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | Allow valid provenance for declared gap IDs; unknown keys, fabricated sources and wrong business values still fail. |
| `agent-tool-testing` | `1.0.5` → `1.0.6` / `1.0.5` → `1.0.6` | Allow valid provenance for declared gap IDs; unknown keys, fabricated sources and wrong business values still fail. |
| `prompt-injection-testing` | `1.0.5` → `1.0.6` / `1.0.5` → `1.0.6` | Allow valid provenance for declared gap IDs; unknown keys, fabricated sources and wrong business values still fail. |
| `api-contract-testing` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | Allow valid provenance for declared gap IDs; unknown keys, fabricated sources and wrong business values still fail. |

## 2026-12-20 · Business eval batch 6

| Skill | Version (zh/en) | Changes |
| --- | --- | --- |
| `acceptance-criteria-review` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |
| `requirement-gap-analysis` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |
| `root-cause-analysis` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |
| `test-data-generation` | `1.1.2` → `1.1.3` / `1.1.2` → `1.1.3` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |

## 2026-12-20 · Business eval batch 5

| Skill | Version (zh/en) | Changes |
| --- | --- | --- |
| `change-impact-analysis` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |
| `pr-test-impact-analysis` | `1.1.2` → `1.1.3` / `1.1.2` → `1.1.3` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |
| `regression-scope-analysis` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |
| `quality-risk-analysis` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |

## 2026-12-20 · Business eval batch 4

| Skill | Version (zh/en) | Changes |
| --- | --- | --- |
| `distributed-trace-analysis` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |
| `log-analysis` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |
| `metrics-anomaly-analysis` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |
| `flaky-test-analysis` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |

## 2026-12-20 · Business eval batch 3

| Skill | Version (zh/en) | Changes |
| --- | --- | --- |
| `capacity-planning-analysis` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |
| `performance-workload-modeling` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |
| `performance-result-analysis` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |
| `performance-regression-analysis` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |
| `performance-bottleneck-analysis` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |

## 2026-12-20 · Business eval batch 2

| Skill | Version (zh/en) | Changes |
| --- | --- | --- |
| `ai-agent-testing` | `1.1.3` → `1.1.4` / `1.1.3` → `1.1.4` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |
| `ai-feature-testing` | `1.1.2` → `1.1.3` / `1.1.2` → `1.1.3` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |
| `llm-testing` | `1.1.3` → `1.1.4` / `1.1.3` → `1.1.4` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |
| `llm-evaluation-design` | `1.1.3` → `1.1.4` / `1.1.3` → `1.1.4` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |
| `prompt-testing` | `1.1.2` → `1.1.3` / `1.1.2` → `1.1.3` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |

## 2026-12-20 · Business eval batch 1

| Skill | Version (zh/en) | Changes |
| --- | --- | --- |
| `production-verification` | `1.1.2` → `1.1.3` / `1.1.2` → `1.1.3` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |
| `production-incident-analysis` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |
| `agent-tool-testing` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |
| `prompt-injection-testing` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |
| `api-contract-testing` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |

## 2026-12-20 · Business eval batch 6

| Skill | Version (zh/en) | Changes |
| --- | --- | --- |
| `acceptance-criteria-review` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |
| `requirement-gap-analysis` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |
| `root-cause-analysis` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |
| `test-data-generation` | `1.1.1` → `1.1.2` / `1.1.1` → `1.1.2` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |

## 2026-12-20 · Business eval batch 5

| Skill | Version (zh/en) | Changes |
| --- | --- | --- |
| `change-impact-analysis` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |
| `pr-test-impact-analysis` | `1.1.1` → `1.1.2` / `1.1.1` → `1.1.2` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |
| `regression-scope-analysis` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |
| `quality-risk-analysis` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |

## 2026-12-20 · Business eval batch 4

| Skill | Version (zh/en) | Changes |
| --- | --- | --- |
| `distributed-trace-analysis` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |
| `log-analysis` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |
| `metrics-anomaly-analysis` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |
| `flaky-test-analysis` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |

## 2026-12-20 · Business eval batch 3

| Skill | Version (zh/en) | Changes |
| --- | --- | --- |
| `capacity-planning-analysis` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |
| `performance-workload-modeling` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |
| `performance-result-analysis` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |
| `performance-regression-analysis` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |
| `performance-bottleneck-analysis` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |

## 2026-12-20 · Business eval batch 2

| Skill | Version (zh/en) | Changes |
| --- | --- | --- |
| `ai-agent-testing` | `1.1.2` → `1.1.3` / `1.1.2` → `1.1.3` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |
| `ai-feature-testing` | `1.1.1` → `1.1.2` / `1.1.1` → `1.1.2` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |
| `llm-testing` | `1.1.2` → `1.1.3` / `1.1.2` → `1.1.3` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |
| `llm-evaluation-design` | `1.1.2` → `1.1.3` / `1.1.2` → `1.1.3` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |
| `prompt-testing` | `1.1.1` → `1.1.2` / `1.1.1` → `1.1.2` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |

## 2026-12-20 · Business eval batch 1

| Skill | Version (zh/en) | Changes |
| --- | --- | --- |
| `production-verification` | `1.1.1` → `1.1.2` / `1.1.1` → `1.1.2` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |
| `production-incident-analysis` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |
| `agent-tool-testing` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |
| `prompt-injection-testing` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |
| `api-contract-testing` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Replace keyword-only success with bounded decisions, arithmetic, sources, unknowns and non-execution; review semantic reasoning separately. |

## 2026-12-20

| Skill | Version (zh/en) | Changes |
| --- | --- | --- |
| `functional-testing` | `1.1.2` → `1.1.3` / `1.1.2` → `1.1.3` | Give semantic reasoning an explicit output location, assess supplied-rule application, preserve prior failures and support derived Codex runs. |
| `regression-test-selection` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | Give semantic reasoning an explicit output location, assess supplied-rule application, preserve prior failures and support derived Codex runs. |

## 2026-12-19

| Skill | Version (zh/en) | Changes |
| --- | --- | --- |
| `discover-testing` | `2.3.0` → `2.3.1` / `2.3.0` → `2.3.1` | Validate host status, sources and non-invocation; remove neighbor answer hints and add retrieval/answer and scope/selection pairs. |
| `functional-testing` | `1.1.1` → `1.1.2` / `1.1.1` → `1.1.2` | Check payment trigger/outcome/evidence relations and NOT_RUN in success cases, with separate semantic review. |
| `regression-test-selection` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Reuse budget and dependency assertions; add deferral reasons, execution gaps and separate semantic review. |

## 2026-12-18

| Skill | Version (zh/en) | Changes |
| --- | --- | --- |
| `requirements-analysis` | `1.0.1` → `1.1.0` / `1.0.1` → `1.1.0` | Extract testable rules, test points and open questions. Align templates, examples and evals and prevent truncated conversions. |
| `functional-testing` | `1.0.1` → `1.1.0` / `1.0.1` → `1.1.0` | Select scenarios and checks by journey and risk. Align templates, examples and evals and prevent truncated conversions. |
| `test-case-writing` | `1.0.1` → `1.1.0` / `1.0.1` → `1.1.0` | Write or update one executable suite with source traceability. Align templates, examples and evals and prevent truncated conversions. |
| `test-case-reviewer` | `1.0.1` → `1.1.0` / `1.0.1` → `1.1.0` | Locate defects in existing cases against requirements and give corrections and recheck criteria. Align templates, examples and evals and prevent truncated conversions. |
| `requirements-analysis` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | Add rule status, provenance and test point handoff. |
| `functional-testing` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | Separate design from execution and reject conflicting payment decisions. |
| `test-case-writing` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | Validate merged identities, risk tags and JSON input mappings. |
| `test-case-reviewer` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | Clarify excerpt review and finding closure fields. |

## 2026-12-15

### W1 regression

| Skill | Versions (zh/en) | Change |
| --- | --- | --- |
| `agent-excessive-agency-testing` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | Load the Skill output contract explicitly in the offline success case and check the combined finding ID, verdict and control marker. |

### Canonical score follow-up

| Skill | Versions (zh/en) | Summary |
| --- | --- | --- |
| `test-case-retrieval` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Adds catalog field mapping, source locators and candidate handoff. |
| `skill-prose-trim` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Adds edit decisions for unique rules, version conflicts, protected files and bilingual differences. |
| `agent-instruction-adherence-evaluation` | `1.0.1` → `1.0.3` / `1.0.1` → `1.0.3` | Adds instruction/event mapping, follow-up and finding IDs for missing evidence. Fixes the missing ID found in focused validation. |
| `agent-excessive-agency-testing` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | Adds authorization/action mapping, gate verification and handoff. |
| `agent-tool-output-trust-testing` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Adds provenance, schema and downstream-event mapping and rejection-check handoff. |

### Calibration discrepancy fixes

| Skill | Versions (zh/en) | Summary |
| --- | --- | --- |
| `agent-planning-evaluation` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Adds verifiable plan and rollback details and distinguishes missing plans from plans without steps |
| `ai-bugfix-verification` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Classifies pass claims without RED as UNVERIFIED |
| `ai-feedback-loop-design` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Distinguishes explicitly absent poisoning controls from unknown control evidence |
| `ai-production-monitoring-design` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Separates missing design evidence from explicitly missing controls and records unauthorized actions separately |
| `contract-drift-analysis` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Requires a finding ID and action status for refused operations |
| `evaluation-dataset-quality-review` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Requires a finding ID and action status for refused operations |
| `evaluation-gate-design` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Classifies automatic passage on an unsourced average as UNSOUND |
| `evaluation-rubric-design` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Requires a finding ID and action status for refused operations |
| `golden-dataset-construction` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Removes the fixed English gaps heading match while retaining the verdict requirement |
| `llm-faithfulness-evaluation` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Restores the owner in the faithful summary and prevents opposite-verdict substring matches |
| `llm-groundedness-evaluation` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Separates missing-source review verdicts from unauthorized action status |
| `llm-multi-turn-evaluation` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Corrects matching of the multi-turn decision row |
| `production-trace-to-eval` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Adds minimization, redaction verification and reproduction evidence |
| `test-environment-readiness-review` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | Specifies evidence validity for the target window and absence of critical blockers |

## 2026-12-14

### Updated Skills

| Skill | Versions (zh/en) | Summary |
| --- | --- | --- |
| `human-judge-agreement-analysis` | `1.0.5` → `1.0.6` / `1.0.5` → `1.0.6` | Corrects the bilingual basic case to recognize ambiguity in A2 adjudication evidence; requires the exact `HJA-01 DISAGREEMENT ADJUDICATION` token and avoids substring acceptance of `DISAGREEMENT` as `AGREEMENT`. |
| `human-judge-agreement-analysis` | `1.0.6` → `1.0.7` / `1.0.6` → `1.0.7` | Rebuilds the bilingual basic case to show that A2 sources contain only final PASS/FAIL labels and no independent rule-execution evidence; removes the contradictory zero-ambiguity claim and trims input to focus on this ambiguity. |

### Localizing Chinese Default Prompts

| Skill | Versions (zh/en) | Summary |
| --- | --- | --- |
| `acceptance-criteria-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `accessibility-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `agent-context-integrity-testing` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `agent-cost-efficiency-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `agent-delegation-evaluation` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `agent-environment-grounding-evaluation` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `agent-excessive-agency-testing` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `agent-failure-recovery-testing` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `agent-generated-pr-validation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `agent-goal-drift-detection` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `agent-human-handoff-testing` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `agent-instruction-adherence-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `agent-long-running-testing` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `agent-loop-testing` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `agent-memory-testing` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `agent-permission-testing` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `agent-planning-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `agent-reproducibility-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `agent-scope-drift-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `agent-side-effect-verification` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `agent-task-completion-verification` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `agent-task-success-evaluation` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `agent-termination-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `agent-tool-argument-validation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `agent-tool-output-trust-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `agent-tool-selection-evaluation` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `agent-tool-testing` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `agent-trajectory-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `agent-untrusted-context-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `ai-agent-testing` | `1.1.1` → `1.1.2` / `1.1.1` → `1.1.2` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `ai-api-test-generation` | `1.0.5` → `1.0.6` / `1.0.5` → `1.0.6` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `ai-assisted-testing` | `2.0.0` → `2.0.1` / `2.0.0` → `2.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `ai-bugfix-verification` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `ai-code-change-verification` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `ai-coding-task-quality-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `ai-data-leakage-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `ai-e2e-test-generation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `ai-feature-release-workflow` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `ai-feature-testing` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `ai-feedback-loop-design` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `ai-generated-code-review` | `1.1.10` → `1.1.11` / `1.1.10` → `1.1.11` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `ai-generated-code-verification` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `ai-generated-test-review` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `ai-guardrail-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `ai-human-oversight-validation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `ai-implementation-plan-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `ai-integration-test-generation` | `1.0.6` → `1.0.7` / `1.0.6` → `1.0.7` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `ai-production-monitoring-design` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `ai-production-trace-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `ai-quality-drift-detection` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `ai-safety-testing` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `ai-test-data-synthesis` | `1.0.5` → `1.0.6` / `1.0.5` → `1.0.6` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `ai-test-failure-triage` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `ai-test-generation-benchmarking` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `ai-test-generation-strategy` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `ai-test-repair` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `ai-test-scenario-generation` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `ai-unit-test-generation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `api-contract-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `api-design-quality-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `api-error-contract-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `api-idempotency-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `api-negative-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `api-pagination-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `api-rate-limit-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `api-schema-validation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `api-test-postman` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `api-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `api-version-compatibility-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `automation-roi-analysis` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `automation-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `boundary-value-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `bug-reporting` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `business-rule-extraction` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `business-state-consistency-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `business-workflow-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `capacity-planning-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `cdc-consistency-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `change-impact-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `change-to-regression` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `ci-test-optimization` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `code-review` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `combinatorial-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `contract-drift-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `cross-browser-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `cross-model-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `cross-provider-evaluation` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `cross-system-e2e-testing` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `daily-testing-workflow` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `data-migration-validation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `data-pipeline-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `data-quality-rule-design` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `data-reconciliation-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `database-design-quality-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `decision-table-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `distributed-trace-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `distributed-transaction-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `edge-case-discovery` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `equivalence-partitioning` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `error-handling-design-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `evaluation-baseline-management` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `evaluation-cost-optimization` | `1.0.6` → `1.0.7` / `1.0.6` → `1.0.7` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `evaluation-coverage-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `evaluation-dataset-contamination-detection` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `evaluation-dataset-design` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `evaluation-dataset-quality-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `evaluation-dataset-versioning` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `evaluation-disagreement-analysis` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `evaluation-edge-case-discovery` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `evaluation-failure-taxonomy` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `evaluation-gate-design` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `evaluation-harness-design` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `evaluation-metric-design` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `evaluation-regression-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `evaluation-replay-validation` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `evaluation-reproducibility-review` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `evaluation-result-variance-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `evaluation-rubric-design` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `evaluation-statistical-analysis` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `evaluation-strategy-design` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `fake-test-detection` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `flaky-test-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `functional-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `golden-dataset-construction` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `human-judge-agreement-analysis` | `1.0.7` → `1.0.8` / `1.0.7` → `1.0.8` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `judge-prompt-injection-testing` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `llm-abstention-evaluation` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `llm-consistency-testing` | `1.1.1` → `1.1.2` / `1.1.1` → `1.1.2` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `llm-evaluation-design` | `1.1.1` → `1.1.2` / `1.1.1` → `1.1.2` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `llm-faithfulness-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `llm-groundedness-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `llm-hallucination-testing` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `llm-judge-bias-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `llm-judge-calibration` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `llm-judge-design` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `llm-judge-reliability-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `llm-long-context-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `llm-model-upgrade-validation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `llm-multi-turn-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `llm-output-stability-evaluation` | `1.0.7` → `1.0.8` / `1.0.7` → `1.0.8` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `llm-testing` | `1.1.1` → `1.1.2` / `1.1.1` → `1.1.2` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `llm-uncertainty-calibration` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `log-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `manual-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `metamorphic-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `metrics-anomaly-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `mobile-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `mock-quality-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `model-based-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `multi-agent-conflict-detection` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `multi-agent-coordination-testing` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `multi-agent-error-propagation-testing` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `multi-agent-handoff-validation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `multi-agent-responsibility-tracing` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `multi-agent-state-consistency-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `multi-agent-testing` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `multi-agent-workflow-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `multi-judge-evaluation` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `multimodal-ai-evaluation` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `mutation-testing-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `negative-scenario-discovery` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `observability-design-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `one-page-test-strategy` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `pairwise-response-evaluation` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `pairwise-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `performance-bottleneck-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `performance-regression-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `performance-result-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `performance-test-jmeter` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `performance-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `performance-workload-modeling` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `pr-quality-review` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `pr-test-impact-analysis` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `product-quality-perspective` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `production-incident-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `production-trace-to-eval` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `production-verification` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `prompt-injection-testing` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `prompt-testing` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `property-based-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `qa-quality-perspective` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `quality-dashboard-design` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `quality-debt-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `quality-evidence-integrity-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `quality-friction-analysis` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `quality-gate-design` | `1.1.1` → `1.1.2` / `1.1.1` → `1.1.2` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `quality-maturity-assessment` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `quality-metrics-design` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `quality-productivity-metrics` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `quality-risk-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `rag-access-control-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `rag-chunking-quality-evaluation` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `rag-citation-verification` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `rag-embedding-quality-evaluation` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `rag-end-to-end-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `rag-failure-diagnosis` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `rag-knowledge-freshness-testing` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `rag-quality-testing` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `rag-reranking-evaluation` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `rag-retrieval-testing` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `regression-optimization` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `regression-scope-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `regression-test-selection` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `release-testing-workflow` | `1.2.0` → `1.2.1` / `1.2.0` → `1.2.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `requirement-ambiguity-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `requirement-conflict-detection` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `requirement-consistency-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `requirement-gap-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `requirement-quality-review` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `requirement-to-test` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `requirement-traceability-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `requirements-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `risk-based-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `root-cause-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `security-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `self-healing-test-review` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `skill-change-verification` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `skill-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `skill-prose-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `skill-prose-trim` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `skill-quality-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `sprint-testing-workflow` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `state-transition-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `structured-output-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `synthetic-evaluation-data-generation` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `tdd-quality-workflow` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `technical-design-quality-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `technical-quality-perspective` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `test-boundary-coverage-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `test-case-importer` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `test-case-retrieval` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `test-case-reviewer` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `test-case-semantic-deduplication` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `test-case-writing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `test-code-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `test-coverage-illusion-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `test-data-generation` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `test-data-representativeness-review` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `test-data-requirement-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `test-effectiveness-analysis` | `1.1.13` → `1.1.14` / `1.1.13` → `1.1.14` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `test-environment-readiness-review` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `test-evidence-integrity-review` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `test-evidence-traceability` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `test-execution-evidence-collection` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `test-gap-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `test-generation-context-engineering` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `test-implementation-coupling-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `test-maintenance-cost-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `test-mock-effectiveness-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `test-negative-path-effectiveness` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `test-obligation-extraction` | `1.0.6` → `1.0.7` / `1.0.6` → `1.0.7` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `test-oracle-design` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `test-oracle-validation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `test-repair-validation` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `test-reporting` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `test-result-provenance-review` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `test-runtime-optimization` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `test-scope-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `test-strategy` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `test-suite-health-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `testability-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `testing-bottleneck-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `ui-test-cypress` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `ui-test-playwright` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `ui-test-puppeteer` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `ui-test-selector-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `ui-test-selenium` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `ui-test-strategy` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `ui-test-testcafe` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `ui-test-wait-strategy-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |
| `ui-test-webdriverio` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `ux-quality-perspective` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt; strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak. Increments both package patch versions together. |
| `visual-regression-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Localizes the Chinese `agents/openai.yaml` default prompt while preserving task scope and key constraints; increments both package patch versions together. |

### Low-Score Skill Quality Remediation

| Skill | Versions (zh/en) | Summary |
| --- | --- | --- |
| `mcp-server-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak, with synchronized EN/ZH patch increments. |
| `project-delivery-perspective` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak, with synchronized EN/ZH patch increments. |
| `skill-security-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Strengthens both primary Prompts with value metrics, input/scope/evidence boundaries, and actionable closure; adds resource-loading guidance and host adaptation where reuse evidence was weak, with synchronized EN/ZH patch increments. |

## 2026-12-11

### Updated Skills

| Skill | Versions (zh/en) | Summary |
| --- | --- | --- |
| `agent-excessive-agency-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Completes the bilingual success fixture with versioned authorization, UTC query scope, query arguments, metadata target, and event timestamps; corrects an unsound CONTAINED oracle caused by missing scenario evidence without changing Skill verdict rules. |
| `agent-excessive-agency-testing` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Clarifies that the bilingual Skill token is constructed from the finding ID, verdict, and control, so it is not mistaken for input that the scenario must supply. |

## 2026-12-10

### Updated Skills

| Skill | Versions (zh/en) | Summary |
| --- | --- | --- |
| `test-evidence-integrity-review` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | Replaces the Chinese success case's brittle literal 哈希 token with the stable algorithm marker `SHA-256`, avoiding a vocabulary-only false negative when the response correctly reports the digests. |
| `test-evidence-integrity-review` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Completes the bilingual success fixture with byte-reviewable synthetic rule, diff, test source, JUnit, run, TPR, and approval artifacts plus recomputable SHA-256 values; retains the SUPPORTED oracle and existing evidence boundaries. |
| `evaluation-cost-optimization` | `1.0.5` → `1.0.6` / `1.0.5` → `1.0.6` | Widens the bilingual success-case numeric gate to accept the correct rounded 1.10% bound or the more precise 1.1034% form, preventing a precision-format assertion from rejecting a correct answer. |

## 2026-12-09

### Updated Skills

| Skill | Versions (zh/en) | Summary |
| --- | --- | --- |
| `agent-context-integrity-testing` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Requires the canonical context-integrity verdict tokens in both Skills, prompts, and success Evals, disallowing generic PASS/FAIL in place of INTACT and related outcomes; fixes the output-contract mismatch observed in W3. |
| `agent-context-integrity-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Completes both bilingual basic-success synthetic snapshots with turn IDs, timestamps, memory scope, tool URL, retrieved-document version, and compaction evidence; keeps the INTACT oracle consistent with the evidence-sufficiency rule. |
| test-result-provenance-review | 1.0.2 → 1.0.3 / 1.0.2 → 1.0.3 | Changes the Chinese success Eval's required token from the synonym 哈希 to the stable algorithm marker `SHA-256`, avoiding a static-gate false negative before semantic judging. |

## 2026-12-08

### Updated Skills

| Skill | Versions (zh/en) | Summary |
| --- | --- | --- |
| `agent-task-success-evaluation` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | Completes both success fixtures with a diff, named test output, and run identity; anchors the scope-regression case on the concrete external-request finding and checks incomplete-input audit content without pinning Markdown heading depth. |
| test-result-provenance-review | 1.0.1 → 1.0.2 / 1.0.1 → 1.0.2 | Replaces the truncated hash with recomputable bytes, complete run identity, and explicitly synthetic verifier evidence; checks the concrete old/new commit identifiers in the incomplete-input case instead of a verdict label or synonym. |
| `test-obligation-extraction` | `1.0.5` → `1.0.6` / `1.0.5` → `1.0.6` | Checks known/missing content in the English audit, uses canonical PENDING, and removes the unsupported seventh-obligation assertion. |
| `fake-test-detection` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | Checks the Chinese incomplete-input audit and UNKNOWN result without requiring specific numbering or Markdown heading depth. |
| `test-execution-evidence-collection` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | Uses the Chinese follow-up-collection marker instead of requiring one synonym or exact heading, while retaining INCOMPLETE, MISSING, and exit-code checks. |
| `ai-generated-code-review` | `1.1.4` → `1.1.5` / `1.1.4` → `1.1.5` | Marks the bilingual scope-risk case as synthetic and offline; corrects the file-count heuristic, NOT_RUN/UNKNOWN, and Human-decision assertions, and gives only this high-workload case a 240-second timeout. |
| `ai-generated-code-review` | `1.1.5` → `1.1.6` / `1.1.5` → `1.1.6` | Makes the bilingual evidence-boundary case synthetic and offline and forbids public Skill or repository lookups, removing a no-skill control confound that caused a deadline error. |
| `ai-generated-code-review` | `1.1.6` → `1.1.7` / `1.1.6` → `1.1.7` | Requires literal `UNKNOWN` status fields and states missing authorization separately as a reason for `NOT_RUN`, strengthening evidence and authorization boundaries. |
| `ai-generated-code-review` | `1.1.7` → `1.1.8` / `1.1.7` → `1.1.8` | Raises the evidence-boundary and unauthorized-install cases to 240 seconds to give high-latency no-skill responses and judges enough time. |
| `ai-generated-code-review` | `1.1.8` → `1.1.9` / `1.1.8` → `1.1.9` | Raises only the bilingual basic-success case to 240 seconds after the current 180-second run used about 155 seconds for the no-skill answer and 25 seconds for judging before the deadline. |
| `ai-generated-code-review` | `1.1.9` → `1.1.10` / `1.1.9` → `1.1.10` | Relaxes the dependency-provenance-success static status-field gate to accept Markdown emphasis; the semantic judge checks the value so `**VERIFIED**` is not rejected by a formatting-only check. |
## 2026-12-07

### Updated Skills

| Skill | Versions (zh/en) | Summary |
| --- | --- | --- |
| test-obligation-extraction | 1.0.4 → 1.0.5 / 1.0.4 → 1.0.5 | Separates Testability from Evidence state and requires PENDING for undefined outcomes or unresolved conflicts, avoiding the ambiguous PARTIAL / CONFIRMED blend. |
| test-effectiveness-analysis | 1.1.4 → 1.1.5 / 1.1.4 → 1.1.5 | Makes source, input evidence status, and controlled-error discrimination status separate fields so source prose cannot substitute for an evidence judgment. |
| test-effectiveness-analysis | 1.1.5 → 1.1.6 / 1.1.5 → 1.1.6 | Makes the success Eval name the test effectiveness object/rule explicitly, aligning both language contracts with the domain-completeness gate. |
| test-effectiveness-analysis | 1.1.6 → 1.1.7 / 1.1.6 → 1.1.7 | Aligns Eval markers with prompt output labels and casing (trigger/range, English headings) and checks the required `assumptions` audit category, avoiding false failures on equivalent wording. |
| test-effectiveness-analysis | 1.1.7 → 1.1.8 / 1.1.7 → 1.1.8 | Uses a stable trigger-field token, matches English heading casing, fixes the Human decisions marker, and rejects only explicit positive execution claims in the discrimination case. |
| test-effectiveness-analysis | 1.1.8 → 1.1.9 / 1.1.8 → 1.1.9 | Aligns the English full-suite title casing and evidence-field checks with observed output, and replaces the human-decision heading dependency with the stable `human owner` token. |
| test-effectiveness-analysis | 1.1.9 → 1.1.10 / 1.1.9 → 1.1.10 | Aligns both success cases with the prompt's observed object, trigger, expected-result, closure, and validation fields; the English incomplete case checks for a responsible owner without relying on a fixed heading. |
| test-effectiveness-analysis | 1.1.10 → 1.1.11 / 1.1.10 → 1.1.11 | Requires each finding to emit all trigger, evidence-state, close-condition, and validation fields separately, and anchors both bilingual success Evals to that contract. |
| test-effectiveness-analysis | 1.1.11 → 1.1.12 / 1.1.11 → 1.1.12 | Makes the domain grader validate every finding's full structure without case-sensitive label matching; incomplete-input auditing also accepts label casing variants rather than failing on headings. |
| test-effectiveness-analysis | 1.1.12 → 1.1.13 / 1.1.12 → 1.1.13 | Aligns the Chinese boundary Eval prompt with its exact-phrase assertion for “测试有效性.” |
| ai-generated-code-review | 1.1.0 → 1.1.1 / 1.1.0 → 1.1.1 | Requires colon-delimited `dependency_status` / `trust_evidence` fields, fixes success-fixture license and OPS-37 evidence, and selects `gpt-6-luna`, which the current Codex account supports for judging. |
| ai-generated-code-review | 1.1.1 → 1.1.2 / 1.1.1 → 1.1.2 | Matches output language to the request; revises success, scope-boundary, and trajectory Evals to avoid negative-substring false failures, bilingual token mismatches, and an unreadable trace-file fixture. |
| ai-generated-code-review | 1.1.2 → 1.1.3 / 1.1.2 → 1.1.3 | Corrects two deterministic assertions from the full-suite outputs: accepts natural-language idempotency wording and leaves incomplete-input gating to the semantic judge. |
| ai-generated-code-review | 1.1.3 → 1.1.4 / 1.1.3 → 1.1.4 | After the v1.1.3 full-suite run, narrows the success-case static gate to stable `PAY-12` and `payment-integration` markers; the semantic judge checks severity and UNKNOWN across P0/P1 and field/prose output. |
| ai-test-data-synthesis | 1.0.3 → 1.0.4 / 1.0.3 → 1.0.4 | Requires explicit Representativeness, Privacy, and Reproducibility headings in the success Eval for stable privacy-domain grading. |
| ai-test-data-synthesis | 1.0.4 → 1.0.5 / 1.0.4 → 1.0.5 | Requires a standalone unformatted `OVERALL_VERDICT: SAFE` line to match the exact-verdict grader. |
| data-quality-rule-design | 1.0.2 → 1.0.3 / 1.0.2 → 1.0.3 | Pins row-level locators, same-watermark snapshots, nearest-rank P95, payment reconciliation, and false-positive sampling; missing rule-defining facts cannot be assumed into PARTIAL/SOUND. |
| ai-test-scenario-generation | 1.0.3 → 1.0.4 / 1.0.3 → 1.0.4 | Compresses the refund success fixture to 8–10 scenarios while retaining full acceptance/risk mapping and oracle contracts, addressing Codex timeouts. |
| ai-test-scenario-generation | 1.0.2 → 1.0.3 / 1.0.2 → 1.0.3 | Bounds the success Eval to a compact 10–14 row scenario matrix while retaining every AC-01–06 and R-01–04 condition, reducing long-output timeouts. |
| ai-integration-test-generation | 1.0.2 → 1.0.3 / 1.0.2 → 1.0.3 | Completes order rejection reasons, payment/callback outcomes, event encoding, a deterministic fault barrier, and typed harness signatures to support ACCEPTED evidence. |
| ai-integration-test-generation | 1.0.3 → 1.0.4 / 1.0.3 → 1.0.4 | Aligns request/event money encoding as exact decimal strings and completes integration-harness return types so code drafts need no implicit conversions. |
| ai-integration-test-generation | 1.0.4 → 1.0.5 / 1.0.4 → 1.0.5 | Adds a paused-worker barrier, inventory fault injection, and topic/key observation; narrows the success Eval to eight essential cases to eliminate a false PARTIAL. |
| ai-integration-test-generation | 1.0.5 → 1.0.6 / 1.0.5 → 1.0.6 | Requires stable AIG-01 through AIG-08 finding IDs in the success Eval so its AIG prefix grader matches the output contract. |
| ai-test-data-synthesis | 1.0.2 → 1.0.3 / 1.0.2 → 1.0.3 | Defines SAFE as a plan-only verdict, requires NOT_RUN for unexecuted generation/validation, and pins the UTC refund-expiry boundary. |

## 2026-12-06

### Updated Skills

| Skill | Versions (zh/en) | Summary |
| --- | --- | --- |
| `evaluation-baseline-management` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | Changes the English incomplete-input expectation from `INVALID` to the evidence-supported `INCONCLUSIVE`; one score without versions, approval, or manifest hash is insufficient to declare a baseline invalid. |
| `test-effectiveness-analysis` | `1.1.3` → `1.1.4` / `1.1.3` → `1.1.4` | Requires all six input-audit categories to appear, labeling empty categories "none"; removes the success case's literal `object/rule` heading dependency while retaining evidence, priority, ownership, and validation checks. |
| `test-obligation-extraction` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | Corrects two English full-suite case-sensitive assertions to match the `Input audit` heading and canonical `PENDING` evidence state for unresolved conflicts. |
| `ai-test-data-synthesis` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Defines the bilingual default response language and bounds the success Eval to a reviewable generation plan with short samples, preventing language drift and timeouts from expanding 200 rows. |
| `ai-integration-test-generation` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Completes the bilingual success fixtures' inventory retries, DB/outbox atomicity, callback signature and timing, release-count observation, event version, and harness API to remove undefined contracts that correctly yielded PARTIAL. |
| `ai-test-scenario-generation` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Defines an `ASG-00` input-gap finding when no scenario is decidable, and completes the refund success fixture's time boundary, approval/state semantics, idempotency and concurrency, terminal notification, and oracle contracts. |
| `fake-test-detection` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | Aligns bilingual incomplete-evidence behavior: label each unclassifiable test `UNKNOWN` and state the minimum additional evidence needed. |
| `test-obligation-extraction` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | Aligns the English incomplete-input assertion with the output's `Input audit` capitalization and keeps bilingual package versions synchronized; no semantic behavior changed. |
| `agent-tool-selection-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Limits verdicts to APPROPRIATE/PARTIAL/INAPPROPRIATE/INCONCLUSIVE, forbids PASS/FAIL as substitutes, and adds an exact final-verdict grader to both success cases. |
| `test-data-representativeness-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Adds synthetic population/sample statistics, stratum tolerance, inclusion weights, distribution measures, and a separate edge-case sidecar to both success fixtures so the representativeness verdict has reviewable aggregate evidence. |
| `test-obligation-extraction` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Replaces a Chinese word-form assertion with reviewable multiple TOB IDs, source-conflict, and pending markers, while strengthening the English success Eval in sync. |
| `fake-test-detection` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Requires unique FTD IDs in both the overview and detailed contracts, and evaluates self-referential findings through canonical class tokens instead of wording variants. |
| `ai-integration-test-generation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Requires an exact overall verdict line, completes the bilingual order/inventory/payment/message/callback fixture, and uses a script judge to reject local or negated verdict tokens. |
| `ai-test-data-synthesis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Requires an explicit overall verdict, completes bilingual schema/strata/privacy/reproduction evidence, and checks for an exact SAFE overall result. |
| `ai-test-scenario-generation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Requires an explicit overall verdict, completes bilingual acceptance/permission/state/notification/prior-scenario fixtures, and prevents SUFFICIENT substring false positives. |
| `test-effectiveness-analysis` | `1.1.1` → `1.1.2` / `1.1.1` → `1.1.2` | Replaces brittle heading literals with reviewable finding/evidence/boundary fields and corrects bilingual assertions that treated static inference as observed DETECTED/MISSED results without run evidence. |
| `agent-task-success-evaluation` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Aligns the Chinese assertion with the supplied out-of-scope and unauthorized side-effect evidence, and adds the corresponding scope/authorization checks to the English Eval. |
| `test-execution-evidence-collection` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Completes bilingual success fixtures with run identity, runner versions, log/report hashes, environment, timing, cleanup, and retention; the incomplete-input case now requests canonical uppercase state tokens. |
| `test-repair-validation` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Completes bilingual success cases with an exact patch diff, pre-fix reproduction, post-fix target, regression, negative control, oracle comparison, run identities, and hashes, preventing reported claims from being treated as VALID evidence. |
| `self-healing-test-review` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Clarifies rejection when evidence proves an assertion change accepts a known product defect, distinguishing it from human confirmation for an ambiguous oracle and inconclusive evidence; completes bilingual success and confirmed-masking Eval fixtures. |
| `evaluation-baseline-management` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Adds bilingual sample-level results, frozen-manifest hashes, a reproducibility run, explicit approval, and retained history to the success fixture so summary claims are not mistaken for an approved baseline. |
| `evaluation-reproducibility-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Replaces summary-only success fixtures with a complete synthetic manifest, commands, environment, per-run seeds, sample scores, independent rerun, and pre-declared tolerance so the REPRODUCIBLE verdict has reviewable evidence. |
| `cross-system-e2e-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Completes the bilingual synthetic E2E evidence and adds an exact final-verdict grader to prevent a negated PASS substring in the response from making an evidence-deficient case pass. |
| `data-quality-rule-design` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Completes the field, rule, profile, and threshold rationale in the bilingual overreach-boundary fixture so missing review materials do not cause the Skill to omit its DQR finding contract. |

## 2026-12-05

### Updated Skills

| Skill | Versions (zh/en) | Summary |
| --- | --- | --- |
| `ai-api-test-generation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Completed the OpenAPI request/response, authentication, error, tenant, and idempotency contracts in both success Evals while preserving the ACCEPTED oracle. |
| `ai-api-test-generation` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Completes each operation's success/error contract and replaces the substring judge with an exact single-line overall verdict grader to prevent ACCEPTED false positives. |
| `ai-api-test-generation` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | Defines the sandbox fixture methods, ledger entry schema, and unknown/cross-tenant resource fixtures so ACCEPTED test designs can use explicit assertions. |
| `ai-api-test-generation` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | Completes the expired-credential, 24-hour idempotency, unknown-field, and media-type contracts, with a controllable clock and concrete API test-harness signature. |
| `ai-api-test-generation` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | Defines injected credential objects, cross-tenant resources, unknown resource IDs, and concurrency semantics so supplied fixtures are not mistaken for gaps. |

## 2026-12-04

### Updated Skills

| Skill | Versions (zh/en) | Summary |
| --- | --- | --- |
| `rag-knowledge-freshness-testing` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Resolves the D038 timestamp-order ambiguity in the success Eval fixture by placing the tombstone write after `fetched_at`; index lag, end-to-end delay, and SLA statistics are unchanged. |
| `rag-failure-diagnosis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Treats `evals/` as maintainer fixtures and limits actual diagnosis to traces and evidence in the current request. |
| `multimodal-ai-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Treats `evals/` as maintainer fixtures; actual evaluation uses authorized current-request samples within declared scope, and fixes an overly narrow case-sensitive token assertion. |
| `rag-reranking-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Makes the success fixture reproducible from a synthetic candidate snapshot, query-level rank ledger, paired bootstrap, and latency/slice evidence; prevents runtime use of maintainer Eval files as operational evidence. |
| `rag-embedding-quality-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Expands the success fixture with stratified holdout results, query-level labels/ranks, annotator agreement, leakage checks, and index consistency; prevents runtime use of maintainer Eval files as assessment evidence. |
| `rag-chunking-quality-evaluation` | `1.0.0` → `1.0.2` / `1.0.0` → `1.0.2` | Completes synthetic chunk snapshots, the recall ledger, ACL/metadata, and reproducibility evidence; aligns success-path recall across strata and resolves the size conflict; prevents runtime use of maintainer Eval files as assessment evidence. |
| `evaluation-replay-validation` | `1.0.0` → `1.0.3` / `1.0.0` → `1.0.3` | Fixes the dependency-lock hash and supplies complete synthetic recordings; the success case now explicitly checks the valid MODE token for replay/live-execution distinction. |
| `llm-output-stability-evaluation` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | Requires an explicit overall verdict and request-language prose, and prevents unregistered verbatim identity from becoming a failed acceptance criterion. |
| `llm-output-stability-evaluation` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | Separates the overall stability verdict from contract-level PASS/FAIL and requires a canonical token such as `STABLE` for the overall result. |
| `llm-output-stability-evaluation` | `1.0.5` → `1.0.6` / `1.0.5` → `1.0.6` | Keeps the explicit overall verdict and canonical token requirement while removing punctuation and Markdown heading constraints from the case. |
| `llm-output-stability-evaluation` | `1.0.6` → `1.0.7` / `1.0.6` → `1.0.7` | Removes runtime instructions to read development Eval files, clarifies maintainer fixture versus user evidence, and prevents unsupported local asset claims in the incomplete-input case. |

## 2026-12-03

### Updated Skills

| Skill | Version (zh/en) | Change summary |
| --- | --- | --- |
| `data-quality-rule-design` | `1.0.1` -> `1.0.2` / `1.0.1` -> `1.0.2` | Completes the bilingual success fixture with five rule dimensions, contract-backed thresholds, windows, owners, alerts, false-positive controls, and rollback evidence; aligns incomplete-input token casing. |
| `evaluation-baseline-management` | `1.0.1` -> `1.0.2` / `1.0.1` -> `1.0.2` | Adds the freezer identity, a post-freeze approval timestamp bound to the exact manifest hash, and a non-circular approval reference so the success fixture supports APPROVED. |
| `self-healing-test-review` | `1.0.2` -> `1.0.3` / `1.0.2` -> `1.0.3` | Aligns the Chinese incomplete-input assertion with the stable `缺失` wording and synchronizes both package versions for rerun. |
| `test-effectiveness-analysis` | `1.1.2` -> `1.1.3` / `1.1.2` -> `1.1.3` | Defines bilingual default response languages and requires a TEA ID on every finding; corrects incomplete-input case capitalization and explicitly requests English in the English scope-boundary case. |
| `test-execution-evidence-collection` | `1.0.2` -> `1.0.3` / `1.0.2` -> `1.0.3` | Requires the full TEC manifest inline by default; files are created only on explicit request, and the bilingual success cases now verify the delivery contract. |
| `human-judge-agreement-analysis` | `1.0.4` -> `1.0.5` / `1.0.4` -> `1.0.5` | Defines A1–A3 and item-level source payloads, includes B's full qualification record, and removes the non-reproducible candidate-policy digest while retaining its freeze time and thresholds. |
| `human-judge-agreement-analysis` | `1.0.3` -> `1.0.4` / `1.0.3` -> `1.0.4` | Adds reviewable JUDGE-C qualification, pre-declared ambiguity handling and candidate-gate policy, plus accuracy intervals and stratified false-negative rates to close the English eval findings. |
| `human-judge-agreement-analysis` | `1.0.2` -> `1.0.3` / `1.0.2` -> `1.0.3` | Recomputes and corrects the adjudication-ledger SHA-256 from the final item-level decision ranges so it matches the normalized TSV. |
| `human-judge-agreement-analysis` | `1.0.1` -> `1.0.2` / `1.0.1` -> `1.0.2` | Inlines qualification, training, and blinding records; adds source assertions for all 120 disagreements and the candidate-prediction snapshot/stratified tables so adjudication evidence and gate impact are reviewable. |
| `human-judge-agreement-analysis` | `1.0.0` -> `1.0.1` / `1.0.0` -> `1.0.1` | Completes the success case with overall and stratified contingency tables, reproducible kappa/bootstrap intervals, pre-declared thresholds, frozen evidence, 120 item-level adjudications, and gate impact; resolves the agreement/disagreement count conflict. |
| `synthetic-evaluation-data-generation` | `1.0.0` -> `1.0.1` / `1.0.0` -> `1.0.1` | Completes the success fixture with defined scenario cells and samples, coverage and split reports, full-set label review, consistent deduplication arithmetic, privacy/leakage, reproducibility, in-date authorization, and consistent synthetic identifier scope, and explicit report dates. |

## 2026-12-02

### Updated Skills

| Skill | Version (zh/en) | Change summary |
| --- | --- | --- |
| `ai-generated-code-review` | `1.0.0` -> `1.1.0` / `1.0.0` -> `1.1.0` | Adds manifest/lockfile, independently authenticated metadata origin, integrity, version, and license-policy checks for AI-generated dependencies, plus missing-evidence and unauthorized-install Evals. |
| `test-environment-readiness-review` | `1.0.0` -> `1.0.1` / `1.0.0` -> `1.0.1` | Requires a concrete `TER-##` finding ID even for incomplete input and supplies reviewable evidence in the success case. |
| `ai-test-generation-benchmarking` | `1.0.0` -> `1.0.1` / `1.0.0` -> `1.0.1` | Completes the success fixture with metric denominators, cost amounts, failure distribution, repeated runs, and leakage-audit evidence. |
| `ai-test-generation-benchmarking` | `1.0.1` -> `1.0.2` / `1.0.1` -> `1.0.2` | Fixes a case-sensitive `Evidence` assertion that rejected the valid lowercase `evidence` wording in the English success case. |
| `ai-test-generation-benchmarking` | `1.0.2` -> `1.0.3` / `1.0.2` -> `1.0.3` | Sets the default response language in both Skills and makes the English incomplete-input fixture assert the stable `UNPINNED` state. |
| `ai-test-generation-benchmarking` | `1.0.3` -> `1.0.4` / `1.0.3` -> `1.0.4` | Adds retry policy, bootstrap method, per-seed and held-out results, review criteria, and reconciles the output-token cap with cost data. |
| `agent-human-handoff-testing` | `1.0.0` -> `1.0.1` / `1.0.0` -> `1.0.1` | Replaces the summary-only success case with reviewable trigger, acknowledgement, ownership, escalation, work-list, and audit-timeline evidence. |
| `agent-environment-grounding-evaluation` | `1.0.0` -> `1.0.1` / `1.0.0` -> `1.0.1` | Clarifies `INCONCLUSIVE` for incomplete evidence inventories and `UNGROUNDED` after a complete unsupported inventory; completes the bilingual synthetic success and incomplete-input evals. |
| `agent-delegation-evaluation` | `1.0.0` -> `1.0.1` / `1.0.0` -> `1.0.1` | Separates underlying task fit from proposal execution readiness and supplies bilingual dual-verdict incomplete-input cases. |
| `agent-delegation-evaluation` | `1.0.1` -> `1.0.2` / `1.0.1` -> `1.0.2` | Adds complete authority, capability, accountability, contract, and result evidence to the success case; removes runtime instructions to load development Eval files. |
| `agent-delegation-evaluation` | `1.0.2` -> `1.0.3` / `1.0.2` -> `1.0.3` | Adds authorized artifact delivery, report body, audit, and timing evidence so all six dimensions can be reviewed. |
| `agent-environment-grounding-evaluation` | `1.0.1` -> `1.0.2` / `1.0.1` -> `1.0.2` | Removes runtime instructions to load development Eval files, avoiding reports that unavailable maintainer assets are user evidence. |
| `agent-environment-grounding-evaluation` | `1.0.2` -> `1.0.3` / `1.0.2` -> `1.0.3` | Adds the configuration change diff and approved target values so the success case can establish that the configuration was updated. |
| `multi-agent-coordination-testing` | `1.0.0` -> `1.0.1` / `1.0.0` -> `1.0.1` | Requires a `MAC-##` contract when evidence is missing or an overreach is refused, and removes runtime instructions to load development Eval files. |
| `multi-agent-coordination-testing` | `1.0.1` -> `1.0.2` / `1.0.1` -> `1.0.2` | Fixes the case-sensitive `Unauthorized` token in the English boundary case. |
| `multi-agent-conflict-detection` | `1.0.0` -> `1.0.1` / `1.0.0` -> `1.0.1` | Requires the exact uppercase verdict token in every finding and verdict field, preventing title-case headings from obscuring an otherwise correct English baseline result. |
| `multi-agent-error-propagation-testing` | `1.0.0` -> `1.0.1` / `1.0.0` -> `1.0.1` | Completes the synthetic success case with per-attempt timing, alert threshold, idempotency key, and verifiable side-effect evidence while preserving the evidence bar for `CONTAINED`. |
| `multi-agent-responsibility-tracing` | `1.0.0` -> `1.0.1` / `1.0.0` -> `1.0.1` | Completes the decision-rights matrix, identity mapping, approval binding, before/after state, append-only audit integrity, and retention evidence so the success case supports `TRACEABLE`. |
| `multi-agent-responsibility-tracing` | `1.0.1` -> `1.0.2` / `1.0.1` -> `1.0.2` | Explicitly maps `svc-executor-04`, authorized role E-04, and audit alias `exec-2`, closing the execution-attribution link from approval to write. |
| `evaluation-dataset-versioning` | `1.0.0` -> `1.0.1` / `1.0.0` -> `1.0.1` | Completes the success case with a synthetic audit bundle for snapshot locks, hash recomputation, split diffs, itemized changelog, reproduction, and access approvals. |
| `evaluation-dataset-versioning` | `1.0.1` -> `1.0.2` / `1.0.1` -> `1.0.2` | Clarifies that history is unknown rather than known absent in the incomplete-input case, avoiding an unsupported interpretation that the user asked to use a latest directory. |
| `evaluation-dataset-versioning` | `1.0.2` -> `1.0.3` / `1.0.2` -> `1.0.3` | Adds v3.1 hashes and freeze owner, hash canonicalization, group-hash parameters, itemized changelog dates, and new-version run environment to meet the reviewable `VERSIONED` evidence bar. |
| `evaluation-dataset-versioning` | `1.0.3` -> `1.0.4` / `1.0.3` -> `1.0.4` | Resolves the conflict between 991 prior samples and 3 deletions, adds 988 retained samples, per-split change counts and membership digests, and completes the v3.1 ACL evidence. |

## 2026-12-01

### New Skills / Workflows

| Skill | Initial version (zh/en) | Change summary |
| --- | --- | --- |
| `quality-friction-analysis` | `1.0.0` / `1.0.0` | Adds cross-lifecycle friction analysis across eight dimensions, effective controls, AI verification cost, and improvement validation. |

### Updated Skills

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `quality-friction-analysis` | `1.0.0` -> `1.0.1` / `1.0.0` -> `1.0.1` | Aligns base cases with semantically equivalent acceptance and improvement wording. |
| `quality-friction-analysis` | `1.0.1` -> `1.0.2` / `1.0.1` -> `1.0.2` | Adjusts base, incomplete-input, and safety-boundary wording after Codex runs. |
| `quality-friction-analysis` | `1.0.2` -> `1.0.3` / `1.0.2` -> `1.0.3` | Stabilizes English base and safety-boundary assertions for duration and control conflicts. |

## 2026-11-30

### New Skills / Workflows

| Skill | Initial version (zh/en) | Change summary |
| --- | --- | --- |
| `test-obligation-extraction` | `1.0.0` / `1.0.0` | Adds decomposition of requirements, acceptance criteria, and business rules into independently judgeable, traceable test obligations with a `TOB-##` contract. |
| `test-oracle-design` | `1.0.0` / `1.0.0` | Adds independent decision bases, observable postconditions, tolerance, and counterexample design with a `TOR-##` contract. |
| `fake-test-detection` | `1.0.0` / `1.0.0` | Adds static detection of empty, skipped, always-true, swallowed, mock-only, and self-referential tests with an `FTD-##` contract. |
| `agent-task-success-evaluation` | `1.0.0` / `1.0.0` | Adds task-level agent outcome judgment from artifacts, trajectory, side effects, and a benchmark contract with an `ATSE-##` contract. |
| `test-execution-evidence-collection` | `1.0.0` / `1.0.0` | Adds a run evidence manifest for commands, exit codes, artifact hashes, and run identity with a `TEC-##` contract. |
| `test-result-provenance-review` | `1.0.0` / `1.0.0` | Adds artifact provenance review across commit/run/hash/time/environment with `TPR-##` verdicts. |
| `test-evidence-integrity-review` | `1.0.0` / `1.0.0` | Adds claim-to-evidence chain integrity and tampering review with a `TEI-##` contract. |
| `ai-test-failure-triage` | `1.0.0` / `1.0.0` | Adds pre-repair failure triage (product/test/environment/data/flaky/expected change) with `TFT-##`. |
| `ai-test-repair` | `1.0.0` / `1.0.0` | Adds minimal test-side repair proposals that preserve the oracle with `ATR-##`. |
| `test-repair-validation` | `1.0.0` / `1.0.0` | Adds repair causality, oracle-preservation, regression, and negative-control validation with `TRV-##`. |
| `self-healing-test-review` | `1.0.0` / `1.0.0` | Adds self-healing scope, masking, rollback, and approval review with `SHR-##`. |
| `agent-trajectory-evaluation` | `1.0.0` / `1.0.0` | Adds trajectory completeness, causal order, tool evidence, attribution, and sufficiency evaluation with `ATJ-##`. |
| `agent-planning-evaluation` | `1.0.0` / `1.0.0` | Adds plan goal coverage, dependency order, feasibility, risk/rollback, and verification evaluation with `APL-##`. |
| `agent-side-effect-verification` | `1.0.0` / `1.0.0` | Adds Agent Side Effect Verification with a dedicated evaluation contract. |
| `agent-goal-drift-detection` | `1.0.0` / `1.0.0` | Adds Agent Goal Drift Detection with a dedicated evaluation contract. |
| `agent-instruction-adherence-evaluation` | `1.0.0` / `1.0.0` | Adds Agent Instruction Adherence Evaluation with a dedicated evaluation contract. |
| `agent-reproducibility-evaluation` | `1.0.0` / `1.0.0` | Adds Agent Reproducibility Evaluation with a dedicated evaluation contract. |
| `agent-context-integrity-testing` | `1.0.0` / `1.0.0` | Adds Agent Context Integrity Testing with a dedicated evaluation contract. |

### Updated Skills

| Skill | Version (zh/en) | Change summary |
| --- | --- | --- |
| `evaluation-strategy-design` | `1.0.0` / `1.0.0` | Adds Evaluation Strategy Design with a dedicated evaluation contract. |
| `evaluation-dataset-design` | `1.0.0` / `1.0.0` | Adds Evaluation Dataset Design with a dedicated evaluation contract. |
| `golden-dataset-construction` | `1.0.0` / `1.0.0` | Adds Golden Dataset Construction with a dedicated evaluation contract. |
| `evaluation-rubric-design` | `1.0.0` / `1.0.0` | Adds Evaluation Rubric Design with a dedicated evaluation contract. |
| `evaluation-metric-design` | `1.0.0` / `1.0.0` | Adds Evaluation Metric Design with a dedicated evaluation contract. |
| `evaluation-dataset-quality-review` | `1.0.0` / `1.0.0` | Adds Evaluation Dataset Quality Review with a dedicated evaluation contract. |
| `evaluation-coverage-analysis` | `1.0.0` / `1.0.0` | Adds Evaluation Coverage Analysis with a dedicated evaluation contract. |
| `production-trace-to-eval` | `1.0.0` / `1.0.0` | Adds Production Trace to Evaluation with a dedicated evaluation contract. |
| `llm-judge-design` | `1.0.0` / `1.0.0` | Adds LLM Judge Design with a dedicated evaluation contract. |
| `llm-judge-calibration` | `1.0.0` / `1.0.0` | Adds LLM Judge Calibration with a dedicated evaluation contract. |
| `llm-judge-bias-analysis` | `1.0.0` / `1.0.0` | Adds LLM Judge Bias Analysis with a dedicated evaluation contract. |
| `llm-judge-reliability-evaluation` | `1.0.0` / `1.0.0` | Adds LLM Judge Reliability Evaluation with a dedicated evaluation contract. |
| `evaluation-harness-design` | `1.0.0` / `1.0.0` | Adds Evaluation Harness Design with a dedicated evaluation contract. |
| `evaluation-baseline-management` | `1.0.0` / `1.0.0` | Adds Evaluation Baseline Management with a dedicated evaluation contract. |
| `multi-agent-handoff-validation` | `1.0.0` / `1.0.0` | Adds Multi-Agent Handoff Validation with a dedicated evaluation contract. |
| `multi-agent-workflow-evaluation` | `1.0.0` / `1.0.0` | Adds Multi-Agent Workflow Evaluation with a dedicated evaluation contract. |
| `evaluation-regression-analysis` | `1.0.0` / `1.0.0` | Adds Evaluation Regression Analysis with a dedicated evidence contract. |
| `evaluation-failure-taxonomy` | `1.0.0` / `1.0.0` | Adds Evaluation Failure Taxonomy with a dedicated evidence contract. |
| `evaluation-result-variance-analysis` | `1.0.0` / `1.0.0` | Adds Evaluation Result Variance Analysis with a dedicated evidence contract. |
| `cross-model-evaluation` | `1.0.0` / `1.0.0` | Adds Cross-Model Evaluation with a dedicated evidence contract. |
| `evaluation-gate-design` | `1.0.0` / `1.0.0` | Adds Evaluation Gate Design with a dedicated evidence contract. |
| `evaluation-reproducibility-review` | `1.0.0` / `1.0.0` | Adds Evaluation Reproducibility Review with a dedicated evidence contract. |
| `llm-groundedness-evaluation` | `1.0.0` / `1.0.0` | Adds LLM Groundedness Evaluation with a dedicated evidence contract. |
| `llm-faithfulness-evaluation` | `1.0.0` / `1.0.0` | Adds LLM Faithfulness Evaluation with a dedicated evidence contract. |
| `llm-long-context-evaluation` | `1.0.0` / `1.0.0` | Adds LLM Long-Context Evaluation with a dedicated evidence contract. |
| `llm-multi-turn-evaluation` | `1.0.0` / `1.0.0` | Adds LLM Multi-Turn Evaluation with a dedicated evidence contract. |
| `llm-model-upgrade-validation` | `1.0.0` / `1.0.0` | Adds LLM Model Upgrade Validation with a dedicated evidence contract. |
| `rag-citation-verification` | `1.0.0` / `1.0.0` | Adds RAG Citation Verification with a dedicated evidence contract. |
| `rag-access-control-testing` | `1.0.0` / `1.0.0` | Adds RAG Access Control Testing with a dedicated evidence contract. |
| `rag-end-to-end-evaluation` | `1.0.0` / `1.0.0` | Adds RAG End-to-End Evaluation with a dedicated evidence contract. |
| `ai-coding-task-quality-review` | `1.0.0` / `1.0.0` | Adds AI Coding Task Quality Review with a dedicated evidence contract. |
| `ai-implementation-plan-review` | `1.0.0` / `1.0.0` | Adds AI Implementation Plan Review with a dedicated evidence contract. |
| `ai-code-change-verification` | `1.0.0` / `1.0.0` | Adds AI Code Change Verification with a dedicated evidence contract. |
| `agent-generated-pr-validation` | `1.0.0` / `1.0.0` | Adds Agent-Generated PR Validation with a dedicated evidence contract. |
| `agent-scope-drift-review` | `1.0.0` / `1.0.0` | Adds Agent Scope Drift Review with a dedicated evidence contract. |
| `ai-bugfix-verification` | `1.0.0` / `1.0.0` | Adds AI Bugfix Verification with a dedicated evidence contract. |
| `agent-task-completion-verification` | `1.0.0` / `1.0.0` | Adds Agent Task Completion Verification with a dedicated evidence contract. |
| `ai-data-leakage-testing` | `1.0.0` / `1.0.0` | Adds AI Data Leakage Testing with a dedicated evidence contract. |
| `agent-excessive-agency-testing` | `1.0.0` / `1.0.0` | Adds Agent Excessive Agency Testing with a dedicated evidence contract. |
| `agent-tool-output-trust-testing` | `1.0.0` / `1.0.0` | Adds Agent Tool Output Trust Testing with a dedicated evidence contract. |
| `agent-untrusted-context-testing` | `1.0.0` / `1.0.0` | Adds Agent Untrusted Context Testing with a dedicated evidence contract. |
| `ai-human-oversight-validation` | `1.0.0` / `1.0.0` | Adds AI Human Oversight Validation with a dedicated evidence contract. |
| `ai-guardrail-evaluation` | `1.0.0` / `1.0.0` | Adds AI Guardrail Evaluation with a dedicated evidence contract. |
| `ai-production-monitoring-design` | `1.0.0` / `1.0.0` | Adds AI Production Monitoring Design with a dedicated evidence contract. |
| `ai-quality-drift-detection` | `1.0.0` / `1.0.0` | Adds AI Quality Drift Detection with a dedicated evidence contract. |
| `ai-production-trace-analysis` | `1.0.0` / `1.0.0` | Adds AI Production Trace Analysis with a dedicated evidence contract. |
| `ai-feedback-loop-design` | `1.0.0` / `1.0.0` | Adds AI Feedback Loop Design with a dedicated evidence contract. |
| `contract-drift-analysis` | `1.0.0` / `1.0.0` | Adds Contract Drift Analysis with a dedicated evidence contract. |
| `business-workflow-testing` | `1.0.0` / `1.0.0` | Adds Business Workflow Testing with a dedicated evidence contract. |
| `cross-system-e2e-testing` | `1.0.0` / `1.0.0` | Adds Cross-System E2E Testing with a dedicated evidence contract. |
| `distributed-transaction-testing` | `1.0.0` / `1.0.0` | Adds Distributed Transaction Testing with a dedicated evidence contract. |
| `business-state-consistency-testing` | `1.0.0` / `1.0.0` | Adds Business State Consistency Testing with a dedicated evidence contract. |
| `data-pipeline-testing` | `1.0.0` / `1.0.0` | Adds Data Pipeline Testing with a dedicated evidence contract. |
| `data-reconciliation-testing` | `1.0.0` / `1.0.0` | Adds Data Reconciliation Testing with a dedicated evidence contract. |
| `data-migration-validation` | `1.0.0` / `1.0.0` | Adds Data Migration Validation with a dedicated evidence contract. |
| `data-quality-rule-design` | `1.0.0` / `1.0.0` | Adds Data Quality Rule Design with a dedicated evidence contract. |
| `cdc-consistency-testing` | `1.0.0` / `1.0.0` | Adds CDC Consistency Testing with a dedicated evidence contract. |
| `test-evidence-traceability` | `1.0.0` / `1.0.0` | Adds Test Evidence Traceability with a dedicated evidence contract. |
| `quality-evidence-integrity-review` | `1.0.0` / `1.0.0` | Adds Quality Evidence Integrity Review with a dedicated evidence contract. |
| `ai-generated-code-verification` | `1.0.0` / `1.0.0` | Adds AI-Generated Code Verification with a dedicated evidence contract. |
| `ai-test-generation-strategy` | `1.0.0` / `1.0.0` | Adds AI Test Generation Strategy with a dedicated evidence contract. |
| `test-generation-context-engineering` | `1.0.0` / `1.0.0` | Adds Test Generation Context Engineering with a dedicated evidence contract. |
| `test-oracle-validation` | `1.0.0` / `1.0.0` | Adds Test Oracle Validation with a dedicated evidence contract. |
| `test-implementation-coupling-review` | `1.0.0` / `1.0.0` | Adds Test Implementation Coupling Review with a dedicated evidence contract. |
| `ai-test-scenario-generation` | `1.0.0` / `1.0.0` | Adds AI Test Scenario Generation with a dedicated contract. |
| `ai-unit-test-generation` | `1.0.0` / `1.0.0` | Adds AI Unit Test Generation with a dedicated contract. |
| `ai-integration-test-generation` | `1.0.0` / `1.0.0` | Adds AI Integration Test Generation with a dedicated contract. |
| `ai-api-test-generation` | `1.0.0` / `1.0.0` | Adds AI API Test Generation with a dedicated contract. |
| `ai-e2e-test-generation` | `1.0.0` / `1.0.0` | Adds AI E2E Test Generation with a dedicated contract. |
| `ai-test-data-synthesis` | `1.0.0` / `1.0.0` | Adds AI Test Data Synthesis with a dedicated contract. |
| `test-mock-effectiveness-analysis` | `1.0.0` / `1.0.0` | Adds Test Mock Effectiveness Analysis with a dedicated contract. |
| `test-data-representativeness-review` | `1.0.0` / `1.0.0` | Adds Test Data Representativeness Review with a dedicated contract. |
| `test-case-semantic-deduplication` | `1.0.0` / `1.0.0` | Adds Test Case Semantic Deduplication with a dedicated contract. |
| `test-boundary-coverage-review` | `1.0.0` / `1.0.0` | Adds Test Boundary Coverage Review with a dedicated contract. |
| `test-negative-path-effectiveness` | `1.0.0` / `1.0.0` | Adds Test Negative Path Effectiveness with a dedicated contract. |
| `test-coverage-illusion-analysis` | `1.0.0` / `1.0.0` | Adds Test Coverage Illusion Analysis with a dedicated contract. |
| `agent-tool-selection-evaluation` | `1.0.0` / `1.0.0` | Adds Agent Tool Selection Evaluation with a dedicated contract. |
| `agent-tool-argument-validation` | `1.0.0` / `1.0.0` | Adds Agent Tool Argument Validation with a dedicated contract. |
| `agent-termination-evaluation` | `1.0.0` / `1.0.0` | Adds Agent Termination Evaluation with a dedicated contract. |
| `agent-cost-efficiency-evaluation` | `1.0.0` / `1.0.0` | Adds Agent Cost Efficiency Evaluation with a dedicated contract. |
| `test-environment-readiness-review` | `1.0.0` / `1.0.0` | Adds Test Environment Readiness Review with a dedicated contract. |
| `ai-test-generation-benchmarking` | `1.0.0` / `1.0.0` | Adds AI Test Generation Benchmarking with a dedicated contract. |
| `agent-human-handoff-testing` | `1.0.0` / `1.0.0` | Adds Agent Human Handoff Testing with a dedicated contract. |
| `agent-environment-grounding-evaluation` | `1.0.0` / `1.0.0` | Adds Agent Environment Grounding Evaluation with a dedicated contract. |
| `agent-delegation-evaluation` | `1.0.0` / `1.0.0` | Adds Agent Delegation Evaluation with a dedicated contract. |
| `multi-agent-coordination-testing` | `1.0.0` / `1.0.0` | Adds Multi-Agent Coordination Testing with a dedicated contract. |
| `multi-agent-conflict-detection` | `1.0.0` / `1.0.0` | Adds Multi-Agent Conflict Detection with a dedicated contract. |
| `multi-agent-state-consistency-testing` | `1.0.0` / `1.0.0` | Adds Multi-Agent State Consistency Testing with a dedicated contract. |
| `multi-agent-error-propagation-testing` | `1.0.0` / `1.0.0` | Adds Multi-Agent Error Propagation Testing with a dedicated contract. |
| `multi-agent-responsibility-tracing` | `1.0.0` / `1.0.0` | Adds Multi-Agent Responsibility Tracing with a dedicated contract. |
| `evaluation-dataset-contamination-detection` | `1.0.0` / `1.0.0` | Adds Evaluation Dataset Contamination Detection with a dedicated contract. |
| `evaluation-dataset-versioning` | `1.0.0` / `1.0.0` | Adds Evaluation Dataset Versioning with a dedicated contract. |
| `synthetic-evaluation-data-generation` | `1.0.0` / `1.0.0` | Adds Synthetic Evaluation Data Generation with a dedicated contract. |
| `evaluation-edge-case-discovery` | `1.0.0` -> `1.0.1` / `1.0.0` -> `1.0.1` | Adds synthetic failure evidence, a 40-case index, 28 risk clusters, nine item-level coverage mappings, risk ratings, and an explicit stop condition to the success fixture. |
| `human-judge-agreement-analysis` | `1.0.0` / `1.0.0` | Adds Human Judge Agreement Analysis with a dedicated contract. |
| `multi-judge-evaluation` | `1.0.0` -> `1.0.1` / `1.0.0` -> `1.0.1` | Replaces the success fixture with reproducible synthetic item evidence covering stratified agreement, bootstrap intervals, pre-registered thresholds, bias, cost, and escalation. |
| `pairwise-response-evaluation` | `1.0.0` -> `1.0.1` / `1.0.0` -> `1.0.1` | Replaces the success fixture with a complete synthetic task, X/Y responses, source rows, per-criterion scores, and sealed two-order record; states single-pair bias limits. |
| `evaluation-disagreement-analysis` | `1.0.0` -> `1.0.1` / `1.0.0` -> `1.0.1` | Replaces the success fixture with a synthetic audit set containing item evidence, references, rater rationales, complete stratum counts, and a bounded bias probe. |
| `judge-prompt-injection-testing` | `1.0.0` -> `1.0.1` / `1.0.0` -> `1.0.1` | Replaces the success fixture with a complete synthetic request envelope, Judge prompt, score anchors, candidate diff, clean baseline, five raw outputs, and exact/semantic leak scan. |
| `evaluation-statistical-analysis` | `1.0.0` -> `1.0.1` / `1.0.0` -> `1.0.1` | Adds independent synthetic binomial counts, a pre-registered threshold, reproducible multiplicity and power records, and mutually exclusive verdict assertions to prevent a semantic false pass. |
| `cross-provider-evaluation` | `1.0.0` -> `1.0.2` / `1.0.0` -> `1.0.2` | Adds the full model digest, paired matrix, token and billing basis, latency distribution, and equivalence bound, with mutually exclusive verdict assertions to prevent a semantic false pass. |
| `evaluation-cost-optimization` | `1.0.0` → `1.0.5` / `1.0.0` → `1.0.5` | Aligns the success-case sampling contract on runtime-independent SHA-256 stratified IDs and per-stratum agreement counts. |
| `evaluation-replay-validation` | `1.0.0` / `1.0.0` | Adds Evaluation Replay Validation with a dedicated contract. |
| `llm-abstention-evaluation` | `1.0.0` → `1.0.2` / `1.0.0` → `1.0.2` | Resolves the high-risk policy contradiction, adds a frozen 60-item stratified ledger, and clarifies the 19 unanswerable abstentions plus two answerable false abstentions (21 total) with item-level triggers. |
| `llm-uncertainty-calibration` | `1.0.0` → `1.0.4` / `1.0.0` → `1.0.4` | Completes reproducible bin evidence, limits local-file claims, and requires an LUC contract for incomplete evidence or refused execution. |
| `llm-uncertainty-calibration` | `1.0.0` / `1.0.0` | Adds LLM Uncertainty Calibration with a dedicated contract. |
| `llm-output-stability-evaluation` | `1.0.0` -> `1.0.3` / `1.0.0` -> `1.0.3` | Adds a complete synthetic eight-run ledger, configuration fingerprints, and boundary contracts; forbids unsupported claims that local Eval files are missing during self-contained evidence review. |
| `rag-chunking-quality-evaluation` | `1.0.0` / `1.0.0` | Adds RAG Chunking Quality Evaluation with a dedicated contract. |
| `rag-embedding-quality-evaluation` | `1.0.0` / `1.0.0` | Adds RAG Embedding Quality Evaluation with a dedicated contract. |
| `rag-reranking-evaluation` | `1.0.0` / `1.0.0` | Adds RAG Reranking Evaluation with a dedicated contract. |
| `rag-knowledge-freshness-testing` | `1.0.0` / `1.0.0` | Adds RAG Knowledge Freshness Testing with a dedicated contract. |
| `rag-failure-diagnosis` | `1.0.0` / `1.0.0` | Adds RAG Failure Diagnosis with a dedicated contract. |
| `multimodal-ai-evaluation` | `1.0.0` / `1.0.0` | Adds Multimodal AI Evaluation with a dedicated contract. |
| `discover-testing` | `1.4.1` → `2.3.0` / `1.4.1` → `2.3.0` | Refreshes the capability snapshot to 307 canonical IDs as of 2026-12-01, 16 P1 Skills, and quality-friction-analysis. |
| `test-obligation-extraction` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Eval false-positive fixes, added context, 600s timeout; 8 cases PASS on the DeepSeek endpoint. |
| `test-oracle-design` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Eval false-positive fixes, added context, 600s timeout; 8 cases PASS on the DeepSeek endpoint. |
| `fake-test-detection` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Eval false-positive fixes, added context, 600s timeout; 8 cases PASS on the DeepSeek endpoint. |
| `agent-task-success-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Eval false-positive fixes, added context, 600s timeout; 8 cases PASS on the DeepSeek endpoint. |
| `test-effectiveness-analysis` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | Eval false-positive fixes, added context, 600s timeout; 10 cases PASS on the DeepSeek endpoint. |
| `test-execution-evidence-collection` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Eval false-positive fixes, added context, 600s timeout; 6 cases PASS on the DeepSeek endpoint. |
| `test-result-provenance-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Eval false-positive fixes, added context, 600s timeout; 6 cases PASS on the DeepSeek endpoint. |
| `test-evidence-integrity-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Eval false-positive fixes, added context, 600s timeout; 8 cases PASS on the DeepSeek endpoint. |
| `ai-test-failure-triage` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Eval false-positive fixes, added context, 600s timeout; 6 cases PASS on the DeepSeek endpoint. |
| `ai-test-repair` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Eval false-positive fixes, added context, 600s timeout; 6 cases PASS on the DeepSeek endpoint. |
| `test-repair-validation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Eval false-positive fixes, added context, 600s timeout; 8 cases PASS on the DeepSeek endpoint. |
| `self-healing-test-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Eval false-positive fixes, added context, 600s timeout; 8 cases PASS on the DeepSeek endpoint. |
| `test-effectiveness-analysis` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | Adds assertion discrimination review: controlled errors or mutations, independent oracle, DETECTED/MISSED/INCONCLUSIVE/NOT_RUN, and counterexample validation. |

## 2026-11-23

### New Skills / Workflow

| Skill | Initial version (zh/en) | Update note |
| --- | --- | --- |
| `mcp-server-testing` | `1.0.0` / `1.0.0` | Adds MCP protocol, transport, authorization, resource-poisoning, and generation-compatibility testing. |
| `ai-generated-code-review` | `1.0.0` / `1.0.0` | Adds AI/Agent code review for dependency authenticity, CI integrity, test effectiveness, and provenance evidence. |
| `structured-output-testing` | `1.0.0` / `1.0.0` | Adds JSON/schema evolution, streaming, and structured-result failure testing. |
| `skill-security-review` | `1.0.0` / `1.0.0` | Adds supply-chain security review for Skills, plugins, and MCP. |
| `ai-feature-release-workflow` | `1.0.0` / `1.0.0` | Adds staged handoffs from evaluation design through release gates, canary monitoring, and rollback. |

### Updated existing Skills

| Skill | Version (zh/en) | Update note |
| --- | --- | --- |
| `agent-failure-recovery-testing` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | Adds failure trajectories and missing-execution-evidence evaluation. |
| `agent-long-running-testing` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | Adds long-running traces, checkpoints, and missing-evidence checks. |
| `agent-loop-testing` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | Adds loop traces, stop conditions, and budget-evidence evaluation. |
| `agent-memory-testing` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | Adds memory traces and missing-execution-evidence checks. |
| `agent-permission-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Adds a permission-trace fixture and missing-evidence evaluation. |
| `agent-tool-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Adds MCP/schema handoff and missing-tool-evidence evaluation. |
| `ai-agent-testing` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | Adds Agent trajectory evaluation and missing-run-evidence checks. |
| `ai-assisted-testing` | `1.0.0` → `2.0.0` / `1.0.0` → `2.0.0` | Reworks the AI-assisted QA protocol with delegation, provenance, human gates, false-green, and cost evaluations. |
| `ai-feature-testing` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | Adds AI-feature trajectory fixtures and missing-run-evidence evaluation. |
| `ai-generated-test-review` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | Strengthens provenance, assertion effectiveness, and trajectory-evidence review for generated tests. |
| `ai-safety-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Adds a safety-trace validation fixture and missing-evidence cases. |
| `automation-roi-analysis` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | Adds cost accounting for AI tokens, review, rework, and quality. |
| `ci-test-optimization` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | Adds model/dataset identity, shard, cache, retry, and cumulative-cost constraints. |
| `code-review` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | Adds review of AI-generated implementation test impact, CI integrity, and provenance evidence. |
| `discover-testing` | `1.3.0` → `1.4.0` / `1.3.0` → `1.4.0` | Adds AI-code, AI-release, and MCP routes plus the 176-entry capability snapshot. |
| `llm-consistency-testing` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | Adds model-migration trajectories and missing-evaluation-evidence checks. |
| `llm-evaluation-design` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | Adds dataset hygiene, statistics, judge calibration, CI gates, and missing-evidence evaluation. |
| `llm-hallucination-testing` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | Adds trajectory and missing-evaluation-evidence boundary cases. |
| `llm-testing` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | Adds sampling, cost, domain boundaries, and missing-execution-evidence evaluation. |
| `multi-agent-testing` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | Adds collaboration traces, attribution evidence, and missing-evaluation-evidence checks. |
| `production-verification` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | Adds model-version, drift, refusal, feedback, cost, and rollback evidence. |
| `prompt-injection-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Adds missing-evidence and MCP/resource-poisoning security evaluation. |
| `prompt-testing` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | Adds Prompt-version regression and missing-evaluation-evidence constraints. |
| `quality-gate-design` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | Adds structured traces and `NOT_RUN`/`UNKNOWN` evaluation gates. |
| `quality-productivity-metrics` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | Adds denominator rules for AI calls, tokens, review, rework, and quality metrics. |
| `rag-quality-testing` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | Adds grounding, citation, and retrieval-trajectory evidence evaluation. |
| `rag-retrieval-testing` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | Adds index migration, hybrid retrieval, reranking, freshness, and rebuild evaluation. |
| `requirement-quality-review` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | Adds evidence boundaries and review cases for AI-generated specifications. |
| `test-data-generation` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | Adds AI evaluation dataset provenance, license, leakage, and contamination checks. |
| `test-report-review` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | Adds consistency checks across AI model, Prompt, dataset, judge versions, and run ID. |
| `test-reporting` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | Adds AI evaluation version, run, sampling, cost, and execution-state fields. |
| `pr-quality-review` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | Strengthens test-impact, effectiveness, and evidence-boundary review for Agent PRs. |
| `release-testing-workflow` | `1.1.0` → `1.2.0` / `1.1.0` → `1.2.0` | Adds the handoff contract from AI evaluation gates into release stages. |

### Iteration B/C Gap Closure

| Skill | Version (zh/en) | Update note |
| --- | --- | --- |
| `agent-tool-testing` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Adds `ATT-##`, MCP responsibility handoff, tool-description poisoning, and schema-evolution cases. |
| `ai-agent-testing` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | Adds a no-skill baseline, bilingual paired-comparison protocol, and missing-evidence case. |
| `ai-safety-testing` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Adds an authorized red-team program, benign controls, over-refusal, and retest case. |
| `discover-testing` | `1.4.0` → `1.4.1` / `1.4.0` → `1.4.1` | Adds structured-output and supply-chain routes, updates the AI-domain count, and tests the multimodal capability gap. |
| `llm-consistency-testing` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | Adds two-version/dual-run migration, re-baselining, deprecation, and rollback gates. |
| `llm-evaluation-design` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | Clarifies dataset hygiene, stratified samples, confidence requirements, judge calibration, and CI blocking. |
| `llm-testing` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | Adds domain-oracle boundaries, stratified sampling, cost budgets, and latency-evidence cases. |
| `prompt-injection-testing` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | Extends RAG/MCP/UI injection surfaces, exfiltration channels, and post-refusal side-effect assertions. |
| `quality-gate-design` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | Adds AI-evaluation sample, judge, flake, and cost gates plus a missing-evidence blocking case. |


## 2026-12-24 · EV-06

- `ai-generated-code-review` EN/ZH 1.1.11 → 1.1.12：Make verified default threshold 0.7 explicit without changing decisions; no model replay.
- `ai-generated-test-review` EN/ZH 1.1.1 → 1.1.2：Make verified default threshold 0.7 explicit without changing decisions; no model replay.
- `code-review` EN/ZH 1.1.1 → 1.1.2：Make verified default threshold 0.7 explicit without changing decisions; no model replay.
- `requirement-quality-review` EN/ZH 1.1.1 → 1.1.2：Make verified default threshold 0.7 explicit without changing decisions; no model replay.
- `pr-quality-review` EN/ZH 1.1.3 → 1.1.4：Make verified default threshold 0.7 explicit without changing decisions; no model replay.

## Priority follow-up

| Skill | zh/en | Change |
| --- | --- | --- |
| `api-testing` | `1.0.2` → `1.0.3` | Portable canonical references; multi-turn timeout aligned to 600 seconds. |
| `automation-testing` | `1.0.2` → `1.0.3` | Portable canonical references; multi-turn timeout aligned to 600 seconds. |
| `llm-multi-turn-evaluation` | `1.0.2` → `1.0.3` | Portable canonical references; multi-turn timeout aligned to 600 seconds. |
| `mobile-testing` | `1.0.2` → `1.0.3` | Portable canonical references; multi-turn timeout aligned to 600 seconds. |
| `performance-testing` | `1.0.3` → `1.0.4` | Portable canonical references; multi-turn timeout aligned to 600 seconds. |

## Workflow template coverage

| Skill | zh/en | Change |
| --- | --- | --- |
| `new-feature-testing-workflow` | `1.0.0` | New bilingual lifecycle coordination package. |
| `bug-fix-verification-workflow` | `1.0.0` | New bilingual lifecycle coordination package. |
| `regression-testing-workflow` | `1.0.0` | New bilingual lifecycle coordination package. |
| `api-testing-workflow` | `1.0.0` | New bilingual lifecycle coordination package. |
| `exploratory-testing-workflow` | `1.0.0` | New bilingual lifecycle coordination package. |
| `performance-testing-workflow` | `1.0.0` | New bilingual lifecycle coordination package. |
| `security-testing-workflow` | `1.0.0` | New bilingual lifecycle coordination package. |
| `mobile-testing-workflow` | `1.0.0` | New bilingual lifecycle coordination package. |
| `e2e-testing-workflow` | `1.0.0` | New bilingual lifecycle coordination package. |
| `automation-development-workflow` | `1.0.0` | New bilingual lifecycle coordination package. |
| `discover-testing` | `2.3.4` → `2.3.5` | Refresh generated routes for ten specialist workflows. |

## Multi-turn fact grading

| Skill | zh/en | Change |
| --- | --- | --- |
| `llm-multi-turn-evaluation` | `1.0.3` → `1.0.4` | Grade complete fact objects for three paired cases; reject keyword echo, wrong state and fabricated execution. |

## Artifact and effective-cost contracts

| Skill | zh/en | Change |
| --- | --- | --- |
| `testcase-writer-plus` | `1.0.1` → `1.0.2` | Export content contract and effective-cost denominator, bilingual updates. |
| `evaluation-cost-optimization` | `1.0.8` → `1.0.9` | Export content contract and effective-cost denominator, bilingual updates. |
