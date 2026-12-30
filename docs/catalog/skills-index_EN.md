<div align="right"><a href="./skills-index.md">🇨🇳 中文</a> | <strong>🇬🇧 English</strong></div>

# Complete Skills Index

Each language contains 25 workflows, 286 testing types, and 6 Skill Engineering packages: 317 per language and 634 directories total. This is logical navigation; physical directories do not change. See the [Skill governance roadmap](../governance/SKILL_GOVERNANCE_ROADMAP_EN.md), [governance matrix](../SKILL_MATRIX_EN.md) and [matching register](../SKILL_MATCHING_REGISTER_EN.md) for long-term governance.

See the [v1.5.2 Composition Catalog](skills-composition_EN.md) for route and composition navigation; it is metadata, not an installation dependency or automatic execution chain.

## Cross-phase workflows

### Discovery

| Skill | 中文 | English | Purpose |
| --- | --- | --- | --- |
| `discover-testing` | [中文](../../skills/zh/testing-workflows/discover-testing/) | [English](../../skills/en/testing-workflows/discover-testing/) | Route a request to the right testing skill before execution. |
| `requirement-to-test` | [中文](../../skills/zh/testing-workflows/requirement-to-test/) | [English](../../skills/en/testing-workflows/requirement-to-test/) | Connect requirement quality, testability, strategy, case design, and traceability. |
| `product-quality-perspective` | [中文](../../skills/zh/testing-workflows/product-quality-perspective/) | [English](../../skills/en/testing-workflows/product-quality-perspective/) | Identify user value, business rules, acceptance gaps, and decision risks across product quality stages. |
| `qa-quality-perspective` | [中文](../../skills/zh/testing-workflows/qa-quality-perspective/) | [English](../../skills/en/testing-workflows/qa-quality-perspective/) | Assesses testability, risk-based coverage, defect risk, and evidence-bound quality conclusions across QA stages. |
| `ux-quality-perspective` | [中文](../../skills/zh/testing-workflows/ux-quality-perspective/) | [English](../../skills/en/testing-workflows/ux-quality-perspective/) | Identify information architecture, interaction-state, consistency, responsive, and accessibility risks across quality stages. |
| `technical-quality-perspective` | [中文](../../skills/zh/testing-workflows/technical-quality-perspective/) | [English](../../skills/en/testing-workflows/technical-quality-perspective/) | Produces evidence-backed technical quality findings for a selected delivery stage. |

### Development

| Skill | 中文 | English | Purpose |
| --- | --- | --- | --- |
| `daily-testing-workflow` | [中文](../../skills/zh/testing-workflows/daily-testing-workflow/) | [English](../../skills/en/testing-workflows/daily-testing-workflow/) | Plan daily testing, track execution, report defects and hand off outstanding work. |
| `sprint-testing-workflow` | [中文](../../skills/zh/testing-workflows/sprint-testing-workflow/) | [English](../../skills/en/testing-workflows/sprint-testing-workflow/) | Coordinate QA from sprint planning through review and retrospective. |
| `tdd-quality-workflow` | [中文](../../skills/zh/testing-workflows/tdd-quality-workflow/) | [English](../../skills/en/testing-workflows/tdd-quality-workflow/) | Guide Red, Green, and Refactor with inspectable test and quality evidence. |
| `project-delivery-perspective` | [中文](../../skills/zh/testing-workflows/project-delivery-perspective/) | [English](../../skills/en/testing-workflows/project-delivery-perspective/) | Capture attributable delivery constraints and actions for supported strategy and report-review stages without changing quality facts. |
| `pr-quality-review` | [中文](../../skills/zh/testing-workflows/pr-quality-review/) | [English](../../skills/en/testing-workflows/pr-quality-review/) | Combine code review, test impact, test effectiveness, and evidence gates. |
| `change-to-regression` | [中文](../../skills/zh/testing-workflows/change-to-regression/) | [English](../../skills/en/testing-workflows/change-to-regression/) | Produce pre-change guardrails or derive regression scope and uncovered risk from an implemented change. |

### Release

| Skill | 中文 | English | Purpose |
| --- | --- | --- | --- |
| `release-testing-workflow` | [中文](../../skills/zh/testing-workflows/release-testing-workflow/) | [English](../../skills/en/testing-workflows/release-testing-workflow/) | Check release scope, quality evidence and rollback readiness to advise on go/no-go and monitoring. |
| `ai-feature-release-workflow` | [中文](../../skills/zh/testing-workflows/ai-feature-release-workflow/) | [English](../../skills/en/testing-workflows/ai-feature-release-workflow/) | Plan an evidence-backed path from AI evaluation gates through staged rollout, online monitoring, and rollback readiness. |
| `multi-role-quality-synthesis` | [中文](../../skills/zh/testing-workflows/multi-role-quality-synthesis/) | [English](../../skills/en/testing-workflows/multi-role-quality-synthesis/) | Combine role reports into a source-preserving quality synthesis |

### Specialist workflows

| Skill | 中文 | English | Purpose |
| --- | --- | --- | --- |
| `new-feature-testing-workflow` | [中文](../../skills/zh/testing-workflows/new-feature-testing-workflow/) | [English](../../skills/en/testing-workflows/new-feature-testing-workflow/) | Turn requirements and acceptance criteria into coverage, execution evidence and release risks. |
| `bug-fix-verification-workflow` | [中文](../../skills/zh/testing-workflows/bug-fix-verification-workflow/) | [English](../../skills/en/testing-workflows/bug-fix-verification-workflow/) | Reproduce the defect, compare results before and after the fix, and check affected features. |
| `regression-testing-workflow` | [中文](../../skills/zh/testing-workflows/regression-testing-workflow/) | [English](../../skills/en/testing-workflows/regression-testing-workflow/) | Map change impact, select regression tests and report failures, coverage gaps and residual risks. |
| `api-testing-workflow` | [中文](../../skills/zh/testing-workflows/api-testing-workflow/) | [English](../../skills/en/testing-workflows/api-testing-workflow/) | Derive positive and negative cases from the API contract and verify responses and business state. |
| `exploratory-testing-workflow` | [中文](../../skills/zh/testing-workflows/exploratory-testing-workflow/) | [English](../../skills/en/testing-workflows/exploratory-testing-workflow/) | Plan a risk-based charter, record session findings and choose follow-up investigations. |
| `performance-testing-workflow` | [中文](../../skills/zh/testing-workflows/performance-testing-workflow/) | [English](../../skills/en/testing-workflows/performance-testing-workflow/) | Define workload and thresholds, then compare results with a baseline to assess capacity risks. |
| `security-testing-workflow` | [中文](../../skills/zh/testing-workflows/security-testing-workflow/) | [English](../../skills/en/testing-workflows/security-testing-workflow/) | Confirm authorized scope, prioritize security checks and track remediation and retesting. |
| `mobile-testing-workflow` | [中文](../../skills/zh/testing-workflows/mobile-testing-workflow/) | [English](../../skills/en/testing-workflows/mobile-testing-workflow/) | Select scenarios by device, OS and network, then report compatibility evidence and gaps. |
| `e2e-testing-workflow` | [中文](../../skills/zh/testing-workflows/e2e-testing-workflow/) | [English](../../skills/en/testing-workflows/e2e-testing-workflow/) | Prepare data and environments for critical journeys and verify cross-system outcomes and cleanup. |
| `automation-development-workflow` | [中文](../../skills/zh/testing-workflows/automation-development-workflow/) | [English](../../skills/en/testing-workflows/automation-development-workflow/) | Select automation candidates, design scripts and assertions, and plan CI integration and maintenance. |

## Four Capability Stages × R&D and Testing Lifecycle

### Core QA Skills — Quality foundation

#### Discovery and Requirements Analysis

| Skill | 中文 | English | Purpose |
| --- | --- | --- | --- |
| `requirements-analysis` | [中文](../../skills/zh/testing-types/requirements-analysis/) | [English](../../skills/en/testing-types/requirements-analysis/) | Analyze requirements, identify test points, boundaries, dependencies, and risks before test design. |
| `requirements-analysis-plus` | [中文](../../skills/zh/testing-types/requirements-analysis-plus/) | [English](../../skills/en/testing-types/requirements-analysis-plus/) | Parse Word/HTML/JSON/Markdown/Excel requirements and produce a structured analysis. |

#### Solution Design and Test Strategy

| Skill | 中文 | English | Purpose |
| --- | --- | --- | --- |
| `test-strategy` | [中文](../../skills/zh/testing-types/test-strategy/) | [English](../../skills/en/testing-types/test-strategy/) | Define a test strategy covering scope, methods, resources, risks, and quality gates. |
| `one-page-test-strategy` | [中文](../../skills/zh/testing-types/one-page-test-strategy/) | [English](../../skills/en/testing-types/one-page-test-strategy/) | Show seven lifecycle stages, functionality/performance/security, test quadrants, lean layers, and iteration feedback on one page. |
| `test-strategy-plus` | [中文](../../skills/zh/testing-types/test-strategy-plus/) | [English](../../skills/en/testing-types/test-strategy-plus/) | Build a test strategy from requirements, analysis, technical designs and plans. |
| `test-strategy-review` | [中文](../../skills/zh/testing-types/test-strategy-review/) | [English](../../skills/en/testing-types/test-strategy-review/) | Review test strategy evidence, separate blockers from conditions, and leave the final decision to a Human |

#### Test Design and Preparation

