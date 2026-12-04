<div align="right"><a href="./SKILL_VERSION_HISTORY.md">🇨🇳 Chinese</a> | <strong>🇬🇧 English</strong></div>

# Skill Version and Update History

This history tracks each Skill package's independent `metadata.version`; it is not the repository-wide release version. New Skills record their initial version; modified Skills record the previous/current version and a concise update note.

## 2026-12-04

### Updated Skills

| Skill | Versions (zh/en) | Summary |
| --- | --- | --- |
| `evaluation-replay-validation` | `1.0.0` → `1.0.3` / `1.0.0` → `1.0.3` | Fixes the dependency-lock hash and supplies complete synthetic recordings; the success case now explicitly checks the valid MODE token for replay/live-execution distinction. |
| `llm-output-stability-evaluation` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | Requires an explicit overall verdict and request-language prose, and prevents unregistered verbatim identity from becoming a failed acceptance criterion. |
| `llm-output-stability-evaluation` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | Separates the overall stability verdict from contract-level PASS/FAIL and requires a canonical token such as `STABLE` for the overall result. |
| `llm-output-stability-evaluation` | `1.0.5` → `1.0.6` / `1.0.5` → `1.0.6` | Keeps the explicit overall verdict and canonical token requirement while removing punctuation and Markdown heading constraints from the case. |
| `llm-output-stability-evaluation` | `1.0.6` → `1.0.7` / `1.0.6` → `1.0.7` | Removes runtime instructions to read development Eval files, clarifies maintainer fixture versus user evidence, and prevents unsupported local asset claims in the incomplete-input case. |

## 2026-12-03

### Updated Skills

| Skill | Version (zh/en) | Change summary |
| --- | --- | --- |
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