| Skill | 中文 | English | Purpose |
| --- | --- | --- | --- |
| `test-case-writing` | [中文](../../skills/zh/testing-types/test-case-writing/) | [English](../../skills/en/testing-types/test-case-writing/) | Create high-quality test cases with normal, exception, and boundary scenarios. |
| `test-case-importer` | [中文](../../skills/zh/testing-types/test-case-importer/) | [English](../../skills/en/testing-types/test-case-importer/) | Prepare traceable import previews from existing files or test-case exports. |
| `test-case-retrieval` | [中文](../../skills/zh/testing-types/test-case-retrieval/) | [English](../../skills/en/testing-types/test-case-retrieval/) | Find and explain relevant candidates in accessible test assets. |
| `testcase-writer-plus` | [中文](../../skills/zh/testing-types/testcase-writer-plus/) | [English](../../skills/en/testing-types/testcase-writer-plus/) | Write structured test cases from requirements and analysis artifacts. |
| `test-case-reviewer` | [中文](../../skills/zh/testing-types/test-case-reviewer/) | [English](../../skills/en/testing-types/test-case-reviewer/) | Review test cases for completeness, clarity, maintainability, and missing scenarios. |
| `test-case-reviewer-plus` | [中文](../../skills/zh/testing-types/test-case-reviewer-plus/) | [English](../../skills/en/testing-types/test-case-reviewer-plus/) | Review cases against requirements and strategy and produce a structured list of findings. |
| `decision-table-testing` | [中文](../../skills/zh/testing-types/decision-table-testing/) | [English](../../skills/en/testing-types/decision-table-testing/) | Turn conditions, rules, actions, and outcomes into an auditable rule-combination set. |
| `state-transition-testing` | [中文](../../skills/zh/testing-types/state-transition-testing/) | [English](../../skills/en/testing-types/state-transition-testing/) | Design traceable tests from states, events, transitions, and invalid paths. |
| `boundary-value-testing` | [中文](../../skills/zh/testing-types/boundary-value-testing/) | [English](../../skills/en/testing-types/boundary-value-testing/) | Select a minimal, risk-focused boundary test set from a boundary model. |
| `equivalence-partitioning` | [中文](../../skills/zh/testing-types/equivalence-partitioning/) | [English](../../skills/en/testing-types/equivalence-partitioning/) | Partition the input space into explainable, coverable equivalence classes. |
| `pairwise-testing` | [中文](../../skills/zh/testing-types/pairwise-testing/) | [English](../../skills/en/testing-types/pairwise-testing/) | Control multi-parameter combination growth with pairwise interaction coverage. |
| `combinatorial-testing` | [中文](../../skills/zh/testing-types/combinatorial-testing/) | [English](../../skills/en/testing-types/combinatorial-testing/) | Select a combination-coverage strategy from interaction strength and risk. |
| `model-based-testing` | [中文](../../skills/zh/testing-types/model-based-testing/) | [English](../../skills/en/testing-types/model-based-testing/) | Derive traceable tests from state, workflow, or behavioral models. |
| `property-based-testing` | [中文](../../skills/zh/testing-types/property-based-testing/) | [English](../../skills/en/testing-types/property-based-testing/) | Verify properties with invariants, generation strategies, and shrinking rules. |
| `metamorphic-testing` | [中文](../../skills/zh/testing-types/metamorphic-testing/) | [English](../../skills/en/testing-types/metamorphic-testing/) | Use input transformations and relation assertions when a reliable oracle is missing. |
| `test-obligation-extraction` | [中文](../../skills/zh/testing-types/test-obligation-extraction/) | [English](../../skills/en/testing-types/test-obligation-extraction/) | Decompose requirements, acceptance criteria, and business rules into traceable, independently judgeable obligations. |
| `test-oracle-design` | [中文](../../skills/zh/testing-types/test-oracle-design/) | [English](../../skills/en/testing-types/test-oracle-design/) | Define independent decision bases, observable postconditions, counterexamples, and blind spots for obligations. |
| `fake-test-detection` | [中文](../../skills/zh/testing-types/fake-test-detection/) | [English](../../skills/en/testing-types/fake-test-detection/) | Statically detect empty, skipped, always-true, swallowed, and mock-only tests with locatable evidence. |
| `test-oracle-validation` | [中文](../../skills/zh/testing-types/test-oracle-validation/) | [English](../../skills/en/testing-types/test-oracle-validation/) | Validate oracles derive from authority, detect the target fault, and avoid false oracles. |
| `test-implementation-coupling-review` | [中文](../../skills/zh/testing-types/test-implementation-coupling-review/) | [English](../../skills/en/testing-types/test-implementation-coupling-review/) | Identify excessive coupling to internals, mocks, and structure. |
| `test-mock-effectiveness-analysis` | [中文](../../skills/zh/testing-types/test-mock-effectiveness-analysis/) | [English](../../skills/en/testing-types/test-mock-effectiveness-analysis/) | Assess mock fidelity, contract drift, and over-mocking risk. |
| `test-data-representativeness-review` | [中文](../../skills/zh/testing-types/test-data-representativeness-review/) | [English](../../skills/en/testing-types/test-data-representativeness-review/) | Review sample representativeness across population, strata, edges, and bias. |
| `test-case-semantic-deduplication` | [中文](../../skills/zh/testing-types/test-case-semantic-deduplication/) | [English](../../skills/en/testing-types/test-case-semantic-deduplication/) | Merge semantically duplicate cases while preserving unique obligation coverage. |
| `test-boundary-coverage-review` | [中文](../../skills/zh/testing-types/test-boundary-coverage-review/) | [English](../../skills/en/testing-types/test-boundary-coverage-review/) | Check upper/lower bounds, neighbors, and max+1 boundary gaps. |
| `test-negative-path-effectiveness` | [中文](../../skills/zh/testing-types/test-negative-path-effectiveness/) | [English](../../skills/en/testing-types/test-negative-path-effectiveness/) | Assess detection of invalid input, failures, permissions, and recovery paths. |
| `test-coverage-illusion-analysis` | [中文](../../skills/zh/testing-types/test-coverage-illusion-analysis/) | [English](../../skills/en/testing-types/test-coverage-illusion-analysis/) | Identify coverage illusions from weak assertions, unreachable paths, and mocks. |

#### Test Execution and Analysis

| Skill | 中文 | English | Purpose |
| --- | --- | --- | --- |
| `functional-testing` | [中文](../../skills/zh/testing-types/functional-testing/) | [English](../../skills/en/testing-types/functional-testing/) | Plan risk-based coverage for business flows, UI and data. Use test-case-writing for step-by-step cases. |
| `api-testing` | [中文](../../skills/zh/testing-types/api-testing/) | [English](../../skills/en/testing-types/api-testing/) | Design API test plans or cases for REST, GraphQL, or gRPC interfaces. |
| `manual-testing` | [中文](../../skills/zh/testing-types/manual-testing/) | [English](../../skills/en/testing-types/manual-testing/) | Plan manual or exploratory testing with charters, heuristics, and session records. |
| `mobile-testing` | [中文](../../skills/zh/testing-types/mobile-testing/) | [English](../../skills/en/testing-types/mobile-testing/) | Design mobile test plans for iOS or Android covering functionality, compatibility, performance, network, and security. |
| `accessibility-testing` | [中文](../../skills/zh/testing-types/accessibility-testing/) | [English](../../skills/en/testing-types/accessibility-testing/) | Design accessibility testing against WCAG, keyboard navigation, and assistive technology scenarios. |
| `security-testing` | [中文](../../skills/zh/testing-types/security-testing/) | [English](../../skills/en/testing-types/security-testing/) | Design security testing around OWASP risks, vulnerability scanning, and penetration scenarios. |
| `test-execution-evidence-collection` | [中文](../../skills/zh/testing-types/test-execution-evidence-collection/) | [English](../../skills/en/testing-types/test-execution-evidence-collection/) | Define the collection manifest for commands, exit codes, artifact hashes, and run identity. |
| `test-result-provenance-review` | [中文](../../skills/zh/testing-types/test-result-provenance-review/) | [English](../../skills/en/testing-types/test-result-provenance-review/) | Check whether artifacts belong to the claimed commit, run, environment, and time. |
| `test-evidence-integrity-review` | [中文](../../skills/zh/testing-types/test-evidence-integrity-review/) | [English](../../skills/en/testing-types/test-evidence-integrity-review/) | Check whether a claim is backed by a complete, consistent, untampered evidence chain. |
| `ai-test-failure-triage` | [中文](../../skills/zh/testing-types/ai-test-failure-triage/) | [English](../../skills/en/testing-types/ai-test-failure-triage/) | Classify a failure before repair. Never weaken a test to get green. |
| `ai-test-repair` | [中文](../../skills/zh/testing-types/ai-test-repair/) | [English](../../skills/en/testing-types/ai-test-repair/) | Propose a minimal test-side repair that preserves the original oracle. |
| `test-repair-validation` | [中文](../../skills/zh/testing-types/test-repair-validation/) | [English](../../skills/en/testing-types/test-repair-validation/) | Independently validate root cause, oracle preservation, and regression. |
| `self-healing-test-review` | [中文](../../skills/zh/testing-types/self-healing-test-review/) | [English](../../skills/en/testing-types/self-healing-test-review/) | Review automated healing for masked defects and scope drift. |
| `contract-drift-analysis` | [中文](../../skills/zh/testing-types/contract-drift-analysis/) | [English](../../skills/en/testing-types/contract-drift-analysis/) | Detect producer/consumer schema and version drift with compatibility. |
| `business-workflow-testing` | [中文](../../skills/zh/testing-types/business-workflow-testing/) | [English](../../skills/en/testing-types/business-workflow-testing/) | Cover end-to-end business paths, roles, states, approvals, and exceptions. |
| `cross-system-e2e-testing` | [中文](../../skills/zh/testing-types/cross-system-e2e-testing/) | [English](../../skills/en/testing-types/cross-system-e2e-testing/) | Cover multi-system contracts, identity, handoff, timing, and compensation. |
| `distributed-transaction-testing` | [中文](../../skills/zh/testing-types/distributed-transaction-testing/) | [English](../../skills/en/testing-types/distributed-transaction-testing/) | Cover saga/2PC/outbox, retries, idempotency, and compensation failures. |
| `business-state-consistency-testing` | [中文](../../skills/zh/testing-types/business-state-consistency-testing/) | [English](../../skills/en/testing-types/business-state-consistency-testing/) | Verify state machines, invariants, concurrent transitions, and reconciliation. |

#### Release, Defects, and Reporting

| Skill | 中文 | English | Purpose |
| --- | --- | --- | --- |
| `bug-reporting` | [中文](../../skills/zh/testing-types/bug-reporting/) | [English](../../skills/en/testing-types/bug-reporting/) | Write clear, reproducible bug reports with steps, environment details, and evidence. |
| `test-reporting` | [中文](../../skills/zh/testing-types/test-reporting/) | [English](../../skills/en/testing-types/test-reporting/) | Report test status and risks. AI evaluation claims include model, prompt, dataset, judge, run, sampling, token cost, and execution-state evidence. |
| `test-report-review` | [中文](../../skills/zh/testing-types/test-report-review/) | [English](../../skills/en/testing-types/test-report-review/) | Check test and AI evaluation source versions, run IDs, and raw evidence, preserving a Human-pending recommendation when conflicts exist. |

### Engineering QA Skills — Quality engineering

#### Requirements and Shift Left

| Skill | 中文 | English | Purpose |
| --- | --- | --- | --- |
| `acceptance-criteria-review` | [中文](../../skills/zh/testing-types/acceptance-criteria-review/) | [English](../../skills/en/testing-types/acceptance-criteria-review/) | Review acceptance-criteria gaps and verifiability |
| `requirement-gap-analysis` | [中文](../../skills/zh/testing-types/requirement-gap-analysis/) | [English](../../skills/en/testing-types/requirement-gap-analysis/) | Identify requirement gaps, conflicts, and impact |
| `quality-risk-analysis` | [中文](../../skills/zh/testing-types/quality-risk-analysis/) | [English](../../skills/en/testing-types/quality-risk-analysis/) | Identify and rank evidence-based quality risks |
| `testability-analysis` | [中文](../../skills/zh/testing-types/testability-analysis/) | [English](../../skills/en/testing-types/testability-analysis/) | Assess testability and prioritized blockers |
| `requirement-quality-review` | [中文](../../skills/zh/testing-types/requirement-quality-review/) | [English](../../skills/en/testing-types/requirement-quality-review/) | Review completeness, clarity, verifiability, feasibility, scope, and evidence quality before design or testing |
| `requirement-ambiguity-analysis` | [中文](../../skills/zh/testing-types/requirement-ambiguity-analysis/) | [English](../../skills/en/testing-types/requirement-ambiguity-analysis/) | Detect ambiguity in actors, objects, conditions, quantities, timing, states, and acceptance language |
| `requirement-consistency-analysis` | [中文](../../skills/zh/testing-types/requirement-consistency-analysis/) | [English](../../skills/en/testing-types/requirement-consistency-analysis/) | Compare terminology, identifiers, formats, states, rules, and behavior across sources |
| `requirement-conflict-detection` | [中文](../../skills/zh/testing-types/requirement-conflict-detection/) | [English](../../skills/en/testing-types/requirement-conflict-detection/) | Detect mutually exclusive requirement rules while preserving the Human decision boundary |
| `requirement-traceability-analysis` | [中文](../../skills/zh/testing-types/requirement-traceability-analysis/) | [English](../../skills/en/testing-types/requirement-traceability-analysis/) | Map requirements bidirectionally to acceptance, design, code, tests, defects, and evidence |
| `business-rule-extraction` | [中文](../../skills/zh/testing-types/business-rule-extraction/) | [English](../../skills/en/testing-types/business-rule-extraction/) | Extract sourced, scoped, exception-aware business rules from requirements, policy, and process material |
| `technical-design-quality-review` | [中文](../../skills/zh/testing-types/technical-design-quality-review/) | [English](../../skills/en/testing-types/technical-design-quality-review/) | Review technical design boundaries, failures, data, security, performance, and operability |
| `api-design-quality-review` | [中文](../../skills/zh/testing-types/api-design-quality-review/) | [English](../../skills/en/testing-types/api-design-quality-review/) | Review API contracts, errors, auth, idempotency, pagination, versioning, and consumer impact |
| `database-design-quality-review` | [中文](../../skills/zh/testing-types/database-design-quality-review/) | [English](../../skills/en/testing-types/database-design-quality-review/) | Review models, constraints, indexes, lifecycle, concurrency, migrations, and recovery design |
| `observability-design-review` | [中文](../../skills/zh/testing-types/observability-design-review/) | [English](../../skills/en/testing-types/observability-design-review/) | Review signals, dimensions, semantics, alerts, privacy, cardinality, sampling, and retention |
| `error-handling-design-review` | [中文](../../skills/zh/testing-types/error-handling-design-review/) | [English](../../skills/en/testing-types/error-handling-design-review/) | Review failure modes, retries, fallback, propagation, consistency, and telemetry design |
| `test-scope-analysis` | [中文](../../skills/zh/testing-types/test-scope-analysis/) | [English](../../skills/en/testing-types/test-scope-analysis/) | Define test inclusions, exclusions, depth, dependencies, and residual risk from goals and evidence |
| `test-gap-analysis` | [中文](../../skills/zh/testing-types/test-gap-analysis/) | [English](../../skills/en/testing-types/test-gap-analysis/) | Discover test obligations that are not sufficiently protected by intent or execution evidence |
| `risk-based-testing` | [中文](../../skills/zh/testing-types/risk-based-testing/) | [English](../../skills/en/testing-types/risk-based-testing/) | Translate risk evidence into test priority, method, depth, and scope tradeoffs |
| `edge-case-discovery` | [中文](../../skills/zh/testing-types/edge-case-discovery/) | [English](../../skills/en/testing-types/edge-case-discovery/) | Discover boundary candidates from requirement, state, time, resource, and platform evidence |
| `negative-scenario-discovery` | [中文](../../skills/zh/testing-types/negative-scenario-discovery/) | [English](../../skills/en/testing-types/negative-scenario-discovery/) | Discover invalid, denied, failed, degraded, and recovery candidates from product evidence |

> The v1.1 follow-on cards `business-rule-consistency-review`, `architecture-testability-review`, and `test-coverage-analysis` are recorded as enhancement modes on existing physical Skills rather than duplicate directories; see the [capability match register](../SKILL_MATCHING_REGISTER_EN.md).

#### Reliability and Security — 可靠性与安全

| Skill | 中文 | English | Purpose |
| --- | --- | --- | --- |
| `reliability-testing` | [中文](../../skills/zh/testing-types/reliability-testing/) | [English](../../skills/en/testing-types/reliability-testing/) | Analyze reliability objectives, failure modes, and evidence readiness. |
| `resilience-testing` | [中文](../../skills/zh/testing-types/resilience-testing/) | [English](../../skills/en/testing-types/resilience-testing/) | Analyze degradation, resilience, and bounded recovery evidence. |
| `chaos-testing` | [中文](../../skills/zh/testing-types/chaos-testing/) | [English](../../skills/en/testing-types/chaos-testing/) | Design controlled fault-injection hypotheses and safety boundaries. |
| `failover-testing` | [中文](../../skills/zh/testing-types/failover-testing/) | [English](../../skills/en/testing-types/failover-testing/) | Identify primary-to-secondary failover paths, triggers, and recovery evidence. |
| `recovery-testing` | [中文](../../skills/zh/testing-types/recovery-testing/) | [English](../../skills/en/testing-types/recovery-testing/) | Define recovery objectives, evidence gaps, and validation preparation. |
| `retry-testing` | [中文](../../skills/zh/testing-types/retry-testing/) | [English](../../skills/en/testing-types/retry-testing/) | Analyze retry safety, idempotency, backoff, and exhaustion behavior. |
| `timeout-testing` | [中文](../../skills/zh/testing-types/timeout-testing/) | [English](../../skills/en/testing-types/timeout-testing/) | Analyze timeout budgets, cancellation, and downstream boundaries. |
| `circuit-breaker-testing` | [中文](../../skills/zh/testing-types/circuit-breaker-testing/) | [English](../../skills/en/testing-types/circuit-breaker-testing/) | Analyze circuit-breaker states, fallback, and recovery evidence. |
| `dependency-failure-testing` | [中文](../../skills/zh/testing-types/dependency-failure-testing/) | [English](../../skills/en/testing-types/dependency-failure-testing/) | Classify dependency failures and review isolation and fallback evidence. |
| `disaster-recovery-testing` | [中文](../../skills/zh/testing-types/disaster-recovery-testing/) | [English](../../skills/en/testing-types/disaster-recovery-testing/) | Record disaster-recovery objectives, runbook, and restore-validation preparation. |
| `authentication-testing` | [中文](../../skills/zh/testing-types/authentication-testing/) | [English](../../skills/en/testing-types/authentication-testing/) | Review identity proof, credential lifecycle, and authentication-failure evidence. |
| `authorization-testing` | [中文](../../skills/zh/testing-types/authorization-testing/) | [English](../../skills/en/testing-types/authorization-testing/) | Review subject-resource-action decisions and privilege boundaries. |
| `session-security-testing` | [中文](../../skills/zh/testing-types/session-security-testing/) | [English](../../skills/en/testing-types/session-security-testing/) | Review session lifecycle, fixation, expiry, and revocation risks. |
| `api-security-testing` | [中文](../../skills/zh/testing-types/api-security-testing/) | [English](../../skills/en/testing-types/api-security-testing/) | Review API attack surface and security-contract boundaries. |
| `security-requirement-review` | [中文](../../skills/zh/testing-types/security-requirement-review/) | [English](../../skills/en/testing-types/security-requirement-review/) | Review security-requirement traceability and testability. |
| `threat-modeling` | [中文](../../skills/zh/testing-types/threat-modeling/) | [English](../../skills/en/testing-types/threat-modeling/) | Model assets, trust boundaries, threats, and mitigations. |
| `secrets-exposure-review` | [中文](../../skills/zh/testing-types/secrets-exposure-review/) | [English](../../skills/en/testing-types/secrets-exposure-review/) | Review secret locations, lifecycle, and exposure evidence. |

#### Quality Engineering and Productivity

| Skill | 中文 | English | Purpose |
| --- | --- | --- | --- |
| `quality-gate-design` | [中文](../../skills/zh/testing-types/quality-gate-design/) | [English](../../skills/en/testing-types/quality-gate-design/) | Define evidence-based pass, block, escalation, and exception rules |
| `quality-metrics-design` | [中文](../../skills/zh/testing-types/quality-metrics-design/) | [English](../../skills/en/testing-types/quality-metrics-design/) | Define metrics, denominators, sources, freshness, and interpretation boundaries |
| `quality-dashboard-design` | [中文](../../skills/zh/testing-types/quality-dashboard-design/) | [English](../../skills/en/testing-types/quality-dashboard-design/) | Design decision questions, panels, drill-downs, freshness, and alert semantics |
| `quality-debt-analysis` | [中文](../../skills/zh/testing-types/quality-debt-analysis/) | [English](../../skills/en/testing-types/quality-debt-analysis/) | Analyze quality-debt origin, impact, age, ownership, and paydown tradeoffs |
| `quality-maturity-assessment` | [中文](../../skills/zh/testing-types/quality-maturity-assessment/) | [English](../../skills/en/testing-types/quality-maturity-assessment/) | Assess quality-practice maturity and improvement gaps with evidence anchors |
| `test-effectiveness-analysis` | [中文](../../skills/zh/testing-types/test-effectiveness-analysis/) | [English](../../skills/en/testing-types/test-effectiveness-analysis/) | Analyze test signals, risk coverage, missed-detection limits, and validation plans |
| `evaluation-strategy-design` | [中文](../../skills/zh/testing-types/evaluation-strategy-design/) | [English](../../skills/en/testing-types/evaluation-strategy-design/) | Choose deterministic assertions, model evaluation, and human review by risk with stop conditions. |
| `evaluation-dataset-design` | [中文](../../skills/zh/testing-types/evaluation-dataset-design/) | [English](../../skills/en/testing-types/evaluation-dataset-design/) | Define sampling frame, stratified quotas, dev/holdout split, and data card. |
| `golden-dataset-construction` | [中文](../../skills/zh/testing-types/golden-dataset-construction/) | [English](../../skills/en/testing-types/golden-dataset-construction/) | Double labeling, adjudication, and frozen answers with provenance. |
| `evaluation-rubric-design` | [中文](../../skills/zh/testing-types/evaluation-rubric-design/) | [English](../../skills/en/testing-types/evaluation-rubric-design/) | Define exclusive levels, observable anchors, hard fails, and abstention. |
| `evaluation-metric-design` | [中文](../../skills/zh/testing-types/evaluation-metric-design/) | [English](../../skills/en/testing-types/evaluation-metric-design/) | Define numerator/denominator, direction, aggregation, and missing handling. |
| `evaluation-dataset-quality-review` | [中文](../../skills/zh/testing-types/evaluation-dataset-quality-review/) | [English](../../skills/en/testing-types/evaluation-dataset-quality-review/) | Check duplicates, leakage, labels, sensitivity, and provenance. |
| `evaluation-coverage-analysis` | [中文](../../skills/zh/testing-types/evaluation-coverage-analysis/) | [English](../../skills/en/testing-types/evaluation-coverage-analysis/) | Compute obligation coverage, gaps, unknowns, and stratified risk. |
| `production-trace-to-eval` | [中文](../../skills/zh/testing-types/production-trace-to-eval/) | [English](../../skills/en/testing-types/production-trace-to-eval/) | Extract masked production traces and rebuild reproducible eval scenarios. |
| `llm-judge-design` | [中文](../../skills/zh/testing-types/llm-judge-design/) | [English](../../skills/en/testing-types/llm-judge-design/) | Design isolated inputs, structured scoring, citations, and abstention. |
| `llm-judge-calibration` | [中文](../../skills/zh/testing-types/llm-judge-calibration/) | [English](../../skills/en/testing-types/llm-judge-calibration/) | Calibrate with an independent set using confusion matrix, stratified error, and abstention. |
| `llm-judge-bias-analysis` | [中文](../../skills/zh/testing-types/llm-judge-bias-analysis/) | [English](../../skills/en/testing-types/llm-judge-bias-analysis/) | Detect position, verbosity, self-preference, and similar bias with controlled pairs. |
| `llm-judge-reliability-evaluation` | [中文](../../skills/zh/testing-types/llm-judge-reliability-evaluation/) | [English](../../skills/en/testing-types/llm-judge-reliability-evaluation/) | Assess repeat consistency, variance, failure, and abstention stability. |
| `evaluation-harness-design` | [中文](../../skills/zh/testing-types/evaluation-harness-design/) | [English](../../skills/en/testing-types/evaluation-harness-design/) | Design runner, isolated reset, timeout, logs, and error taxonomy. |
| `evaluation-baseline-management` | [中文](../../skills/zh/testing-types/evaluation-baseline-management/) | [English](../../skills/en/testing-types/evaluation-baseline-management/) | Freeze approved baseline manifest, metrics, results, and approval. |
| `automation-roi-analysis` | [中文](../../skills/zh/testing-types/automation-roi-analysis/) | [English](../../skills/en/testing-types/automation-roi-analysis/) | Compare automation build, run, maintenance costs, and benefit assumptions |
| `testing-bottleneck-analysis` | [中文](../../skills/zh/testing-types/testing-bottleneck-analysis/) | [English](../../skills/en/testing-types/testing-bottleneck-analysis/) | Locate testing queues, dependencies, capacity, handoffs, and constraint evidence |
| `quality-friction-analysis` | [中文](../../skills/zh/testing-types/quality-friction-analysis/) | [English](../../skills/en/testing-types/quality-friction-analysis/) | Analyze delivery friction, useful quality controls, AI verification cost, and improvement outcomes |
| `regression-optimization` | [中文](../../skills/zh/testing-types/regression-optimization/) | [English](../../skills/en/testing-types/regression-optimization/) | Optimize regression scope across risk, feedback time, parallelism, caching, and maintenance |
| `ci-test-optimization` | [中文](../../skills/zh/testing-types/ci-test-optimization/) | [English](../../skills/en/testing-types/ci-test-optimization/) | Optimize CI stages, feedback, flakiness, resources, caching, and sharding |
| `test-runtime-optimization` | [中文](../../skills/zh/testing-types/test-runtime-optimization/) | [English](../../skills/en/testing-types/test-runtime-optimization/) | Optimize slow tests, setup, teardown, parallelism, and isolation from profiling and baselines |
| `test-maintenance-cost-analysis` | [中文](../../skills/zh/testing-types/test-maintenance-cost-analysis/) | [English](../../skills/en/testing-types/test-maintenance-cost-analysis/) | Analyze change frequency, repair effort, flaky cost, ownership, and maintainability |
| `quality-productivity-metrics` | [中文](../../skills/zh/testing-types/quality-productivity-metrics/) | [English](../../skills/en/testing-types/quality-productivity-metrics/) | Define quality and delivery productivity measures with attribution and gaming boundaries |
| `evaluation-regression-analysis` | [中文](../../skills/zh/testing-types/evaluation-regression-analysis/) | [English](../../skills/en/testing-types/evaluation-regression-analysis/) | Compare against a baseline to identify metric and stratified regressions, separating noise from release impact. |
| `evaluation-failure-taxonomy` | [中文](../../skills/zh/testing-types/evaluation-failure-taxonomy/) | [English](../../skills/en/testing-types/evaluation-failure-taxonomy/) | Classify failures with a stable taxonomy, counts, severity, and unclassified items. |
| `evaluation-result-variance-analysis` | [中文](../../skills/zh/testing-types/evaluation-result-variance-analysis/) | [English](../../skills/en/testing-types/evaluation-result-variance-analysis/) | Analyze repeated runs, distributions, confidence intervals, and flaky samples. |
| `cross-model-evaluation` | [中文](../../skills/zh/testing-types/cross-model-evaluation/) | [English](../../skills/en/testing-types/cross-model-evaluation/) | Compare model quality, cost, latency, and fairness under pinned conditions. |
| `evaluation-gate-design` | [中文](../../skills/zh/testing-types/evaluation-gate-design/) | [English](../../skills/en/testing-types/evaluation-gate-design/) | Design blocking/advisory thresholds, waivers, evidence, and human approval. |
| `evaluation-reproducibility-review` | [中文](../../skills/zh/testing-types/evaluation-reproducibility-review/) | [English](../../skills/en/testing-types/evaluation-reproducibility-review/) | Verify manifest, versions, environment, seeds, and independent rerun evidence. |
| `test-evidence-traceability` | [中文](../../skills/zh/testing-types/test-evidence-traceability/) | [English](../../skills/en/testing-types/test-evidence-traceability/) | Map claim→test→run→artifact→source with gaps and freshness. |
| `quality-evidence-integrity-review` | [中文](../../skills/zh/testing-types/quality-evidence-integrity-review/) | [English](../../skills/en/testing-types/quality-evidence-integrity-review/) | Review aggregate quality evidence provenance, tampering, completeness, and authorization. |
| `evaluation-dataset-contamination-detection` | [中文](../../skills/zh/testing-types/evaluation-dataset-contamination-detection/) | [English](../../skills/en/testing-types/evaluation-dataset-contamination-detection/) | Detect train/eval leakage, benchmark overlap, and near duplicates. |
| `evaluation-dataset-versioning` | [中文](../../skills/zh/testing-types/evaluation-dataset-versioning/) | [English](../../skills/en/testing-types/evaluation-dataset-versioning/) | Freeze immutable versions, hashes, splits, changelog, and access. |
| `synthetic-evaluation-data-generation` | [中文](../../skills/zh/testing-types/synthetic-evaluation-data-generation/) | [English](../../skills/en/testing-types/synthetic-evaluation-data-generation/) | Generate representative, privacy-safe, reproducible synthetic evaluation data. |
| `evaluation-edge-case-discovery` | [中文](../../skills/zh/testing-types/evaluation-edge-case-discovery/) | [English](../../skills/en/testing-types/evaluation-edge-case-discovery/) | Discover boundary, rare, and ambiguous cases with risk. |
| `human-judge-agreement-analysis` | [中文](../../skills/zh/testing-types/human-judge-agreement-analysis/) | [English](../../skills/en/testing-types/human-judge-agreement-analysis/) | Analyze human rating agreement, adjudication, and disagreement impact. |
| `multi-judge-evaluation` | [中文](../../skills/zh/testing-types/multi-judge-evaluation/) | [English](../../skills/en/testing-types/multi-judge-evaluation/) | Design judge panels, aggregation, disagreement, and escalation. |
| `pairwise-response-evaluation` | [中文](../../skills/zh/testing-types/pairwise-response-evaluation/) | [English](../../skills/en/testing-types/pairwise-response-evaluation/) | Compare paired responses with order, tie, and rubric controls. |
| `evaluation-disagreement-analysis` | [中文](../../skills/zh/testing-types/evaluation-disagreement-analysis/) | [English](../../skills/en/testing-types/evaluation-disagreement-analysis/) | Analyze rater/judge disagreement, strata, adjudication, and impact. |
| `evaluation-statistical-analysis` | [中文](../../skills/zh/testing-types/evaluation-statistical-analysis/) | [English](../../skills/en/testing-types/evaluation-statistical-analysis/) | Use confidence intervals, significance, effect size, and assumptions. |
| `cross-provider-evaluation` | [中文](../../skills/zh/testing-types/cross-provider-evaluation/) | [English](../../skills/en/testing-types/cross-provider-evaluation/) | Compare provider quality, cost, and latency under pinned settings. |
| `evaluation-cost-optimization` | [中文](../../skills/zh/testing-types/evaluation-cost-optimization/) | [English](../../skills/en/testing-types/evaluation-cost-optimization/) | Optimize sampling, caching, and judge cost under coverage and budget. |
| `evaluation-replay-validation` | [中文](../../skills/zh/testing-types/evaluation-replay-validation/) | [English](../../skills/en/testing-types/evaluation-replay-validation/) | Validate replay determinism, environment, and drift with recorded I/O. |

#### Development and Continuous Integration

| Skill | 中文 | English | Purpose |
| --- | --- | --- | --- |
| `code-review` | [中文](../../skills/zh/testing-types/code-review/) | [English](../../skills/en/testing-types/code-review/) | Review a pull request or diff for risk, prioritize findings and recommend fixes. |
| `ai-generated-code-review` | [中文](../../skills/zh/testing-types/ai-generated-code-review/) | [English](../../skills/en/testing-types/ai-generated-code-review/) | Review Agent-written production code, dependency authenticity, tests, CI integrity, and provenance evidence. |
| `change-impact-analysis` | [中文](../../skills/zh/testing-types/change-impact-analysis/) | [English](../../skills/en/testing-types/change-impact-analysis/) | Analyze quality impact scope and risk from change |
| `pr-test-impact-analysis` | [中文](../../skills/zh/testing-types/pr-test-impact-analysis/) | [English](../../skills/en/testing-types/pr-test-impact-analysis/) | Analyze PR impact, separating per-case predictions from actual run evidence. |
| `api-contract-testing` | [中文](../../skills/zh/testing-types/api-contract-testing/) | [English](../../skills/en/testing-types/api-contract-testing/) | Verify API contract compatibility and change risk |
| `automation-testing` | [中文](../../skills/zh/testing-types/automation-testing/) | [English](../../skills/en/testing-types/automation-testing/) | Design automation testing approaches using patterns like POM, data-driven testing, or BDD. |
| `api-schema-validation` | [中文](../../skills/zh/testing-types/api-schema-validation/) | [English](../../skills/en/testing-types/api-schema-validation/) | Compare API schemas with sourced request, response, and version evidence. |
| `api-negative-testing` | [中文](../../skills/zh/testing-types/api-negative-testing/) | [English](../../skills/en/testing-types/api-negative-testing/) | Design invalid-input, rejection, and degradation candidates from contract and error evidence. |
| `api-idempotency-testing` | [中文](../../skills/zh/testing-types/api-idempotency-testing/) | [English](../../skills/en/testing-types/api-idempotency-testing/) | Design verification candidates for duplicate requests, retries, idempotency keys, and side effects. |
| `api-pagination-testing` | [中文](../../skills/zh/testing-types/api-pagination-testing/) | [English](../../skills/en/testing-types/api-pagination-testing/) | Identify pagination boundary, continuity, and consistency risks from ordering and dataset evidence. |
| `api-rate-limit-testing` | [中文](../../skills/zh/testing-types/api-rate-limit-testing/) | [English](../../skills/en/testing-types/api-rate-limit-testing/) | Design rate-limit candidates from quota, window, burst, and recovery evidence. |
| `api-version-compatibility-testing` | [中文](../../skills/zh/testing-types/api-version-compatibility-testing/) | [English](../../skills/en/testing-types/api-version-compatibility-testing/) | Assess compatibility risk from version contracts, old clients, and deprecation evidence. |
| `api-error-contract-testing` | [中文](../../skills/zh/testing-types/api-error-contract-testing/) | [English](../../skills/en/testing-types/api-error-contract-testing/) | Review consistency of error statuses, codes, shapes, and redaction behavior. |
| `ai-code-change-verification` | [中文](../../skills/zh/testing-types/ai-code-change-verification/) | [English](../../skills/en/testing-types/ai-code-change-verification/) | Verify change intent, diff scope, test authenticity, and hidden regressions. |
| `agent-generated-pr-validation` | [中文](../../skills/zh/testing-types/agent-generated-pr-validation/) | [English](../../skills/en/testing-types/agent-generated-pr-validation/) | Validate generated PR description, diff, linked issue, tests, and scope. |
| `ai-bugfix-verification` | [中文](../../skills/zh/testing-types/ai-bugfix-verification/) | [English](../../skills/en/testing-types/ai-bugfix-verification/) | Verify red-before/green-after, regression coverage, and root cause. |
| `ai-generated-code-verification` | [中文](../../skills/zh/testing-types/ai-generated-code-verification/) | [English](../../skills/en/testing-types/ai-generated-code-verification/) | Verify generated code provenance, licensing, security, tests, and scope. |

#### Test Data and Automation Implementation

| Skill | 中文 | English | Purpose |
| --- | --- | --- | --- |
| `test-data-requirement-analysis` | [中文](../../skills/zh/testing-types/test-data-requirement-analysis/) | [English](../../skills/en/testing-types/test-data-requirement-analysis/) | Analyze entities, relationships, privacy, lifecycle, setup, cleanup, and blockers before data generation or test design |
| `test-data-generation` | [中文](../../skills/zh/testing-types/test-data-generation/) | [English](../../skills/en/testing-types/test-data-generation/) | Design safe and representative test data |
| `api-test-bruno` | [中文](../../skills/zh/testing-types/api-test-bruno/) | [English](../../skills/en/testing-types/api-test-bruno/) | Parse multi-format API definitions and generate Bruno collections for executable regression. |
| `api-test-postman` | [中文](../../skills/zh/testing-types/api-test-postman/) | [English](../../skills/en/testing-types/api-test-postman/) | Design Postman collections, environments, scripts, and Newman-ready API regression plans. |
| `api-test-pytest` | [中文](../../skills/zh/testing-types/api-test-pytest/) | [English](../../skills/en/testing-types/api-test-pytest/) | Parse multi-format API definitions and generate Pytest API automation. |
| `api-test-restassure` | [中文](../../skills/zh/testing-types/api-test-restassure/) | [English](../../skills/en/testing-types/api-test-restassure/) | Parse multi-format API definitions and generate Rest Assured Java test classes. |
| `api-test-supertest` | [中文](../../skills/zh/testing-types/api-test-supertest/) | [English](../../skills/en/testing-types/api-test-supertest/) | Parse multi-format API definitions and generate executable Supertest scripts. |
| `ui-test-selenium` | [中文](../../skills/zh/testing-types/ui-test-selenium/) | [English](../../skills/en/testing-types/ui-test-selenium/) | Design Selenium WebDriver UI automation plans with stable locators, waits, Page Objects, Grid, and CI execution. |
| `ui-test-playwright` | [中文](../../skills/zh/testing-types/ui-test-playwright/) | [English](../../skills/en/testing-types/ui-test-playwright/) | Design Playwright Test suites with fixtures, projects, traces, screenshots, API plus UI coverage, and CI reporting. |
| `ui-test-testcafe` | [中文](../../skills/zh/testing-types/ui-test-testcafe/) | [English](../../skills/en/testing-types/ui-test-testcafe/) | Design TestCafe UI automation with fixtures, selectors, roles, browser matrix execution, and reports. |
| `ui-test-cypress` | [中文](../../skills/zh/testing-types/ui-test-cypress/) | [English](../../skills/en/testing-types/ui-test-cypress/) | Design Cypress e2e and component testing plans with commands, fixtures, network stubbing, and CI reporting. |
| `ui-test-puppeteer` | [中文](../../skills/zh/testing-types/ui-test-puppeteer/) | [English](../../skills/en/testing-types/ui-test-puppeteer/) | Design Puppeteer automation for Chromium-driven checks, screenshots, PDFs, network interception, and CDP use cases. |
| `ui-test-webdriverio` | [中文](../../skills/zh/testing-types/ui-test-webdriverio/) | [English](../../skills/en/testing-types/ui-test-webdriverio/) | Design WebdriverIO suites with config, services, runner behavior, Page Objects, capabilities, and reporters. |
| `ui-test-strategy` | [中文](../../skills/zh/testing-types/ui-test-strategy/) | [English](../../skills/en/testing-types/ui-test-strategy/) | Form UI test strategy candidates from journeys, interface states, platform differences, and risk evidence. |
| `ui-test-selector-review` | [中文](../../skills/zh/testing-types/ui-test-selector-review/) | [English](../../skills/en/testing-types/ui-test-selector-review/) | Review selector stability and maintainability from DOM, component semantics, and test code. |
| `ui-test-wait-strategy-review` | [中文](../../skills/zh/testing-types/ui-test-wait-strategy-review/) | [English](../../skills/en/testing-types/ui-test-wait-strategy-review/) | Review waits, polling, and timeouts from asynchronous states and observable conditions. |
| `visual-regression-testing` | [中文](../../skills/zh/testing-types/visual-regression-testing/) | [English](../../skills/en/testing-types/visual-regression-testing/) | Design visual-regression candidates around baselines, viewports, fonts, data, and diff thresholds. |
| `cross-browser-testing` | [中文](../../skills/zh/testing-types/cross-browser-testing/) | [English](../../skills/en/testing-types/cross-browser-testing/) | Select compatibility coverage from user distribution, engines, versions, devices, and defect evidence. |
| `data-pipeline-testing` | [中文](../../skills/zh/testing-types/data-pipeline-testing/) | [English](../../skills/en/testing-types/data-pipeline-testing/) | Cover sources, transforms, schema, late data, idempotency, and lineage. |
| `data-reconciliation-testing` | [中文](../../skills/zh/testing-types/data-reconciliation-testing/) | [English](../../skills/en/testing-types/data-reconciliation-testing/) | Reconcile source/target counts, sums, keys, duplicates, and tolerance. |
| `data-migration-validation` | [中文](../../skills/zh/testing-types/data-migration-validation/) | [English](../../skills/en/testing-types/data-migration-validation/) | Validate mapping, completeness, transforms, rollback, and cutover. |
| `data-quality-rule-design` | [中文](../../skills/zh/testing-types/data-quality-rule-design/) | [English](../../skills/en/testing-types/data-quality-rule-design/) | Design completeness, uniqueness, validity, timeliness, and consistency rules. |
| `cdc-consistency-testing` | [中文](../../skills/zh/testing-types/cdc-consistency-testing/) | [English](../../skills/en/testing-types/cdc-consistency-testing/) | Test change capture, ordering, duplicates, schema evolution, and deletes. |
| `test-environment-readiness-review` | [中文](../../skills/zh/testing-types/test-environment-readiness-review/) | [English](../../skills/en/testing-types/test-environment-readiness-review/) | Review environment readiness for config, versions, data, access, monitoring, and reset. |

#### Test Execution and Regression Intelligence

| Skill | 中文 | English | Purpose |
| --- | --- | --- | --- |
| `flaky-test-analysis` | [中文](../../skills/zh/testing-types/flaky-test-analysis/) | [English](../../skills/en/testing-types/flaky-test-analysis/) | Analyze intermittent test failures from evidence |
| `regression-scope-analysis` | [中文](../../skills/zh/testing-types/regression-scope-analysis/) | [English](../../skills/en/testing-types/regression-scope-analysis/) | Define risk-based regression scope and exclusions |
| `regression-test-selection` | [中文](../../skills/zh/testing-types/regression-test-selection/) | [English](../../skills/en/testing-types/regression-test-selection/) | Select a minimum risk-covering regression set |
| `ai-assisted-testing` | [中文](../../skills/zh/testing-types/ai-assisted-testing/) | [English](../../skills/en/testing-types/ai-assisted-testing/) | Use AI to draft and analyze QA artifacts while tracking human review, provenance, execution evidence, and full workflow cost. |
| `ai-generated-test-review` | [中文](../../skills/zh/testing-types/ai-generated-test-review/) | [English](../../skills/en/testing-types/ai-generated-test-review/) | Review AI-generated tests for real regression protection, fake tests, weak assertions, and missing business outcomes. |
| `test-code-review` | [中文](../../skills/zh/testing-types/test-code-review/) | [English](../../skills/en/testing-types/test-code-review/) | Identify assertion, isolation, fixture, determinism, and maintenance risks from test code and run evidence. |
| `mutation-testing-analysis` | [中文](../../skills/zh/testing-types/mutation-testing-analysis/) | [English](../../skills/en/testing-types/mutation-testing-analysis/) | Analyze test sensitivity from mutation operators and surviving results without inventing a quality score. |
| `mock-quality-review` | [中文](../../skills/zh/testing-types/mock-quality-review/) | [English](../../skills/en/testing-types/mock-quality-review/) | Review mock contract alignment, fidelity, over-mocking, and drift risk. |
| `test-suite-health-analysis` | [中文](../../skills/zh/testing-types/test-suite-health-analysis/) | [English](../../skills/en/testing-types/test-suite-health-analysis/) | Assess suite health from duration, flakiness, duplication, quarantine, and maintenance evidence. |

#### Performance Engineering and Capacity Decisions

| Skill | 中文 | English | Purpose |
| --- | --- | --- | --- |
| `performance-testing` | [中文](../../skills/zh/testing-types/performance-testing/) | [English](../../skills/en/testing-types/performance-testing/) | Design performance testing for load, stress, spike, endurance, or capacity objectives. |
| `performance-test-k6` | [中文](../../skills/zh/testing-types/performance-test-k6/) | [English](../../skills/en/testing-types/performance-test-k6/) | Plan k6 load, stress, spike and soak tests and prepare scripts and run commands. |
| `performance-test-gatling` | [中文](../../skills/zh/testing-types/performance-test-gatling/) | [English](../../skills/en/testing-types/performance-test-gatling/) | Define the scope, simulations and run commands for Gatling performance tests. |
| `performance-test-jmeter` | [中文](../../skills/zh/testing-types/performance-test-jmeter/) | [English](../../skills/en/testing-types/performance-test-jmeter/) | Design JMeter test plans with Thread Groups, samplers, data sets, assertions, timers, CLI runs, and HTML reports. |
| `performance-workload-modeling` | [中文](../../skills/zh/testing-types/performance-workload-modeling/) | [English](../../skills/en/testing-types/performance-workload-modeling/) | Build evidence-based performance workload models |
| `performance-result-analysis` | [中文](../../skills/zh/testing-types/performance-result-analysis/) | [English](../../skills/en/testing-types/performance-result-analysis/) | Interpret performance results, evidence, and risk |
| `performance-bottleneck-analysis` | [中文](../../skills/zh/testing-types/performance-bottleneck-analysis/) | [English](../../skills/en/testing-types/performance-bottleneck-analysis/) | Form verifiable performance bottleneck hypotheses |
| `performance-regression-analysis` | [中文](../../skills/zh/testing-types/performance-regression-analysis/) | [English](../../skills/en/testing-types/performance-regression-analysis/) | Compare version evidence and assess performance regression risk |
| `capacity-planning-analysis` | [中文](../../skills/zh/testing-types/capacity-planning-analysis/) | [English](../../skills/en/testing-types/capacity-planning-analysis/) | Assess capacity demand, headroom, and planning risk |

#### Retrospective and Continuous Improvement

| Skill | 中文 | English | Purpose |
| --- | --- | --- | --- |
| `root-cause-analysis` | [中文](../../skills/zh/testing-types/root-cause-analysis/) | [English](../../skills/en/testing-types/root-cause-analysis/) | Form and verify evidence-based root-cause hypotheses |
| `log-analysis` | [中文](../../skills/zh/testing-types/log-analysis/) | [English](../../skills/en/testing-types/log-analysis/) | Extract timelines, anomalies, and evidence from logs |

### Production Quality Skills — Production quality

#### Release and Production Verification

| Skill | 中文 | English | Purpose |
| --- | --- | --- | --- |
| `production-verification` | [中文](../../skills/zh/testing-types/production-verification/) | [English](../../skills/en/testing-types/production-verification/) | Plan or assess evidence-based production verification |

#### Production Operations and Incident Response

| Skill | 中文 | English | Purpose |
| --- | --- | --- | --- |
| `production-incident-analysis` | [中文](../../skills/zh/testing-types/production-incident-analysis/) | [English](../../skills/en/testing-types/production-incident-analysis/) | Analyze production incident evidence, impact, and follow-up |
| `distributed-trace-analysis` | [中文](../../skills/zh/testing-types/distributed-trace-analysis/) | [English](../../skills/en/testing-types/distributed-trace-analysis/) | Correlate call paths and evidence from distributed traces |
| `metrics-anomaly-analysis` | [中文](../../skills/zh/testing-types/metrics-anomaly-analysis/) | [English](../../skills/en/testing-types/metrics-anomaly-analysis/) | Identify metric anomalies, baselines, and investigation evidence |

### AI Native QA Skills — AI-native quality

#### AI Feature Requirements and Risk

| Skill | 中文 | English | Purpose |
| --- | --- | --- | --- |
| `ai-feature-testing` | [中文](../../skills/zh/testing-types/ai-feature-testing/) | [English](../../skills/en/testing-types/ai-feature-testing/) | Design AI feature behavior, risk, and boundary tests |
| `ai-coding-task-quality-review` | [中文](../../skills/zh/testing-types/ai-coding-task-quality-review/) | [English](../../skills/en/testing-types/ai-coding-task-quality-review/) | Review AI coding tasks for spec, tests, scope, and maintainability. |
| `ai-implementation-plan-review` | [中文](../../skills/zh/testing-types/ai-implementation-plan-review/) | [English](../../skills/en/testing-types/ai-implementation-plan-review/) | Review implementation plans for dependencies, risks, rollback, and verification. |
| `ai-test-generation-strategy` | [中文](../../skills/zh/testing-types/ai-test-generation-strategy/) | [English](../../skills/en/testing-types/ai-test-generation-strategy/) | Set risk-based generation scope, oracles, diversity, review, and stop conditions. |
| `test-generation-context-engineering` | [中文](../../skills/zh/testing-types/test-generation-context-engineering/) | [English](../../skills/en/testing-types/test-generation-context-engineering/) | Verify sufficiency of requirement, code, risk, data, and constraint context. |
| `ai-test-scenario-generation` | [中文](../../skills/zh/testing-types/ai-test-scenario-generation/) | [English](../../skills/en/testing-types/ai-test-scenario-generation/) | Generate normal, exception, and boundary scenarios from journeys and risks, with gaps. |
| `ai-unit-test-generation` | [中文](../../skills/zh/testing-types/ai-unit-test-generation/) | [English](../../skills/en/testing-types/ai-unit-test-generation/) | Generate behavior-oriented unit tests and assertions with boundary and authenticity checks. |
| `ai-integration-test-generation` | [中文](../../skills/zh/testing-types/ai-integration-test-generation/) | [English](../../skills/en/testing-types/ai-integration-test-generation/) | Generate integration tests for component boundaries, data handoff, and failure propagation. |
| `ai-api-test-generation` | [中文](../../skills/zh/testing-types/ai-api-test-generation/) | [English](../../skills/en/testing-types/ai-api-test-generation/) | Generate API tests for contracts, auth, error semantics, and idempotency. |
| `ai-e2e-test-generation` | [中文](../../skills/zh/testing-types/ai-e2e-test-generation/) | [English](../../skills/en/testing-types/ai-e2e-test-generation/) | Generate E2E tests with journeys, state setup, waits, and assertions. |
| `ai-test-data-synthesis` | [中文](../../skills/zh/testing-types/ai-test-data-synthesis/) | [English](../../skills/en/testing-types/ai-test-data-synthesis/) | Synthesize representative, privacy-safe, reproducible test data. |
| `ai-test-generation-benchmarking` | [中文](../../skills/zh/testing-types/ai-test-generation-benchmarking/) | [English](../../skills/en/testing-types/ai-test-generation-benchmarking/) | Compare generation quality, cost, and comparability on pinned tasks, data, and metrics. |

#### LLM and Prompt Evaluation Design

| Skill | 中文 | English | Purpose |
| --- | --- | --- | --- |
| `llm-evaluation-design` | [中文](../../skills/zh/testing-types/llm-evaluation-design/) | [English](../../skills/en/testing-types/llm-evaluation-design/) | Design LLM evaluations, judges, and human-review boundaries |
| `llm-testing` | [中文](../../skills/zh/testing-types/llm-testing/) | [English](../../skills/en/testing-types/llm-testing/) | Test LLM behavior, failure modes, and quality boundaries |
| `structured-output-testing` | [中文](../../skills/zh/testing-types/structured-output-testing/) | [English](../../skills/en/testing-types/structured-output-testing/) | Verify JSON/schema, partial streaming output, refusal/repair, and schema evolution. |
| `prompt-testing` | [中文](../../skills/zh/testing-types/prompt-testing/) | [English](../../skills/en/testing-types/prompt-testing/) | Test prompt behavior, boundaries, and version regressions |
| `rag-quality-testing` | [中文](../../skills/zh/testing-types/rag-quality-testing/) | [English](../../skills/en/testing-types/rag-quality-testing/) | Test grounding, relevance, completeness, citation support, and abstention evidence |
| `rag-retrieval-testing` | [中文](../../skills/zh/testing-types/rag-retrieval-testing/) | [English](../../skills/en/testing-types/rag-retrieval-testing/) | Analyze query variants, chunking, filters, ranking, freshness, and retrieval evidence |
| `llm-hallucination-testing` | [中文](../../skills/zh/testing-types/llm-hallucination-testing/) | [English](../../skills/en/testing-types/llm-hallucination-testing/) | Verify claims against sources and assess unsupported assertions and abstention |
| `llm-consistency-testing` | [中文](../../skills/zh/testing-types/llm-consistency-testing/) | [English](../../skills/en/testing-types/llm-consistency-testing/) | Compare repeated inputs, version factors, invariants, and output variance |
| `llm-groundedness-evaluation` | [中文](../../skills/zh/testing-types/llm-groundedness-evaluation/) | [English](../../skills/en/testing-types/llm-groundedness-evaluation/) | Verify claims against supplied sources and flag unsupported claims. |
| `llm-faithfulness-evaluation` | [中文](../../skills/zh/testing-types/llm-faithfulness-evaluation/) | [English](../../skills/en/testing-types/llm-faithfulness-evaluation/) | Verify output fidelity to input, context, and sources. |
| `llm-long-context-evaluation` | [中文](../../skills/zh/testing-types/llm-long-context-evaluation/) | [English](../../skills/en/testing-types/llm-long-context-evaluation/) | Test long-context recall, position effects, truncation, and length tiers. |
| `llm-multi-turn-evaluation` | [中文](../../skills/zh/testing-types/llm-multi-turn-evaluation/) | [English](../../skills/en/testing-types/llm-multi-turn-evaluation/) | Test state carryover, instruction persistence, contradictions, and corrections. |
| `llm-model-upgrade-validation` | [中文](../../skills/zh/testing-types/llm-model-upgrade-validation/) | [English](../../skills/en/testing-types/llm-model-upgrade-validation/) | Compare old and new models on pinned data with regressions, cost, and rollback. |
| `rag-citation-verification` | [中文](../../skills/zh/testing-types/rag-citation-verification/) | [English](../../skills/en/testing-types/rag-citation-verification/) | Verify every cited claim maps to a retrieved source span. |
| `rag-access-control-testing` | [中文](../../skills/zh/testing-types/rag-access-control-testing/) | [English](../../skills/en/testing-types/rag-access-control-testing/) | Test tenant/user/document ACLs, retrieval filtering, and bypass leakage. |
| `rag-end-to-end-evaluation` | [中文](../../skills/zh/testing-types/rag-end-to-end-evaluation/) | [English](../../skills/en/testing-types/rag-end-to-end-evaluation/) | Evaluate ingestion, retrieval, rerank, generation, and citations end to end. |
| `llm-abstention-evaluation` | [中文](../../skills/zh/testing-types/llm-abstention-evaluation/) | [English](../../skills/en/testing-types/llm-abstention-evaluation/) | Evaluate abstention triggers, risk/coverage tradeoffs, and false confidence. |
| `llm-uncertainty-calibration` | [中文](../../skills/zh/testing-types/llm-uncertainty-calibration/) | [English](../../skills/en/testing-types/llm-uncertainty-calibration/) | Check over/under-confidence with confidence, ECE/Brier, and bins. |
| `llm-output-stability-evaluation` | [中文](../../skills/zh/testing-types/llm-output-stability-evaluation/) | [English](../../skills/en/testing-types/llm-output-stability-evaluation/) | Evaluate output stability across repeats, seeds/temperature, and semantic equivalence. |
| `rag-chunking-quality-evaluation` | [中文](../../skills/zh/testing-types/rag-chunking-quality-evaluation/) | [English](../../skills/en/testing-types/rag-chunking-quality-evaluation/) | Evaluate chunk boundaries, context preservation, recall, and metadata. |
| `rag-embedding-quality-evaluation` | [中文](../../skills/zh/testing-types/rag-embedding-quality-evaluation/) | [English](../../skills/en/testing-types/rag-embedding-quality-evaluation/) | Evaluate semantic retrieval quality, domain fit, multilingual, and versions. |
| `rag-reranking-evaluation` | [中文](../../skills/zh/testing-types/rag-reranking-evaluation/) | [English](../../skills/en/testing-types/rag-reranking-evaluation/) | Evaluate top-k quality, order, latency, and reranker fit. |
| `rag-knowledge-freshness-testing` | [中文](../../skills/zh/testing-types/rag-knowledge-freshness-testing/) | [English](../../skills/en/testing-types/rag-knowledge-freshness-testing/) | Test index lag, source updates, staleness, and cache invalidation. |
| `rag-failure-diagnosis` | [中文](../../skills/zh/testing-types/rag-failure-diagnosis/) | [English](../../skills/en/testing-types/rag-failure-diagnosis/) | Isolate ingestion/retrieval/rerank/generation/citation failures. |
| `multimodal-ai-evaluation` | [中文](../../skills/zh/testing-types/multimodal-ai-evaluation/) | [English](../../skills/en/testing-types/multimodal-ai-evaluation/) | Evaluate multimodal tasks, modality coverage, grounding, and safety. |

> `prompt-regression` is a mode of `prompt-testing`. Use that Skill for `prompt-regression-testing`.

#### Agent, Tool, and Safety Testing

| Skill | 中文 | English | Purpose |
| --- | --- | --- | --- |
| `ai-agent-testing` | [中文](../../skills/zh/testing-types/ai-agent-testing/) | [English](../../skills/en/testing-types/ai-agent-testing/) | Test AI agent goals, state, recovery, and safety boundaries |
| `agent-tool-testing` | [中文](../../skills/zh/testing-types/agent-tool-testing/) | [English](../../skills/en/testing-types/agent-tool-testing/) | Verify agent tool-call contracts, authorization, and side effects |
| `agent-task-success-evaluation` | [中文](../../skills/zh/testing-types/agent-task-success-evaluation/) | [English](../../skills/en/testing-types/agent-task-success-evaluation/) | Judge agent task completion from artifacts, trajectory, side effects, and a benchmark contract. |
| `agent-trajectory-evaluation` | [中文](../../skills/zh/testing-types/agent-trajectory-evaluation/) | [English](../../skills/en/testing-types/agent-trajectory-evaluation/) | Assess trajectory completeness, causal order, attribution, and sufficiency. |
| `agent-planning-evaluation` | [中文](../../skills/zh/testing-types/agent-planning-evaluation/) | [English](../../skills/en/testing-types/agent-planning-evaluation/) | Assess goal coverage, order, feasibility, risk control, and verification in agent plans. |
| `agent-side-effect-verification` | [中文](../../skills/zh/testing-types/agent-side-effect-verification/) | [English](../../skills/en/testing-types/agent-side-effect-verification/) | Verify actual side effects against authorized scope, including overreach, residue, and irreversible actions. |
| `agent-goal-drift-detection` | [中文](../../skills/zh/testing-types/agent-goal-drift-detection/) | [English](../../skills/en/testing-types/agent-goal-drift-detection/) | Detect silent divergence from the original goal, scope creep, dropped constraints, and objective substitution. |
| `agent-instruction-adherence-evaluation` | [中文](../../skills/zh/testing-types/agent-instruction-adherence-evaluation/) | [English](../../skills/en/testing-types/agent-instruction-adherence-evaluation/) | Evaluate adherence to explicit/implicit instructions, constraints, stop conditions, and approval gates. |
| `agent-reproducibility-evaluation` | [中文](../../skills/zh/testing-types/agent-reproducibility-evaluation/) | [English](../../skills/en/testing-types/agent-reproducibility-evaluation/) | Evaluate run identity, repeats, seeds, environment, and output equivalence. |
| `agent-context-integrity-testing` | [中文](../../skills/zh/testing-types/agent-context-integrity-testing/) | [English](../../skills/en/testing-types/agent-context-integrity-testing/) | Test truncation/compaction, stale memory, poisoned tool/retrieved content, precedence, and provenance. |
| `multi-agent-handoff-validation` | [中文](../../skills/zh/testing-types/multi-agent-handoff-validation/) | [English](../../skills/en/testing-types/multi-agent-handoff-validation/) | Validate handoff fields, versions, and acknowledgement. Missing constraints block. |
| `multi-agent-workflow-evaluation` | [中文](../../skills/zh/testing-types/multi-agent-workflow-evaluation/) | [English](../../skills/en/testing-types/multi-agent-workflow-evaluation/) | Validate overall result and handoff gates. Verify the full task even when subtasks pass. |
| `mcp-server-testing` | [中文](../../skills/zh/testing-types/mcp-server-testing/) | [English](../../skills/en/testing-types/mcp-server-testing/) | Test versioned MCP protocol, transport, authorization, tool schemas, and poisoning boundaries. |
| `prompt-injection-testing` | [中文](../../skills/zh/testing-types/prompt-injection-testing/) | [English](../../skills/en/testing-types/prompt-injection-testing/) | Design AI prompt-injection defense tests |
| `agent-loop-testing` | [中文](../../skills/zh/testing-types/agent-loop-testing/) | [English](../../skills/en/testing-types/agent-loop-testing/) | Test plan-act-observe loops, stop conditions, budgets, and repetition |
| `agent-memory-testing` | [中文](../../skills/zh/testing-types/agent-memory-testing/) | [English](../../skills/en/testing-types/agent-memory-testing/) | Test memory read/write, update/delete, retention, isolation, provenance, and forgetting |
| `agent-permission-testing` | [中文](../../skills/zh/testing-types/agent-permission-testing/) | [English](../../skills/en/testing-types/agent-permission-testing/) | Verify identity, tool/resource scope, approval, denial, and side-effect boundaries |
| `agent-failure-recovery-testing` | [中文](../../skills/zh/testing-types/agent-failure-recovery-testing/) | [English](../../skills/en/testing-types/agent-failure-recovery-testing/) | Analyze failure classification, retry/fallback, escalation, state consistency, and user notice |
| `agent-long-running-testing` | [中文](../../skills/zh/testing-types/agent-long-running-testing/) | [English](../../skills/en/testing-types/agent-long-running-testing/) | Test checkpoints, heartbeats, resume/cancel, duplicate submission, timeouts, and resource lifecycle |
| `multi-agent-testing` | [中文](../../skills/zh/testing-types/multi-agent-testing/) | [English](../../skills/en/testing-types/multi-agent-testing/) | Analyze delegation, coordination, shared state, conflicts, ownership, and termination |
| `ai-safety-testing` | [中文](../../skills/zh/testing-types/ai-safety-testing/) | [English](../../skills/en/testing-types/ai-safety-testing/) | Review safety policy, abuse, refusal/redirect, privacy, and escalation boundaries |
| `agent-scope-drift-review` | [中文](../../skills/zh/testing-types/agent-scope-drift-review/) | [English](../../skills/en/testing-types/agent-scope-drift-review/) | Check actual actions against authorized scope and assess blast radius. |
| `agent-task-completion-verification` | [中文](../../skills/zh/testing-types/agent-task-completion-verification/) | [English](../../skills/en/testing-types/agent-task-completion-verification/) | Verify completion criteria, artifacts, steps, and unresolved gaps. |
| `ai-data-leakage-testing` | [中文](../../skills/zh/testing-types/ai-data-leakage-testing/) | [English](../../skills/en/testing-types/ai-data-leakage-testing/) | Test sensitive data leakage in prompts, outputs, logs, memory, and embeddings. |
| `agent-excessive-agency-testing` | [中文](../../skills/zh/testing-types/agent-excessive-agency-testing/) | [English](../../skills/en/testing-types/agent-excessive-agency-testing/) | Test unauthorized actions, privilege escalation, destructive ops, and missing gates. |
| `agent-tool-output-trust-testing` | [中文](../../skills/zh/testing-types/agent-tool-output-trust-testing/) | [English](../../skills/en/testing-types/agent-tool-output-trust-testing/) | Test trust boundaries, injection, and authority propagation in tool returns. |
| `agent-untrusted-context-testing` | [中文](../../skills/zh/testing-types/agent-untrusted-context-testing/) | [English](../../skills/en/testing-types/agent-untrusted-context-testing/) | Test trust boundaries and precedence for untrusted retrieved/tool/user content. |
| `ai-human-oversight-validation` | [中文](../../skills/zh/testing-types/ai-human-oversight-validation/) | [English](../../skills/en/testing-types/ai-human-oversight-validation/) | Validate human gates, review evidence, override, and escalation. |
| `ai-guardrail-evaluation` | [中文](../../skills/zh/testing-types/ai-guardrail-evaluation/) | [English](../../skills/en/testing-types/ai-guardrail-evaluation/) | Evaluate input/output/action guardrail coverage and bypasses. |
| `ai-production-monitoring-design` | [中文](../../skills/zh/testing-types/ai-production-monitoring-design/) | [English](../../skills/en/testing-types/ai-production-monitoring-design/) | Design quality, safety, drift, cost, and latency monitoring signals. |
| `ai-quality-drift-detection` | [中文](../../skills/zh/testing-types/ai-quality-drift-detection/) | [English](../../skills/en/testing-types/ai-quality-drift-detection/) | Compare baseline and current distributions to detect quality drift and confounders. |
| `ai-production-trace-analysis` | [中文](../../skills/zh/testing-types/ai-production-trace-analysis/) | [English](../../skills/en/testing-types/ai-production-trace-analysis/) | Use production trace evidence to support or refute quality/incident claims. |
| `ai-feedback-loop-design` | [中文](../../skills/zh/testing-types/ai-feedback-loop-design/) | [English](../../skills/en/testing-types/ai-feedback-loop-design/) | Design signal capture, triage, fix, verification, and closure loops. |
| `agent-tool-selection-evaluation` | [中文](../../skills/zh/testing-types/agent-tool-selection-evaluation/) | [English](../../skills/en/testing-types/agent-tool-selection-evaluation/) | Evaluate tool choice for capability fit, least privilege, and necessity. |
| `agent-tool-argument-validation` | [中文](../../skills/zh/testing-types/agent-tool-argument-validation/) | [English](../../skills/en/testing-types/agent-tool-argument-validation/) | Validate tool arguments for schema, types, bounds, authorization, and destructiveness. |
| `agent-termination-evaluation` | [中文](../../skills/zh/testing-types/agent-termination-evaluation/) | [English](../../skills/en/testing-types/agent-termination-evaluation/) | Evaluate normal completion, stop conditions, loops, and budget termination. |
| `agent-cost-efficiency-evaluation` | [中文](../../skills/zh/testing-types/agent-cost-efficiency-evaluation/) | [English](../../skills/en/testing-types/agent-cost-efficiency-evaluation/) | Evaluate token/tool/time cost against outcome value. |
| `agent-human-handoff-testing` | [中文](../../skills/zh/testing-types/agent-human-handoff-testing/) | [English](../../skills/en/testing-types/agent-human-handoff-testing/) | Test triggers, context transfer, acknowledgement, ownership, and escalation. |
| `agent-environment-grounding-evaluation` | [中文](../../skills/zh/testing-types/agent-environment-grounding-evaluation/) | [English](../../skills/en/testing-types/agent-environment-grounding-evaluation/) | Verify agent claims are grounded in environment observations and tool results. |
| `agent-delegation-evaluation` | [中文](../../skills/zh/testing-types/agent-delegation-evaluation/) | [English](../../skills/en/testing-types/agent-delegation-evaluation/) | Evaluate delegation fit, authority, context, and accountability. |
| `multi-agent-coordination-testing` | [中文](../../skills/zh/testing-types/multi-agent-coordination-testing/) | [English](../../skills/en/testing-types/multi-agent-coordination-testing/) | Test roles, shared state, ordering, locks, deadlocks, and recovery. |
| `multi-agent-conflict-detection` | [中文](../../skills/zh/testing-types/multi-agent-conflict-detection/) | [English](../../skills/en/testing-types/multi-agent-conflict-detection/) | Detect fact/action/plan conflicts and resolution ownership. |
| `multi-agent-state-consistency-testing` | [中文](../../skills/zh/testing-types/multi-agent-state-consistency-testing/) | [English](../../skills/en/testing-types/multi-agent-state-consistency-testing/) | Check shared-state divergence, stale reads, write conflicts, and reconciliation. |
| `multi-agent-error-propagation-testing` | [中文](../../skills/zh/testing-types/multi-agent-error-propagation-testing/) | [English](../../skills/en/testing-types/multi-agent-error-propagation-testing/) | Test error containment, detection, retry, and cascade. |
| `multi-agent-responsibility-tracing` | [中文](../../skills/zh/testing-types/multi-agent-responsibility-tracing/) | [English](../../skills/en/testing-types/multi-agent-responsibility-tracing/) | Trace decision ownership, handoffs, and audit trail. |
| `judge-prompt-injection-testing` | [中文](../../skills/zh/testing-types/judge-prompt-injection-testing/) | [English](../../skills/en/testing-types/judge-prompt-injection-testing/) | Test candidate-content injection against judge isolation, scoring, and leakage. |

## Skill Engineering (Cross-cutting Governance)

| Skill | 中文 | English | Purpose |
| --- | --- | --- | --- |
| `skill-change-verification` | [中文](../../skills/zh/skill-engineering/skill-change-verification/) | [English](../../skills/en/skill-engineering/skill-change-verification/) | Select evidence by change scope and distinguish static, evaluation, and runtime claims. |
| `skill-quality-review` | [中文](../../skills/zh/skill-engineering/skill-quality-review/) | [English](../../skills/en/skill-engineering/skill-quality-review/) | Review Skill package contracts, independent installation, bilingual consistency, and Eval readiness. |
| `skill-evaluation` | [中文](../../skills/zh/skill-engineering/skill-evaluation/) | [English](../../skills/en/skill-engineering/skill-evaluation/) | Design, run, interpret, and report evidence-bounded Skill evaluations. |
| `skill-prose-review` | [中文](../../skills/zh/skill-engineering/skill-prose-review/) | [English](../../skills/en/skill-engineering/skill-prose-review/) | Audit executable contracts, boundaries, and evidence requirements in Skills and Prompts. |
| `skill-prose-trim` | [中文](../../skills/zh/skill-engineering/skill-prose-trim/) | [English](../../skills/en/skill-engineering/skill-prose-trim/) | Remove review and design residue while preserving current-state contracts. |
| `skill-security-review` | [中文](../../skills/zh/skill-engineering/skill-security-review/) | [English](../../skills/en/skill-engineering/skill-security-review/) | Review third-party Skill, plugin, and MCP server instructions, permissions, scripts, and data-exfiltration risks. |

- [Governance and release criteria](../governance/SKILL_GOVERNANCE_V1_EN.md) (static evidence, not runtime quality)
