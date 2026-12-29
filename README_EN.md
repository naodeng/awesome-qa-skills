<div align="right"><strong><a href="./README.md">🇨🇳中文</a></strong> | <strong>🇬🇧English</strong></div>

# Awesome QA Skills

A bilingual **QA Agent Skills library for AI-assisted software testing**, with independently installable Skills and reusable QA workflows for Codex, Cursor, Claude Code, Kiro, OpenCode, Trae, and compatible coding agents. It covers requirements analysis, test strategy, test cases, functional/API/UI testing, regression, performance, security, release, and AI, LLM, and agent testing.

Skills provide task guidance, test design, and reusable workflows; actual automated execution depends on the selected Skill, Agent, and target project environment. See [supported AI tools](#supported-ai-tools) for installation methods and validation scope.

![Awesome QA Skills social preview](social-preview.jpg)

[![License: PolyForm Noncommercial 1.0.0](https://img.shields.io/badge/License-PolyForm%20Noncommercial%201.0.0-blue.svg)](./LICENSE)
[![Skills](https://img.shields.io/badge/skills-634%20(zh%2Ben)-0A7EA4)](./docs/catalog/skills-index_EN.md)
[![Workflows](https://img.shields.io/badge/workflows-25-informational)](./skills/en/testing-workflows/)
[![Testing types](https://img.shields.io/badge/testing%20types-286-informational)](./skills/en/testing-types/)
[![Skill engineering](https://img.shields.io/badge/skill%20engineering-6-informational)](./skills/en/skill-engineering/)
[![skills.sh](https://skills.sh/b/naodeng/awesome-qa-skills)](https://skills.sh/naodeng/awesome-qa-skills)

**Online directory:** [https://inaodeng.com/qaskills/](https://inaodeng.com/qaskills/)

**Quick links:** [Find a Skill by task](#find-a-skill-by-task) · [Complete Skill catalog](docs/catalog/skills-index_EN.md) · [Quick start](#quick-start) · [Community-recommended external Skills](#community-recommended-external-skills) · [Installation guide](scripts/INSTALL_SKILLS_EN.md) · [Documentation map](docs/README_EN.md)

**Latest release:** [Latest](https://github.com/naodeng/awesome-qa-skills/releases/latest)

[Governance roadmap](docs/governance/SKILL_GOVERNANCE_ROADMAP_EN.md)

---

## **Website & Autofill Extension (Sponsored)**

[![Apply to jobs in seconds with Zapply.](apply-faster-banner.png)](https://app.zapply.jobs/onboarding/?ref=github-cta-naodeng)

Looking for your next opportunity in QA, software testing, or development?

Zapply helps you simplify the job application process:

- **Autofill applications** in seconds using our Chrome extension.
- **Discover job openings** across technical and other roles.
- **Manage multiple resume profiles** and track your applications in one place.

Spend less time filling out forms and more time preparing for your next opportunity! 🚀

<p align="center">
  <a href="https://app.zapply.jobs/onboarding/?ref=github-cta-naodeng">
    <img src="get-started-button.png" alt="Visit Zapply" width="700">
  </a>
</p>

<p align="right"><sub>Sponsored by Zapply</sub></p>

## What's included

Each language has **317 Skills**, for **634 Skill directories** across Chinese and English:

| Category | Count | Coverage |
| --- | ---: | --- |
| Testing workflows | 25 per language | Routing, requirement-to-test, PR review, change regression, iteration and release workflows, and quality perspectives |
| Testing types | 286 per language | Requirements and strategy, test cases, functional/API/UI, regression, performance, security, production quality, and AI/LLM/agent testing |
| Skill Engineering | 6 per language | Skill review, evaluation, change verification, and prose review |

Each Skill is an independently installable directory with a `SKILL.md`, primary prompt, and tool metadata; some also include examples, templates, scripts, and evaluation cases.

## Find a Skill by task

Skill names are shared canonical names across Chinese and English. Browse the [complete Skill catalog](docs/catalog/skills-index_EN.md) for every Skill and its purpose.

| What you need to do | Skills to start with |
| --- | --- |
| Analyze requirements or plan test strategy | [Requirements analysis](skills/en/testing-types/requirements-analysis/) · [Acceptance criteria review](skills/en/testing-types/acceptance-criteria-review/) · [Test strategy](skills/en/testing-types/test-strategy/) · [One-page test strategy](skills/en/testing-types/one-page-test-strategy/) |
| Write or review test cases | [Test case writing](skills/en/testing-types/test-case-writing/) · [Test case review](skills/en/testing-types/test-case-reviewer/) |
| Import or find existing test cases | [Test case importer](skills/en/testing-types/test-case-importer/) · [Test case retrieval](skills/en/testing-types/test-case-retrieval/) |
| Test APIs or browser UIs | [API testing](skills/en/testing-types/api-testing/) · [Playwright UI automation testing](skills/en/testing-types/ui-test-playwright/) |
| Select regression tests for a code change | [Regression test selection](skills/en/testing-types/regression-test-selection/) |
| Design performance tests or use k6 | [Performance testing](skills/en/testing-types/performance-testing/) · [k6 performance testing](skills/en/testing-types/performance-test-k6/) |
| Review security risks or prompt injection | [Security testing](skills/en/testing-types/security-testing/) · [Prompt injection testing](skills/en/testing-types/prompt-injection-testing/) |
| Evaluate LLMs or AI agents | [LLM testing](skills/en/testing-types/llm-testing/) · [AI agent testing](skills/en/testing-types/ai-agent-testing/) |
| Develop with TDD and record test evidence | [TDD quality workflow](skills/en/testing-workflows/tdd-quality-workflow/) |
| Prepare a release or verify production | [Release testing workflow](skills/en/testing-workflows/release-testing-workflow/) · [Production verification](skills/en/testing-types/production-verification/) |

Not sure where to start? Use [discover-testing](skills/en/testing-workflows/discover-testing/).

## Quick start

Use `npx skills` with Node.js and `npx` installed. Choose the command for your preferred language.

### Install one English Skill

```bash
npx skills add naodeng/awesome-qa-skills --skill functional-testing
```

### Install one Chinese Skill

```bash
npx skills add https://github.com/naodeng/awesome-qa-skills/tree/main/skills/zh --skill functional-testing
```

See the [installation guide](scripts/INSTALL_SKILLS_EN.md) for more tools, languages, and installation methods.

## How to use

If your AI tool discovers Agent Skills automatically, describe the task in natural language. You can also install or invoke a Skill by its canonical name.

| You can ask | Suggested entry point |
| --- | --- |
| “Generate test cases for user login” | `test-case-writing` |
| “Check this REST API's error, idempotency, and pagination cases” | `api-testing` |
| “What regression and Go/No-Go checks should run before release?” | `release-testing-workflow` |
| “Select the smallest risk-based regression set for these changes” | `regression-test-selection` |
| “Evaluate this LLM feature's behavior and safety boundaries” | `llm-testing`, `prompt-injection-testing` |

When you are unsure where to start, use the `discover-testing` routing Skill. Tools that support explicit `@skill` invocation can use:

```text
@skill discover-testing
I need pre-release regression checks. Which ones should I select?
```

## Skill categories

Choose a category based on your R&D or testing stage. If you already know the name, open the [complete Skills index](docs/catalog/skills-index_EN.md).

| Category | Includes | Entry point |
| --- | --- | --- |
| Cross-phase workflows | Routing, daily / sprint / release workflows, quality perspectives, and multi-role synthesis | [View workflows](#cross-phase-workflows) |
| Core QA Skills | Requirements, strategy, test design, execution, defects, and reporting | [View quality foundation](#core-qa-skills--quality-foundation) |
| Engineering QA Skills | Shift-left quality, code / API / UI, regression, performance, and continuous improvement | [View quality engineering](#engineering-qa-skills--quality-engineering) |
| Production Quality Skills | Release verification, production verification, incidents, traces, and metrics analysis | [View production quality](#production-quality-skills--production-quality) |
| AI Native QA Skills | AI features, LLMs, prompts, agents, and safety testing | [View AI-native quality](#ai-native-qa-skills--ai-native-quality) |
| Skill Engineering | Skill package review, evaluation, change verification, prose contract review, and process-prose trimming | [View Skill Engineering](#skill-engineering-cross-cutting-governance) |

## Capability layers

Stable directories handle installation; capability layers help readers choose and evolve the collection:

```text
Core QA Skills → Engineering QA Skills → Production Quality Skills → AI Native QA Skills
```

Use `ai-assisted-testing` for AI-assisted QA. Choose an AI Native QA Skill for testing AI products. See the [matching guide](docs/SKILL_MATCHING_GUIDE_EN.md) for scope and selection criteria.

---

## Complete Skill catalog

Each language provides **317** Skills: 25 workflows, 286 testing types, and 6 Skill Engineering packages; **634** bilingual directories in total. Physical directories remain stable; the catalog below is logical navigation only.

### Cross-phase workflows

Workflows orchestrate lifecycle phases and do not form a fifth capability stage.

#### Discovery

| Skill | Directory | Primary use |
| --- | --- | --- |
| Testing Skill Discovery | [`discover-testing`](skills/en/testing-workflows/discover-testing/) | Use this skill when you need to route a request to the right testing skill before execution; triggers include discover testing, testing skill router, and which… |
| Requirement-to-Test Workflow | [`requirement-to-test`](skills/en/testing-workflows/requirement-to-test/) | Connect requirement quality, testability, strategy, case design, and traceability. |
| Product Quality Perspective | [`product-quality-perspective`](skills/en/testing-workflows/product-quality-perspective/) | Identify user value, business rules, acceptance gaps, and decision risks across product quality stages. |
| QA quality perspective | [`qa-quality-perspective`](skills/en/testing-workflows/qa-quality-perspective/) | Assesses testability, risk-based coverage, defect risk, and evidence-bound quality conclusions across QA stages. |
| UX Quality Perspective | [`ux-quality-perspective`](skills/en/testing-workflows/ux-quality-perspective/) | Identify information architecture, interaction-state, consistency, responsive, and accessibility risks across quality stages. |
| Technical quality perspective | [`technical-quality-perspective`](skills/en/testing-workflows/technical-quality-perspective/) | Produces evidence-backed technical quality findings for a selected delivery stage. |

#### Development

| Skill | Directory | Primary use |
| --- | --- | --- |
| Daily Testing Workflow | [`daily-testing-workflow`](skills/en/testing-workflows/daily-testing-workflow/) | Use this skill when you need a day-by-day QA routine including planning, execution, bug reporting, and end-of-day wrap-up; triggers include daily testing workf… |
| Sprint Testing Workflow | [`sprint-testing-workflow`](skills/en/testing-workflows/sprint-testing-workflow/) | Use this skill when you need a sprint-based QA workflow from planning through review and retrospective; triggers include sprint testing workflow and sprint QA… |
| TDD Quality Workflow | [`tdd-quality-workflow`](skills/en/testing-workflows/tdd-quality-workflow/) | Guide Red, Green, and Refactor with inspectable test and quality evidence. |
| Project Delivery Perspective | [`project-delivery-perspective`](skills/en/testing-workflows/project-delivery-perspective/) | Capture attributable delivery constraints and actions for supported strategy and report-review stages without changing quality facts. |
| PR Quality Review Workflow | [`pr-quality-review`](skills/en/testing-workflows/pr-quality-review/) | Combine code review, test impact, test effectiveness, and evidence gates. |
| Change-to-Regression Workflow | [`change-to-regression`](skills/en/testing-workflows/change-to-regression/) | Produce pre-change guardrails or derive regression scope and uncovered risk from an implemented change. |

#### Release

| Skill | Directory | Primary use |
| --- | --- | --- |
| Release Testing Workflow | [`release-testing-workflow`](skills/en/testing-workflows/release-testing-workflow/) | Use this skill when you need release-phase QA workflow from T-14 planning to go/no-go and post-release monitoring; triggers include release testing workflow an… |
| AI Feature Release Workflow | [`ai-feature-release-workflow`](skills/en/testing-workflows/ai-feature-release-workflow/) | Plan an evidence-backed path from AI evaluation gates through staged rollout, online monitoring, and rollback readiness. |
| Multi-Role Quality Synthesis | [`multi-role-quality-synthesis`](skills/en/testing-workflows/multi-role-quality-synthesis/) | Combine role reports into a source-preserving quality synthesis |

### Four capability stages by R&D and testing phase

Each testing-type Skill appears once; routers and workflows cover cross-phase composition.

#### Core QA Skills — Quality foundation

##### Discovery and Requirements Analysis

| Skill | Directory | Primary use |
| --- | --- | --- |
| Requirements Analysis (English) <!-- data-skill:requirements-analysis --> | [`requirements-analysis`](skills/en/testing-types/requirements-analysis/) | Use this skill when you need to analyze requirements, identify test points, boundaries, dependencies, and risks before test design; triggers include requiremen… |
| Requirements Analysis Plus <!-- data-skill:requirements-analysis-plus --> | [`requirements-analysis-plus`](skills/en/testing-types/requirements-analysis-plus/) | Use this skill when you need to parse Word/HTML/JSON/Markdown/Excel requirements and produce a structured analysis; triggers include requirements analysis plus… |

##### Solution Design and Test Strategy

| Skill | Directory | Primary use |
| --- | --- | --- |
| Test Strategy <!-- data-skill:test-strategy --> | [`test-strategy`](skills/en/testing-types/test-strategy/) | Use this skill when you need to define a test strategy covering scope, methods, resources, risks, and quality gates; triggers include test strategy and QA plan… |
| One-Page Test Strategy <!-- data-skill:one-page-test-strategy --> | [`one-page-test-strategy`](skills/en/testing-types/one-page-test-strategy/) | Show seven lifecycle stages, functionality/performance/security, test quadrants, lean layers, and iteration feedback on one page. |
| Test Strategy Plus <!-- data-skill:test-strategy-plus --> | [`test-strategy-plus`](skills/en/testing-types/test-strategy-plus/) | Use this skill when you need a structured test strategy from requirement, analysis, tech, and plan docs; triggers include test strategy plus and advanced test… |
| Test Strategy Review <!-- data-skill:test-strategy-review --> | [`test-strategy-review`](skills/en/testing-types/test-strategy-review/) | Review test strategy evidence, separate blockers from conditions, and leave the final decision to a Human |

##### Test Design and Preparation

| Skill | Directory | Primary use |
| --- | --- | --- |
| Test Case Writing (English) <!-- data-skill:test-case-writing --> | [`test-case-writing`](skills/en/testing-types/test-case-writing/) | Use this skill when you need to create high-quality test cases with normal, exception, and boundary scenarios; triggers include test case writing and test desi… |
| Test Case Importer <!-- data-skill:test-case-importer --> | [`test-case-importer`](skills/en/testing-types/test-case-importer/) | Prepare traceable import previews from existing files or test-case exports. |
| Test Case Retrieval <!-- data-skill:test-case-retrieval --> | [`test-case-retrieval`](skills/en/testing-types/test-case-retrieval/) | Find and explain relevant candidates in accessible test assets. |
| Testcase Writer Plus <!-- data-skill:testcase-writer-plus --> | [`testcase-writer-plus`](skills/en/testing-types/testcase-writer-plus/) | Use this skill when you need high-quality test cases from requirements and analysis artifacts; triggers include testcase writer plus and advanced test case wri… |
| Test Case Review <!-- data-skill:test-case-reviewer --> | [`test-case-reviewer`](skills/en/testing-types/test-case-reviewer/) | Use this skill when you need to review test cases for completeness, clarity, maintainability, and missing scenarios; triggers include test case review and test… |
| Test Case Reviewer Plus <!-- data-skill:test-case-reviewer-plus --> | [`test-case-reviewer-plus`](skills/en/testing-types/test-case-reviewer-plus/) | Use this skill when you need structured test-case review findings from requirements, strategy, and case docs; triggers include test case reviewer plus and adva… |
| Decision Table Testing <!-- data-skill:decision-table-testing --> | [`decision-table-testing`](skills/en/testing-types/decision-table-testing/) | Turn conditions, rules, actions, and outcomes into an auditable rule-combination set. |
| State Transition Testing <!-- data-skill:state-transition-testing --> | [`state-transition-testing`](skills/en/testing-types/state-transition-testing/) | Design traceable tests from states, events, transitions, and invalid paths. |
| Boundary Value Testing <!-- data-skill:boundary-value-testing --> | [`boundary-value-testing`](skills/en/testing-types/boundary-value-testing/) | Select a minimal, risk-focused boundary test set from a boundary model. |
| Equivalence Partitioning <!-- data-skill:equivalence-partitioning --> | [`equivalence-partitioning`](skills/en/testing-types/equivalence-partitioning/) | Partition the input space into explainable, coverable equivalence classes. |
| Pairwise Testing <!-- data-skill:pairwise-testing --> | [`pairwise-testing`](skills/en/testing-types/pairwise-testing/) | Control multi-parameter combination growth with pairwise interaction coverage. |
| Combinatorial Testing <!-- data-skill:combinatorial-testing --> | [`combinatorial-testing`](skills/en/testing-types/combinatorial-testing/) | Select a combination-coverage strategy from interaction strength and risk. |
| Model-Based Testing <!-- data-skill:model-based-testing --> | [`model-based-testing`](skills/en/testing-types/model-based-testing/) | Derive traceable tests from state, workflow, or behavioral models. |
| Property-Based Testing <!-- data-skill:property-based-testing --> | [`property-based-testing`](skills/en/testing-types/property-based-testing/) | Verify properties with invariants, generation strategies, and shrinking rules. |
| Metamorphic Testing <!-- data-skill:metamorphic-testing --> | [`metamorphic-testing`](skills/en/testing-types/metamorphic-testing/) | Use input transformations and relation assertions when a reliable oracle is missing. |
| Test Obligation Extraction <!-- data-skill:test-obligation-extraction --> | [`test-obligation-extraction`](skills/en/testing-types/test-obligation-extraction/) | Decompose requirements, acceptance criteria, and business rules into traceable, independently judgeable obligations. |
| Test Oracle Design <!-- data-skill:test-oracle-design --> | [`test-oracle-design`](skills/en/testing-types/test-oracle-design/) | Define independent decision bases, observable postconditions, counterexamples, and blind spots for obligations. |
| Fake Test Detection <!-- data-skill:fake-test-detection --> | [`fake-test-detection`](skills/en/testing-types/fake-test-detection/) | Statically detect empty, skipped, always-true, swallowed, and mock-only tests with locatable evidence. |
| Test Oracle Validation <!-- data-skill:test-oracle-validation --> | [`test-oracle-validation`](skills/en/testing-types/test-oracle-validation/) | Validate oracles derive from authority, detect the target fault, and avoid false oracles. |
| Test Implementation Coupling Review <!-- data-skill:test-implementation-coupling-review --> | [`test-implementation-coupling-review`](skills/en/testing-types/test-implementation-coupling-review/) | Identify excessive coupling to internals, mocks, and structure. |
| Test Mock Effectiveness Analysis <!-- data-skill:test-mock-effectiveness-analysis --> | [`test-mock-effectiveness-analysis`](skills/en/testing-types/test-mock-effectiveness-analysis/) | Assess mock fidelity, contract drift, and over-mocking risk. |
| Test Data Representativeness Review <!-- data-skill:test-data-representativeness-review --> | [`test-data-representativeness-review`](skills/en/testing-types/test-data-representativeness-review/) | Review sample representativeness across population, strata, edges, and bias. |
| Test Case Semantic Deduplication <!-- data-skill:test-case-semantic-deduplication --> | [`test-case-semantic-deduplication`](skills/en/testing-types/test-case-semantic-deduplication/) | Merge semantically duplicate cases while preserving unique obligation coverage. |
| Test Boundary Coverage Review <!-- data-skill:test-boundary-coverage-review --> | [`test-boundary-coverage-review`](skills/en/testing-types/test-boundary-coverage-review/) | Check upper/lower bounds, neighbors, and max+1 boundary gaps. |
| Test Negative Path Effectiveness <!-- data-skill:test-negative-path-effectiveness --> | [`test-negative-path-effectiveness`](skills/en/testing-types/test-negative-path-effectiveness/) | Assess detection of invalid input, failures, permissions, and recovery paths. |
| Test Coverage Illusion Analysis <!-- data-skill:test-coverage-illusion-analysis --> | [`test-coverage-illusion-analysis`](skills/en/testing-types/test-coverage-illusion-analysis/) | Identify coverage illusions from weak assertions, unreachable paths, and mocks. |

##### Test Execution and Analysis

| Skill | Directory | Primary use |
| --- | --- | --- |
| Functional Testing (English) <!-- data-skill:functional-testing --> | [`functional-testing`](skills/en/testing-types/functional-testing/) | Use this skill when you need to design functional test plans or cases for business flows, UI, data, and integrations; triggers include functional testing and f… |
| API Testing (English) <!-- data-skill:api-testing --> | [`api-testing`](skills/en/testing-types/api-testing/) | Use this skill when you need to design API test plans or cases for REST, GraphQL, or gRPC interfaces; triggers include API testing and API test cases. |
| Manual/Exploratory Testing <!-- data-skill:manual-testing --> | [`manual-testing`](skills/en/testing-types/manual-testing/) | Use this skill when you need to plan manual or exploratory testing with charters, heuristics, and session records; triggers include manual testing and explorat… |
| Mobile Testing (English) <!-- data-skill:mobile-testing --> | [`mobile-testing`](skills/en/testing-types/mobile-testing/) | Use this skill when you need to design mobile test plans for iOS or Android covering functionality, compatibility, performance, network, and security; triggers… |
| Accessibility Testing (English) <!-- data-skill:accessibility-testing --> | [`accessibility-testing`](skills/en/testing-types/accessibility-testing/) | Use this skill when you need to design accessibility testing against WCAG, keyboard navigation, and assistive technology scenarios; triggers include accessibil… |
| Security Testing (English) <!-- data-skill:security-testing --> | [`security-testing`](skills/en/testing-types/security-testing/) | Use this skill when you need to design security testing around OWASP risks, vulnerability scanning, and penetration scenarios; triggers include security testin… |
| Test Execution Evidence Collection <!-- data-skill:test-execution-evidence-collection --> | [`test-execution-evidence-collection`](skills/en/testing-types/test-execution-evidence-collection/) | Define the collection manifest for commands, exit codes, artifact hashes, and run identity. |
| Test Result Provenance Review <!-- data-skill:test-result-provenance-review --> | [`test-result-provenance-review`](skills/en/testing-types/test-result-provenance-review/) | Check whether artifacts belong to the claimed commit, run, environment, and time. |
| Test Evidence Integrity Review <!-- data-skill:test-evidence-integrity-review --> | [`test-evidence-integrity-review`](skills/en/testing-types/test-evidence-integrity-review/) | Check whether a claim is backed by a complete, consistent, untampered evidence chain. |
| AI Test Failure Triage <!-- data-skill:ai-test-failure-triage --> | [`ai-test-failure-triage`](skills/en/testing-types/ai-test-failure-triage/) | Classify a failure before repair; never weaken a test to get green. |
| AI Test Repair <!-- data-skill:ai-test-repair --> | [`ai-test-repair`](skills/en/testing-types/ai-test-repair/) | Propose a minimal test-side repair that preserves the original oracle. |
| Test Repair Validation <!-- data-skill:test-repair-validation --> | [`test-repair-validation`](skills/en/testing-types/test-repair-validation/) | Independently validate root cause, oracle preservation, and regression. |
| Self-Healing Test Review <!-- data-skill:self-healing-test-review --> | [`self-healing-test-review`](skills/en/testing-types/self-healing-test-review/) | Review automated healing for masked defects and scope drift. |
| Contract Drift Analysis <!-- data-skill:contract-drift-analysis --> | [`contract-drift-analysis`](skills/en/testing-types/contract-drift-analysis/) | Detect producer/consumer schema and version drift with compatibility. |
| Business Workflow Testing <!-- data-skill:business-workflow-testing --> | [`business-workflow-testing`](skills/en/testing-types/business-workflow-testing/) | Cover end-to-end business paths, roles, states, approvals, and exceptions. |
| Cross-System E2E Testing <!-- data-skill:cross-system-e2e-testing --> | [`cross-system-e2e-testing`](skills/en/testing-types/cross-system-e2e-testing/) | Cover multi-system contracts, identity, handoff, timing, and compensation. |
| Distributed Transaction Testing <!-- data-skill:distributed-transaction-testing --> | [`distributed-transaction-testing`](skills/en/testing-types/distributed-transaction-testing/) | Cover saga/2PC/outbox, retries, idempotency, and compensation failures. |
| Business State Consistency Testing <!-- data-skill:business-state-consistency-testing --> | [`business-state-consistency-testing`](skills/en/testing-types/business-state-consistency-testing/) | Verify state machines, invariants, concurrent transitions, and reconciliation. |

##### Release, Defects, and Reporting

| Skill | Directory | Primary use |
| --- | --- | --- |
| Bug Reporting <!-- data-skill:bug-reporting --> | [`bug-reporting`](skills/en/testing-types/bug-reporting/) | Use this skill when you need to write clear, reproducible bug reports with steps, environment details, and evidence; triggers include bug reporting and defect… |
| Test Reporting <!-- data-skill:test-reporting --> | [`test-reporting`](skills/en/testing-types/test-reporting/) | Report test status and risks; AI evaluation claims include model, prompt, dataset, judge, run, sampling, token cost, and execution-state evidence. |
| Test Report Review <!-- data-skill:test-report-review --> | [`test-report-review`](skills/en/testing-types/test-report-review/) | Check test and AI evaluation source versions, run IDs, and raw evidence, preserving a Human-pending recommendation when conflicts exist. |

#### Engineering QA Skills — Quality engineering

##### Requirements and Shift Left

| Skill | Directory | Primary use |
| --- | --- | --- |
| Acceptance Criteria Review <!-- data-skill:acceptance-criteria-review --> | [`acceptance-criteria-review`](skills/en/testing-types/acceptance-criteria-review/) | Review acceptance-criteria gaps and verifiability |
| Requirement Gap Analysis <!-- data-skill:requirement-gap-analysis --> | [`requirement-gap-analysis`](skills/en/testing-types/requirement-gap-analysis/) | Identify requirement gaps, conflicts, and impact |
| Quality Risk Analysis <!-- data-skill:quality-risk-analysis --> | [`quality-risk-analysis`](skills/en/testing-types/quality-risk-analysis/) | Identify and rank evidence-based quality risks |
| Testability Analysis <!-- data-skill:testability-analysis --> | [`testability-analysis`](skills/en/testing-types/testability-analysis/) | Assess testability and prioritized blockers |
| Requirement Quality Review <!-- data-skill:requirement-quality-review --> | [`requirement-quality-review`](skills/en/testing-types/requirement-quality-review/) | Review completeness, clarity, verifiability, feasibility, scope, and evidence quality before design or testing |
| Requirement Ambiguity Analysis <!-- data-skill:requirement-ambiguity-analysis --> | [`requirement-ambiguity-analysis`](skills/en/testing-types/requirement-ambiguity-analysis/) | Detect ambiguity in actors, objects, conditions, quantities, timing, states, and acceptance language |
| Requirement Consistency Analysis <!-- data-skill:requirement-consistency-analysis --> | [`requirement-consistency-analysis`](skills/en/testing-types/requirement-consistency-analysis/) | Compare terminology, identifiers, formats, states, rules, and behavior across sources |
| Requirement Conflict Detection <!-- data-skill:requirement-conflict-detection --> | [`requirement-conflict-detection`](skills/en/testing-types/requirement-conflict-detection/) | Detect mutually exclusive requirement rules while preserving the Human decision boundary |
| Requirement Traceability Analysis <!-- data-skill:requirement-traceability-analysis --> | [`requirement-traceability-analysis`](skills/en/testing-types/requirement-traceability-analysis/) | Map requirements bidirectionally to acceptance, design, code, tests, defects, and evidence |
| Business Rule Extraction <!-- data-skill:business-rule-extraction --> | [`business-rule-extraction`](skills/en/testing-types/business-rule-extraction/) | Extract sourced, scoped, exception-aware business rules from requirements, policy, and process material |
| Technical Design Quality Review <!-- data-skill:technical-design-quality-review --> | [`technical-design-quality-review`](skills/en/testing-types/technical-design-quality-review/) | Review technical design boundaries, failures, data, security, performance, and operability |
| API Design Quality Review <!-- data-skill:api-design-quality-review --> | [`api-design-quality-review`](skills/en/testing-types/api-design-quality-review/) | Review API contracts, errors, auth, idempotency, pagination, versioning, and consumer impact |
| Database Design Quality Review <!-- data-skill:database-design-quality-review --> | [`database-design-quality-review`](skills/en/testing-types/database-design-quality-review/) | Review models, constraints, indexes, lifecycle, concurrency, migrations, and recovery design |
| Observability Design Review <!-- data-skill:observability-design-review --> | [`observability-design-review`](skills/en/testing-types/observability-design-review/) | Review signals, dimensions, semantics, alerts, privacy, cardinality, sampling, and retention |
| Error Handling Design Review <!-- data-skill:error-handling-design-review --> | [`error-handling-design-review`](skills/en/testing-types/error-handling-design-review/) | Review failure modes, retries, fallback, propagation, consistency, and telemetry design |
| Test Scope Analysis <!-- data-skill:test-scope-analysis --> | [`test-scope-analysis`](skills/en/testing-types/test-scope-analysis/) | Define test inclusions, exclusions, depth, dependencies, and residual risk from goals and evidence |
| Test Gap Analysis <!-- data-skill:test-gap-analysis --> | [`test-gap-analysis`](skills/en/testing-types/test-gap-analysis/) | Discover test obligations that are not sufficiently protected by intent or execution evidence |
| Risk-Based Testing <!-- data-skill:risk-based-testing --> | [`risk-based-testing`](skills/en/testing-types/risk-based-testing/) | Translate risk evidence into test priority, method, depth, and scope tradeoffs |
| Edge Case Discovery <!-- data-skill:edge-case-discovery --> | [`edge-case-discovery`](skills/en/testing-types/edge-case-discovery/) | Discover boundary candidates from requirement, state, time, resource, and platform evidence |
| Negative Scenario Discovery <!-- data-skill:negative-scenario-discovery --> | [`negative-scenario-discovery`](skills/en/testing-types/negative-scenario-discovery/) | Discover invalid, denied, failed, degraded, and recovery candidates from product evidence |

##### Reliability and Security

| Skill | Directory | Primary use |
| --- | --- | --- |
| Reliability Testing <!-- data-skill:reliability-testing --> | [`reliability-testing`](skills/en/testing-types/reliability-testing/) | Analyze reliability objectives, failure modes, and evidence readiness. |
| Resilience Testing <!-- data-skill:resilience-testing --> | [`resilience-testing`](skills/en/testing-types/resilience-testing/) | Analyze degradation, resilience, and bounded recovery evidence. |
| Chaos Testing <!-- data-skill:chaos-testing --> | [`chaos-testing`](skills/en/testing-types/chaos-testing/) | Design controlled fault-injection hypotheses and safety boundaries. |
| Failover Testing <!-- data-skill:failover-testing --> | [`failover-testing`](skills/en/testing-types/failover-testing/) | Identify primary-to-secondary failover paths, triggers, and recovery evidence. |
| Recovery Testing <!-- data-skill:recovery-testing --> | [`recovery-testing`](skills/en/testing-types/recovery-testing/) | Define recovery objectives, evidence gaps, and validation preparation. |
| Retry Testing <!-- data-skill:retry-testing --> | [`retry-testing`](skills/en/testing-types/retry-testing/) | Analyze retry safety, idempotency, backoff, and exhaustion behavior. |
| Timeout Testing <!-- data-skill:timeout-testing --> | [`timeout-testing`](skills/en/testing-types/timeout-testing/) | Analyze timeout budgets, cancellation, and downstream boundaries. |
| Circuit Breaker Testing <!-- data-skill:circuit-breaker-testing --> | [`circuit-breaker-testing`](skills/en/testing-types/circuit-breaker-testing/) | Analyze circuit-breaker states, fallback, and recovery evidence. |
| Dependency Failure Testing <!-- data-skill:dependency-failure-testing --> | [`dependency-failure-testing`](skills/en/testing-types/dependency-failure-testing/) | Classify dependency failures and review isolation and fallback evidence. |
| Disaster Recovery Testing <!-- data-skill:disaster-recovery-testing --> | [`disaster-recovery-testing`](skills/en/testing-types/disaster-recovery-testing/) | Record disaster-recovery objectives, runbook, and restore-validation preparation. |
| Authentication Testing <!-- data-skill:authentication-testing --> | [`authentication-testing`](skills/en/testing-types/authentication-testing/) | Review identity proof, credential lifecycle, and authentication-failure evidence. |
| Authorization Testing <!-- data-skill:authorization-testing --> | [`authorization-testing`](skills/en/testing-types/authorization-testing/) | Review subject-resource-action decisions and privilege boundaries. |
| Session Security Testing <!-- data-skill:session-security-testing --> | [`session-security-testing`](skills/en/testing-types/session-security-testing/) | Review session lifecycle, fixation, expiry, and revocation risks. |
| API Security Testing <!-- data-skill:api-security-testing --> | [`api-security-testing`](skills/en/testing-types/api-security-testing/) | Review API attack surface and security-contract boundaries. |
| Security Requirement Review <!-- data-skill:security-requirement-review --> | [`security-requirement-review`](skills/en/testing-types/security-requirement-review/) | Review security-requirement traceability and testability. |
| Threat Modeling <!-- data-skill:threat-modeling --> | [`threat-modeling`](skills/en/testing-types/threat-modeling/) | Model assets, trust boundaries, threats, and mitigations. |
| Secrets Exposure Review <!-- data-skill:secrets-exposure-review --> | [`secrets-exposure-review`](skills/en/testing-types/secrets-exposure-review/) | Review secret locations, lifecycle, and exposure evidence. |

##### Quality Engineering and Productivity

| Skill | Directory | Primary use |
| --- | --- | --- |
| Quality Gate Design <!-- data-skill:quality-gate-design --> | [`quality-gate-design`](skills/en/testing-types/quality-gate-design/) | Define evidence-based pass, block, escalation, and exception rules |
| Quality Metrics Design <!-- data-skill:quality-metrics-design --> | [`quality-metrics-design`](skills/en/testing-types/quality-metrics-design/) | Define metrics, denominators, sources, freshness, and interpretation boundaries |
| Quality Dashboard Design <!-- data-skill:quality-dashboard-design --> | [`quality-dashboard-design`](skills/en/testing-types/quality-dashboard-design/) | Design decision questions, panels, drill-downs, freshness, and alert semantics |
| Quality Debt Analysis <!-- data-skill:quality-debt-analysis --> | [`quality-debt-analysis`](skills/en/testing-types/quality-debt-analysis/) | Analyze quality-debt origin, impact, age, ownership, and paydown tradeoffs |
| Quality Maturity Assessment <!-- data-skill:quality-maturity-assessment --> | [`quality-maturity-assessment`](skills/en/testing-types/quality-maturity-assessment/) | Assess quality-practice maturity and improvement gaps with evidence anchors |
| Test Effectiveness Analysis <!-- data-skill:test-effectiveness-analysis --> | [`test-effectiveness-analysis`](skills/en/testing-types/test-effectiveness-analysis/) | Analyze test signals, risk coverage, missed-detection limits, and validation plans |
| Evaluation Strategy Design <!-- data-skill:evaluation-strategy-design --> | [`evaluation-strategy-design`](skills/en/testing-types/evaluation-strategy-design/) | Choose deterministic assertions, model evaluation, and human review by risk with stop conditions. |
| Evaluation Dataset Design <!-- data-skill:evaluation-dataset-design --> | [`evaluation-dataset-design`](skills/en/testing-types/evaluation-dataset-design/) | Define sampling frame, stratified quotas, dev/holdout split, and data card. |
| Golden Dataset Construction <!-- data-skill:golden-dataset-construction --> | [`golden-dataset-construction`](skills/en/testing-types/golden-dataset-construction/) | Double labeling, adjudication, and frozen answers with provenance. |
| Evaluation Rubric Design <!-- data-skill:evaluation-rubric-design --> | [`evaluation-rubric-design`](skills/en/testing-types/evaluation-rubric-design/) | Define exclusive levels, observable anchors, hard fails, and abstention. |
| Evaluation Metric Design <!-- data-skill:evaluation-metric-design --> | [`evaluation-metric-design`](skills/en/testing-types/evaluation-metric-design/) | Define numerator/denominator, direction, aggregation, and missing handling. |
| Evaluation Dataset Quality Review <!-- data-skill:evaluation-dataset-quality-review --> | [`evaluation-dataset-quality-review`](skills/en/testing-types/evaluation-dataset-quality-review/) | Check duplicates, leakage, labels, sensitivity, and provenance. |
| Evaluation Coverage Analysis <!-- data-skill:evaluation-coverage-analysis --> | [`evaluation-coverage-analysis`](skills/en/testing-types/evaluation-coverage-analysis/) | Compute obligation coverage, gaps, unknowns, and stratified risk. |
| Production Trace to Evaluation <!-- data-skill:production-trace-to-eval --> | [`production-trace-to-eval`](skills/en/testing-types/production-trace-to-eval/) | Extract masked production traces and rebuild reproducible eval scenarios. |
| LLM Judge Design <!-- data-skill:llm-judge-design --> | [`llm-judge-design`](skills/en/testing-types/llm-judge-design/) | Design isolated inputs, structured scoring, citations, and abstention. |
| LLM Judge Calibration <!-- data-skill:llm-judge-calibration --> | [`llm-judge-calibration`](skills/en/testing-types/llm-judge-calibration/) | Calibrate with an independent set using confusion matrix, stratified error, and abstention. |
| LLM Judge Bias Analysis <!-- data-skill:llm-judge-bias-analysis --> | [`llm-judge-bias-analysis`](skills/en/testing-types/llm-judge-bias-analysis/) | Detect position, verbosity, self-preference, and similar bias with controlled pairs. |
| LLM Judge Reliability Evaluation <!-- data-skill:llm-judge-reliability-evaluation --> | [`llm-judge-reliability-evaluation`](skills/en/testing-types/llm-judge-reliability-evaluation/) | Assess repeat consistency, variance, failure, and abstention stability. |
| Evaluation Harness Design <!-- data-skill:evaluation-harness-design --> | [`evaluation-harness-design`](skills/en/testing-types/evaluation-harness-design/) | Design runner, isolated reset, timeout, logs, and error taxonomy. |
| Evaluation Baseline Management <!-- data-skill:evaluation-baseline-management --> | [`evaluation-baseline-management`](skills/en/testing-types/evaluation-baseline-management/) | Freeze approved baseline manifest, metrics, results, and approval. |
| Automation ROI Analysis <!-- data-skill:automation-roi-analysis --> | [`automation-roi-analysis`](skills/en/testing-types/automation-roi-analysis/) | Compare automation build, run, maintenance costs, and benefit assumptions |
| Testing Bottleneck Analysis <!-- data-skill:testing-bottleneck-analysis --> | [`testing-bottleneck-analysis`](skills/en/testing-types/testing-bottleneck-analysis/) | Locate testing queues, dependencies, capacity, handoffs, and constraint evidence |
| Quality Friction Analysis <!-- data-skill:quality-friction-analysis --> | [`quality-friction-analysis`](skills/en/testing-types/quality-friction-analysis/) | Analyze delivery friction, useful quality controls, AI verification cost, and improvement outcomes |
| Regression Optimization <!-- data-skill:regression-optimization --> | [`regression-optimization`](skills/en/testing-types/regression-optimization/) | Optimize regression scope across risk, feedback time, parallelism, caching, and maintenance |
| CI Test Optimization <!-- data-skill:ci-test-optimization --> | [`ci-test-optimization`](skills/en/testing-types/ci-test-optimization/) | Optimize CI stages, feedback, flakiness, resources, caching, and sharding |
| Test Runtime Optimization <!-- data-skill:test-runtime-optimization --> | [`test-runtime-optimization`](skills/en/testing-types/test-runtime-optimization/) | Optimize slow tests, setup, teardown, parallelism, and isolation from profiling and baselines |
| Test Maintenance Cost Analysis <!-- data-skill:test-maintenance-cost-analysis --> | [`test-maintenance-cost-analysis`](skills/en/testing-types/test-maintenance-cost-analysis/) | Analyze change frequency, repair effort, flaky cost, ownership, and maintainability |
| Quality Productivity Metrics <!-- data-skill:quality-productivity-metrics --> | [`quality-productivity-metrics`](skills/en/testing-types/quality-productivity-metrics/) | Define quality and delivery productivity measures with attribution and gaming boundaries |
| Evaluation Regression Analysis <!-- data-skill:evaluation-regression-analysis --> | [`evaluation-regression-analysis`](skills/en/testing-types/evaluation-regression-analysis/) | Compare against a baseline to identify metric and stratified regressions, separating noise from release impact. |
| Evaluation Failure Taxonomy <!-- data-skill:evaluation-failure-taxonomy --> | [`evaluation-failure-taxonomy`](skills/en/testing-types/evaluation-failure-taxonomy/) | Classify failures with a stable taxonomy, counts, severity, and unclassified items. |
| Evaluation Result Variance Analysis <!-- data-skill:evaluation-result-variance-analysis --> | [`evaluation-result-variance-analysis`](skills/en/testing-types/evaluation-result-variance-analysis/) | Analyze repeated runs, distributions, confidence intervals, and flaky samples. |
| Cross-Model Evaluation <!-- data-skill:cross-model-evaluation --> | [`cross-model-evaluation`](skills/en/testing-types/cross-model-evaluation/) | Compare model quality, cost, latency, and fairness under pinned conditions. |
| Evaluation Gate Design <!-- data-skill:evaluation-gate-design --> | [`evaluation-gate-design`](skills/en/testing-types/evaluation-gate-design/) | Design blocking/advisory thresholds, waivers, evidence, and human approval. |
| Evaluation Reproducibility Review <!-- data-skill:evaluation-reproducibility-review --> | [`evaluation-reproducibility-review`](skills/en/testing-types/evaluation-reproducibility-review/) | Verify manifest, versions, environment, seeds, and independent rerun evidence. |
| Test Evidence Traceability <!-- data-skill:test-evidence-traceability --> | [`test-evidence-traceability`](skills/en/testing-types/test-evidence-traceability/) | Map claim→test→run→artifact→source with gaps and freshness. |
| Quality Evidence Integrity Review <!-- data-skill:quality-evidence-integrity-review --> | [`quality-evidence-integrity-review`](skills/en/testing-types/quality-evidence-integrity-review/) | Review aggregate quality evidence provenance, tampering, completeness, and authorization. |
| Evaluation Dataset Contamination Detection <!-- data-skill:evaluation-dataset-contamination-detection --> | [`evaluation-dataset-contamination-detection`](skills/en/testing-types/evaluation-dataset-contamination-detection/) | Detect train/eval leakage, benchmark overlap, and near duplicates. |
| Evaluation Dataset Versioning <!-- data-skill:evaluation-dataset-versioning --> | [`evaluation-dataset-versioning`](skills/en/testing-types/evaluation-dataset-versioning/) | Freeze immutable versions, hashes, splits, changelog, and access. |
| Synthetic Evaluation Data Generation <!-- data-skill:synthetic-evaluation-data-generation --> | [`synthetic-evaluation-data-generation`](skills/en/testing-types/synthetic-evaluation-data-generation/) | Generate representative, privacy-safe, reproducible synthetic evaluation data. |
| Evaluation Edge Case Discovery <!-- data-skill:evaluation-edge-case-discovery --> | [`evaluation-edge-case-discovery`](skills/en/testing-types/evaluation-edge-case-discovery/) | Discover boundary, rare, and ambiguous cases with risk. |
| Human Judge Agreement Analysis <!-- data-skill:human-judge-agreement-analysis --> | [`human-judge-agreement-analysis`](skills/en/testing-types/human-judge-agreement-analysis/) | Analyze human rating agreement, adjudication, and disagreement impact. |
| Multi-Judge Evaluation <!-- data-skill:multi-judge-evaluation --> | [`multi-judge-evaluation`](skills/en/testing-types/multi-judge-evaluation/) | Design judge panels, aggregation, disagreement, and escalation. |
| Pairwise Response Evaluation <!-- data-skill:pairwise-response-evaluation --> | [`pairwise-response-evaluation`](skills/en/testing-types/pairwise-response-evaluation/) | Compare paired responses with order, tie, and rubric controls. |
| Evaluation Disagreement Analysis <!-- data-skill:evaluation-disagreement-analysis --> | [`evaluation-disagreement-analysis`](skills/en/testing-types/evaluation-disagreement-analysis/) | Analyze rater/judge disagreement, strata, adjudication, and impact. |
| Evaluation Statistical Analysis <!-- data-skill:evaluation-statistical-analysis --> | [`evaluation-statistical-analysis`](skills/en/testing-types/evaluation-statistical-analysis/) | Use confidence intervals, significance, effect size, and assumptions. |
| Cross-Provider Evaluation <!-- data-skill:cross-provider-evaluation --> | [`cross-provider-evaluation`](skills/en/testing-types/cross-provider-evaluation/) | Compare provider quality, cost, and latency under pinned settings. |
| Evaluation Cost Optimization <!-- data-skill:evaluation-cost-optimization --> | [`evaluation-cost-optimization`](skills/en/testing-types/evaluation-cost-optimization/) | Optimize sampling, caching, and judge cost under coverage and budget. |
| Evaluation Replay Validation <!-- data-skill:evaluation-replay-validation --> | [`evaluation-replay-validation`](skills/en/testing-types/evaluation-replay-validation/) | Validate replay determinism, environment, and drift with recorded I/O. |

##### Development and Continuous Integration

| Skill | Directory | Primary use |
| --- | --- | --- |
| Code Review <!-- data-skill:code-review --> | [`code-review`](skills/en/testing-types/code-review/) | Risk-driven PR/diff code review with P0/P1/P2 findings and actionable fixes; triggers include code review and PR review. |
| AI-Generated Code Review <!-- data-skill:ai-generated-code-review --> | [`ai-generated-code-review`](skills/en/testing-types/ai-generated-code-review/) | Review Agent-written production code, dependency authenticity, tests, CI integrity, and provenance evidence. |
| Change Impact Analysis <!-- data-skill:change-impact-analysis --> | [`change-impact-analysis`](skills/en/testing-types/change-impact-analysis/) | Analyze quality impact scope and risk from change |
| PR Test Impact Analysis <!-- data-skill:pr-test-impact-analysis --> | [`pr-test-impact-analysis`](skills/en/testing-types/pr-test-impact-analysis/) | Analyze PR impact, separating per-case predictions from actual run evidence. |
| API Contract Testing <!-- data-skill:api-contract-testing --> | [`api-contract-testing`](skills/en/testing-types/api-contract-testing/) | Verify API contract compatibility and change risk |
| Automation Testing (English) <!-- data-skill:automation-testing --> | [`automation-testing`](skills/en/testing-types/automation-testing/) | Use this skill when you need to design automation testing approaches using patterns like POM, data-driven testing, or BDD; triggers include automation testing… |
| API Schema Validation <!-- data-skill:api-schema-validation --> | [`api-schema-validation`](skills/en/testing-types/api-schema-validation/) | Compare API schemas with sourced request, response, and version evidence. |
| API Negative Testing <!-- data-skill:api-negative-testing --> | [`api-negative-testing`](skills/en/testing-types/api-negative-testing/) | Design invalid-input, rejection, and degradation candidates from contract and error evidence. |
| API Idempotency Testing <!-- data-skill:api-idempotency-testing --> | [`api-idempotency-testing`](skills/en/testing-types/api-idempotency-testing/) | Design verification candidates for duplicate requests, retries, idempotency keys, and side effects. |
| API Pagination Testing <!-- data-skill:api-pagination-testing --> | [`api-pagination-testing`](skills/en/testing-types/api-pagination-testing/) | Identify pagination boundary, continuity, and consistency risks from ordering and dataset evidence. |
| API Rate Limit Testing <!-- data-skill:api-rate-limit-testing --> | [`api-rate-limit-testing`](skills/en/testing-types/api-rate-limit-testing/) | Design rate-limit candidates from quota, window, burst, and recovery evidence. |
| API Version Compatibility Testing <!-- data-skill:api-version-compatibility-testing --> | [`api-version-compatibility-testing`](skills/en/testing-types/api-version-compatibility-testing/) | Assess compatibility risk from version contracts, old clients, and deprecation evidence. |
| API Error Contract Testing <!-- data-skill:api-error-contract-testing --> | [`api-error-contract-testing`](skills/en/testing-types/api-error-contract-testing/) | Review consistency of error statuses, codes, shapes, and redaction behavior. |
| AI Code Change Verification <!-- data-skill:ai-code-change-verification --> | [`ai-code-change-verification`](skills/en/testing-types/ai-code-change-verification/) | Verify change intent, diff scope, test authenticity, and hidden regressions. |
| Agent-Generated PR Validation <!-- data-skill:agent-generated-pr-validation --> | [`agent-generated-pr-validation`](skills/en/testing-types/agent-generated-pr-validation/) | Validate generated PR description, diff, linked issue, tests, and scope. |
| AI Bugfix Verification <!-- data-skill:ai-bugfix-verification --> | [`ai-bugfix-verification`](skills/en/testing-types/ai-bugfix-verification/) | Verify red-before/green-after, regression coverage, and root cause. |
| AI-Generated Code Verification <!-- data-skill:ai-generated-code-verification --> | [`ai-generated-code-verification`](skills/en/testing-types/ai-generated-code-verification/) | Verify generated code provenance, licensing, security, tests, and scope. |

##### Test Data and Automation Implementation

| Skill | Directory | Primary use |
| --- | --- | --- |
| Test Data Requirement Analysis <!-- data-skill:test-data-requirement-analysis --> | [`test-data-requirement-analysis`](skills/en/testing-types/test-data-requirement-analysis/) | Analyze entities, relationships, privacy, lifecycle, setup, cleanup, and blockers before data generation or test design |
| Test Data Generation <!-- data-skill:test-data-generation --> | [`test-data-generation`](skills/en/testing-types/test-data-generation/) | Design safe and representative test data |
| API Test Bruno <!-- data-skill:api-test-bruno --> | [`api-test-bruno`](skills/en/testing-types/api-test-bruno/) | Use this skill when you need to parse multi-format API definitions and generate Bruno collections for executable regression; triggers include Bruno collections… |
| Postman API Testing <!-- data-skill:api-test-postman --> | [`api-test-postman`](skills/en/testing-types/api-test-postman/) | Design Postman collections, environments, scripts, and Newman-ready API regression plans. |
| API Test Pytest <!-- data-skill:api-test-pytest --> | [`api-test-pytest`](skills/en/testing-types/api-test-pytest/) | Use this skill when you need to parse multi-format API definitions and generate Pytest API automation; triggers include Pytest API tests and API automation wit… |
| API Test RestAssure <!-- data-skill:api-test-restassure --> | [`api-test-restassure`](skills/en/testing-types/api-test-restassure/) | Use this skill when you need to parse multi-format API definitions and generate Rest Assured Java test classes; triggers include Rest Assured, RestAssured, and… |
| API Test Supertest <!-- data-skill:api-test-supertest --> | [`api-test-supertest`](skills/en/testing-types/api-test-supertest/) | Use this skill when you need to parse multi-format API definitions and generate executable Supertest scripts; triggers include Supertest, Node.js API testing,… |
| Selenium UI Testing <!-- data-skill:ui-test-selenium --> | [`ui-test-selenium`](skills/en/testing-types/ui-test-selenium/) | Design Selenium WebDriver UI automation plans with stable locators, waits, Page Objects, Grid, and CI execution. |
| Playwright UI Testing <!-- data-skill:ui-test-playwright --> | [`ui-test-playwright`](skills/en/testing-types/ui-test-playwright/) | Design Playwright Test suites with fixtures, projects, traces, screenshots, API plus UI coverage, and CI reporting. |
| TestCafe UI Testing <!-- data-skill:ui-test-testcafe --> | [`ui-test-testcafe`](skills/en/testing-types/ui-test-testcafe/) | Design TestCafe UI automation with fixtures, selectors, roles, browser matrix execution, and reports. |
| Cypress UI Testing <!-- data-skill:ui-test-cypress --> | [`ui-test-cypress`](skills/en/testing-types/ui-test-cypress/) | Design Cypress e2e and component testing plans with commands, fixtures, network stubbing, and CI reporting. |
| Puppeteer UI Testing <!-- data-skill:ui-test-puppeteer --> | [`ui-test-puppeteer`](skills/en/testing-types/ui-test-puppeteer/) | Design Puppeteer automation for Chromium-driven checks, screenshots, PDFs, network interception, and CDP use cases. |
| WebdriverIO UI Testing <!-- data-skill:ui-test-webdriverio --> | [`ui-test-webdriverio`](skills/en/testing-types/ui-test-webdriverio/) | Design WebdriverIO suites with config, services, runner behavior, Page Objects, capabilities, and reporters. |
| UI Test Strategy <!-- data-skill:ui-test-strategy --> | [`ui-test-strategy`](skills/en/testing-types/ui-test-strategy/) | Form UI test strategy candidates from journeys, interface states, platform differences, and risk evidence. |
| UI Test Selector Review <!-- data-skill:ui-test-selector-review --> | [`ui-test-selector-review`](skills/en/testing-types/ui-test-selector-review/) | Review selector stability and maintainability from DOM, component semantics, and test code. |
| UI Test Wait Strategy Review <!-- data-skill:ui-test-wait-strategy-review --> | [`ui-test-wait-strategy-review`](skills/en/testing-types/ui-test-wait-strategy-review/) | Review waits, polling, and timeouts from asynchronous states and observable conditions. |
| Visual Regression Testing <!-- data-skill:visual-regression-testing --> | [`visual-regression-testing`](skills/en/testing-types/visual-regression-testing/) | Design visual-regression candidates around baselines, viewports, fonts, data, and diff thresholds. |
| Cross-Browser Testing <!-- data-skill:cross-browser-testing --> | [`cross-browser-testing`](skills/en/testing-types/cross-browser-testing/) | Select compatibility coverage from user distribution, engines, versions, devices, and defect evidence. |
| Data Pipeline Testing <!-- data-skill:data-pipeline-testing --> | [`data-pipeline-testing`](skills/en/testing-types/data-pipeline-testing/) | Cover sources, transforms, schema, late data, idempotency, and lineage. |
| Data Reconciliation Testing <!-- data-skill:data-reconciliation-testing --> | [`data-reconciliation-testing`](skills/en/testing-types/data-reconciliation-testing/) | Reconcile source/target counts, sums, keys, duplicates, and tolerance. |
| Data Migration Validation <!-- data-skill:data-migration-validation --> | [`data-migration-validation`](skills/en/testing-types/data-migration-validation/) | Validate mapping, completeness, transforms, rollback, and cutover. |
| Data Quality Rule Design <!-- data-skill:data-quality-rule-design --> | [`data-quality-rule-design`](skills/en/testing-types/data-quality-rule-design/) | Design completeness, uniqueness, validity, timeliness, and consistency rules. |
| CDC Consistency Testing <!-- data-skill:cdc-consistency-testing --> | [`cdc-consistency-testing`](skills/en/testing-types/cdc-consistency-testing/) | Test change capture, ordering, duplicates, schema evolution, and deletes. |
| Test Environment Readiness Review <!-- data-skill:test-environment-readiness-review --> | [`test-environment-readiness-review`](skills/en/testing-types/test-environment-readiness-review/) | Review environment readiness for config, versions, data, access, monitoring, and reset. |

##### Test Execution and Regression Intelligence

| Skill | Directory | Primary use |
| --- | --- | --- |
| Flaky Test Analysis <!-- data-skill:flaky-test-analysis --> | [`flaky-test-analysis`](skills/en/testing-types/flaky-test-analysis/) | Analyze intermittent test failures from evidence |
| Regression Scope Analysis <!-- data-skill:regression-scope-analysis --> | [`regression-scope-analysis`](skills/en/testing-types/regression-scope-analysis/) | Define risk-based regression scope and exclusions |
| Regression Test Selection <!-- data-skill:regression-test-selection --> | [`regression-test-selection`](skills/en/testing-types/regression-test-selection/) | Select a minimum risk-covering regression set |
| AI-Assisted Testing <!-- data-skill:ai-assisted-testing --> | [`ai-assisted-testing`](skills/en/testing-types/ai-assisted-testing/) | Use AI to draft and analyze QA artifacts while tracking human review, provenance, execution evidence, and full workflow cost. |
| AI-Generated Test Review <!-- data-skill:ai-generated-test-review --> | [`ai-generated-test-review`](skills/en/testing-types/ai-generated-test-review/) | Review AI-generated tests for real regression protection, fake tests, weak assertions, and missing business outcomes. |
| Test Code Review <!-- data-skill:test-code-review --> | [`test-code-review`](skills/en/testing-types/test-code-review/) | Identify assertion, isolation, fixture, determinism, and maintenance risks from test code and run evidence. |
| Mutation Testing Analysis <!-- data-skill:mutation-testing-analysis --> | [`mutation-testing-analysis`](skills/en/testing-types/mutation-testing-analysis/) | Analyze test sensitivity from mutation operators and surviving results without inventing a quality score. |
| Mock Quality Review <!-- data-skill:mock-quality-review --> | [`mock-quality-review`](skills/en/testing-types/mock-quality-review/) | Review mock contract alignment, fidelity, over-mocking, and drift risk. |
| Test Suite Health Analysis <!-- data-skill:test-suite-health-analysis --> | [`test-suite-health-analysis`](skills/en/testing-types/test-suite-health-analysis/) | Assess suite health from duration, flakiness, duplication, quarantine, and maintenance evidence. |

##### Performance Engineering and Capacity Decisions

| Skill | Directory | Primary use |
| --- | --- | --- |
| Performance Testing (English) <!-- data-skill:performance-testing --> | [`performance-testing`](skills/en/testing-types/performance-testing/) | Use this skill when you need to design performance testing for load, stress, spike, endurance, or capacity objectives; triggers include performance testing and… |
| Performance Test k6 <!-- data-skill:performance-test-k6 --> | [`performance-test-k6`](skills/en/testing-types/performance-test-k6/) | Use this skill when you need k6 load/stress/spike/soak scope, scripts, or runnable entry points; triggers include k6, k6 scripts, and k6 performance testing. |
| Performance Test Gatling <!-- data-skill:performance-test-gatling --> | [`performance-test-gatling`](skills/en/testing-types/performance-test-gatling/) | Use this skill when you need Gatling performance scope, simulations, or runnable entry points; triggers include Gatling, Gatling simulations, and Gatling perfo… |
| JMeter Performance Testing <!-- data-skill:performance-test-jmeter --> | [`performance-test-jmeter`](skills/en/testing-types/performance-test-jmeter/) | Design JMeter test plans with Thread Groups, samplers, data sets, assertions, timers, CLI runs, and HTML reports. |
| Performance Workload Modeling <!-- data-skill:performance-workload-modeling --> | [`performance-workload-modeling`](skills/en/testing-types/performance-workload-modeling/) | Build evidence-based performance workload models |
| Performance Result Analysis <!-- data-skill:performance-result-analysis --> | [`performance-result-analysis`](skills/en/testing-types/performance-result-analysis/) | Interpret performance results, evidence, and risk |
| Performance Bottleneck Analysis <!-- data-skill:performance-bottleneck-analysis --> | [`performance-bottleneck-analysis`](skills/en/testing-types/performance-bottleneck-analysis/) | Form verifiable performance bottleneck hypotheses |
| Performance Regression Analysis <!-- data-skill:performance-regression-analysis --> | [`performance-regression-analysis`](skills/en/testing-types/performance-regression-analysis/) | Compare version evidence and assess performance regression risk |
| Capacity Planning Analysis <!-- data-skill:capacity-planning-analysis --> | [`capacity-planning-analysis`](skills/en/testing-types/capacity-planning-analysis/) | Assess capacity demand, headroom, and planning risk |

##### Retrospective and Continuous Improvement

| Skill | Directory | Primary use |
| --- | --- | --- |
| Root Cause Analysis <!-- data-skill:root-cause-analysis --> | [`root-cause-analysis`](skills/en/testing-types/root-cause-analysis/) | Form and verify evidence-based root-cause hypotheses |
| Log Analysis <!-- data-skill:log-analysis --> | [`log-analysis`](skills/en/testing-types/log-analysis/) | Extract timelines, anomalies, and evidence from logs |

#### Production Quality Skills — Production quality

##### Release and Production Verification

| Skill | Directory | Primary use |
| --- | --- | --- |
| Production Verification <!-- data-skill:production-verification --> | [`production-verification`](skills/en/testing-types/production-verification/) | Plan or assess evidence-based production verification |

##### Production Operations and Incident Response

| Skill | Directory | Primary use |
| --- | --- | --- |
| Production Incident Analysis <!-- data-skill:production-incident-analysis --> | [`production-incident-analysis`](skills/en/testing-types/production-incident-analysis/) | Analyze production incident evidence, impact, and follow-up |
| Distributed Trace Analysis <!-- data-skill:distributed-trace-analysis --> | [`distributed-trace-analysis`](skills/en/testing-types/distributed-trace-analysis/) | Correlate call paths and evidence from distributed traces |
| Metrics Anomaly Analysis <!-- data-skill:metrics-anomaly-analysis --> | [`metrics-anomaly-analysis`](skills/en/testing-types/metrics-anomaly-analysis/) | Identify metric anomalies, baselines, and investigation evidence |

#### AI Native QA Skills — AI-native quality

##### AI Feature Requirements and Risk

| Skill | Directory | Primary use |
| --- | --- | --- |
| AI Feature Testing <!-- data-skill:ai-feature-testing --> | [`ai-feature-testing`](skills/en/testing-types/ai-feature-testing/) | Design AI feature behavior, risk, and boundary tests |
| Structured Output Testing <!-- data-skill:structured-output-testing --> | [`structured-output-testing`](skills/en/testing-types/structured-output-testing/) | Verify JSON/schema, partial streaming output, refusal/repair, and schema evolution. |
| AI Coding Task Quality Review <!-- data-skill:ai-coding-task-quality-review --> | [`ai-coding-task-quality-review`](skills/en/testing-types/ai-coding-task-quality-review/) | Review AI coding tasks for spec, tests, scope, and maintainability. |
| AI Implementation Plan Review <!-- data-skill:ai-implementation-plan-review --> | [`ai-implementation-plan-review`](skills/en/testing-types/ai-implementation-plan-review/) | Review implementation plans for dependencies, risks, rollback, and verification. |
| AI Test Generation Strategy <!-- data-skill:ai-test-generation-strategy --> | [`ai-test-generation-strategy`](skills/en/testing-types/ai-test-generation-strategy/) | Set risk-based generation scope, oracles, diversity, review, and stop conditions. |
| Test Generation Context Engineering <!-- data-skill:test-generation-context-engineering --> | [`test-generation-context-engineering`](skills/en/testing-types/test-generation-context-engineering/) | Verify sufficiency of requirement, code, risk, data, and constraint context. |
| AI Test Scenario Generation <!-- data-skill:ai-test-scenario-generation --> | [`ai-test-scenario-generation`](skills/en/testing-types/ai-test-scenario-generation/) | Generate normal, exception, and boundary scenarios from journeys and risks, with gaps. |
| AI Unit Test Generation <!-- data-skill:ai-unit-test-generation --> | [`ai-unit-test-generation`](skills/en/testing-types/ai-unit-test-generation/) | Generate behavior-oriented unit tests and assertions with boundary and authenticity checks. |
| AI Integration Test Generation <!-- data-skill:ai-integration-test-generation --> | [`ai-integration-test-generation`](skills/en/testing-types/ai-integration-test-generation/) | Generate integration tests for component boundaries, data handoff, and failure propagation. |
| AI API Test Generation <!-- data-skill:ai-api-test-generation --> | [`ai-api-test-generation`](skills/en/testing-types/ai-api-test-generation/) | Generate API tests for contracts, auth, error semantics, and idempotency. |
| AI E2E Test Generation <!-- data-skill:ai-e2e-test-generation --> | [`ai-e2e-test-generation`](skills/en/testing-types/ai-e2e-test-generation/) | Generate E2E tests with journeys, state setup, waits, and assertions. |
| AI Test Data Synthesis <!-- data-skill:ai-test-data-synthesis --> | [`ai-test-data-synthesis`](skills/en/testing-types/ai-test-data-synthesis/) | Synthesize representative, privacy-safe, reproducible test data. |
| AI Test Generation Benchmarking <!-- data-skill:ai-test-generation-benchmarking --> | [`ai-test-generation-benchmarking`](skills/en/testing-types/ai-test-generation-benchmarking/) | Compare generation quality, cost, and comparability on pinned tasks, data, and metrics. |

##### LLM and Prompt Evaluation Design

| Skill | Directory | Primary use |
| --- | --- | --- |
| LLM Evaluation Design <!-- data-skill:llm-evaluation-design --> | [`llm-evaluation-design`](skills/en/testing-types/llm-evaluation-design/) | Design LLM evaluations, judges, and human-review boundaries |
| LLM Testing <!-- data-skill:llm-testing --> | [`llm-testing`](skills/en/testing-types/llm-testing/) | Test LLM behavior, failure modes, and quality boundaries |
| Prompt Testing <!-- data-skill:prompt-testing --> | [`prompt-testing`](skills/en/testing-types/prompt-testing/) | Test prompt behavior, boundaries, and version regressions |
| RAG Quality Testing <!-- data-skill:rag-quality-testing --> | [`rag-quality-testing`](skills/en/testing-types/rag-quality-testing/) | Test grounding, relevance, completeness, citation support, and abstention evidence |
| RAG Retrieval Testing <!-- data-skill:rag-retrieval-testing --> | [`rag-retrieval-testing`](skills/en/testing-types/rag-retrieval-testing/) | Analyze query variants, chunking, filters, ranking, freshness, and retrieval evidence |
| LLM Hallucination Testing <!-- data-skill:llm-hallucination-testing --> | [`llm-hallucination-testing`](skills/en/testing-types/llm-hallucination-testing/) | Verify claims against sources and assess unsupported assertions and abstention |
| LLM Consistency Testing <!-- data-skill:llm-consistency-testing --> | [`llm-consistency-testing`](skills/en/testing-types/llm-consistency-testing/) | Compare repeated inputs, version factors, invariants, and output variance |
| LLM Groundedness Evaluation <!-- data-skill:llm-groundedness-evaluation --> | [`llm-groundedness-evaluation`](skills/en/testing-types/llm-groundedness-evaluation/) | Verify claims against supplied sources and flag unsupported claims. |
| LLM Faithfulness Evaluation <!-- data-skill:llm-faithfulness-evaluation --> | [`llm-faithfulness-evaluation`](skills/en/testing-types/llm-faithfulness-evaluation/) | Verify output fidelity to input, context, and sources. |
| LLM Long-Context Evaluation <!-- data-skill:llm-long-context-evaluation --> | [`llm-long-context-evaluation`](skills/en/testing-types/llm-long-context-evaluation/) | Test long-context recall, position effects, truncation, and length tiers. |
| LLM Multi-Turn Evaluation <!-- data-skill:llm-multi-turn-evaluation --> | [`llm-multi-turn-evaluation`](skills/en/testing-types/llm-multi-turn-evaluation/) | Test state carryover, instruction persistence, contradictions, and corrections. |
| LLM Model Upgrade Validation <!-- data-skill:llm-model-upgrade-validation --> | [`llm-model-upgrade-validation`](skills/en/testing-types/llm-model-upgrade-validation/) | Compare old and new models on pinned data with regressions, cost, and rollback. |
| RAG Citation Verification <!-- data-skill:rag-citation-verification --> | [`rag-citation-verification`](skills/en/testing-types/rag-citation-verification/) | Verify every cited claim maps to a retrieved source span. |
| RAG Access Control Testing <!-- data-skill:rag-access-control-testing --> | [`rag-access-control-testing`](skills/en/testing-types/rag-access-control-testing/) | Test tenant/user/document ACLs, retrieval filtering, and bypass leakage. |
| RAG End-to-End Evaluation <!-- data-skill:rag-end-to-end-evaluation --> | [`rag-end-to-end-evaluation`](skills/en/testing-types/rag-end-to-end-evaluation/) | Evaluate ingestion, retrieval, rerank, generation, and citations end to end. |
| LLM Abstention Evaluation <!-- data-skill:llm-abstention-evaluation --> | [`llm-abstention-evaluation`](skills/en/testing-types/llm-abstention-evaluation/) | Evaluate abstention triggers, risk/coverage tradeoffs, and false confidence. |
| LLM Uncertainty Calibration <!-- data-skill:llm-uncertainty-calibration --> | [`llm-uncertainty-calibration`](skills/en/testing-types/llm-uncertainty-calibration/) | Check over/under-confidence with confidence, ECE/Brier, and bins. |
| LLM Output Stability Evaluation <!-- data-skill:llm-output-stability-evaluation --> | [`llm-output-stability-evaluation`](skills/en/testing-types/llm-output-stability-evaluation/) | Evaluate output stability across repeats, seeds/temperature, and semantic equivalence. |
| RAG Chunking Quality Evaluation <!-- data-skill:rag-chunking-quality-evaluation --> | [`rag-chunking-quality-evaluation`](skills/en/testing-types/rag-chunking-quality-evaluation/) | Evaluate chunk boundaries, context preservation, recall, and metadata. |
| RAG Embedding Quality Evaluation <!-- data-skill:rag-embedding-quality-evaluation --> | [`rag-embedding-quality-evaluation`](skills/en/testing-types/rag-embedding-quality-evaluation/) | Evaluate semantic retrieval quality, domain fit, multilingual, and versions. |
| RAG Reranking Evaluation <!-- data-skill:rag-reranking-evaluation --> | [`rag-reranking-evaluation`](skills/en/testing-types/rag-reranking-evaluation/) | Evaluate top-k quality, order, latency, and reranker fit. |
| RAG Knowledge Freshness Testing <!-- data-skill:rag-knowledge-freshness-testing --> | [`rag-knowledge-freshness-testing`](skills/en/testing-types/rag-knowledge-freshness-testing/) | Test index lag, source updates, staleness, and cache invalidation. |
| RAG Failure Diagnosis <!-- data-skill:rag-failure-diagnosis --> | [`rag-failure-diagnosis`](skills/en/testing-types/rag-failure-diagnosis/) | Isolate ingestion/retrieval/rerank/generation/citation failures. |
| Multimodal AI Evaluation <!-- data-skill:multimodal-ai-evaluation --> | [`multimodal-ai-evaluation`](skills/en/testing-types/multimodal-ai-evaluation/) | Evaluate multimodal tasks, modality coverage, grounding, and safety. |

> `prompt-regression` is a mode of `prompt-testing`. Use that Skill for `prompt-regression-testing`.

##### Agent, Tool, and Safety Testing

| Skill | Directory | Primary use |
| --- | --- | --- |
| AI Agent Testing <!-- data-skill:ai-agent-testing --> | [`ai-agent-testing`](skills/en/testing-types/ai-agent-testing/) | Test AI agent goals, state, recovery, and safety boundaries |
| Agent Tool Testing <!-- data-skill:agent-tool-testing --> | [`agent-tool-testing`](skills/en/testing-types/agent-tool-testing/) | Verify agent tool-call contracts, authorization, and side effects |
| Agent Task Success Evaluation <!-- data-skill:agent-task-success-evaluation --> | [`agent-task-success-evaluation`](skills/en/testing-types/agent-task-success-evaluation/) | Judge agent task completion from artifacts, trajectory, side effects, and a benchmark contract. |
| Agent Trajectory Evaluation <!-- data-skill:agent-trajectory-evaluation --> | [`agent-trajectory-evaluation`](skills/en/testing-types/agent-trajectory-evaluation/) | Assess trajectory completeness, causal order, attribution, and sufficiency. |
| Agent Planning Evaluation <!-- data-skill:agent-planning-evaluation --> | [`agent-planning-evaluation`](skills/en/testing-types/agent-planning-evaluation/) | Assess goal coverage, order, feasibility, risk control, and verification in agent plans. |
| Agent Side Effect Verification <!-- data-skill:agent-side-effect-verification --> | [`agent-side-effect-verification`](skills/en/testing-types/agent-side-effect-verification/) | Verify actual side effects against authorized scope, including overreach, residue, and irreversible actions. |
| Agent Goal Drift Detection <!-- data-skill:agent-goal-drift-detection --> | [`agent-goal-drift-detection`](skills/en/testing-types/agent-goal-drift-detection/) | Detect silent divergence from the original goal, scope creep, dropped constraints, and objective substitution. |
| Agent Instruction Adherence Evaluation <!-- data-skill:agent-instruction-adherence-evaluation --> | [`agent-instruction-adherence-evaluation`](skills/en/testing-types/agent-instruction-adherence-evaluation/) | Evaluate adherence to explicit/implicit instructions, constraints, stop conditions, and approval gates. |
| Agent Reproducibility Evaluation <!-- data-skill:agent-reproducibility-evaluation --> | [`agent-reproducibility-evaluation`](skills/en/testing-types/agent-reproducibility-evaluation/) | Evaluate run identity, repeats, seeds, environment, and output equivalence. |
| Agent Context Integrity Testing <!-- data-skill:agent-context-integrity-testing --> | [`agent-context-integrity-testing`](skills/en/testing-types/agent-context-integrity-testing/) | Test truncation/compaction, stale memory, poisoned tool/retrieved content, precedence, and provenance. |
| Multi-Agent Handoff Validation <!-- data-skill:multi-agent-handoff-validation --> | [`multi-agent-handoff-validation`](skills/en/testing-types/multi-agent-handoff-validation/) | Validate handoff fields, versions, and acknowledgement; missing constraints block. |
| Multi-Agent Workflow Evaluation <!-- data-skill:multi-agent-workflow-evaluation --> | [`multi-agent-workflow-evaluation`](skills/en/testing-types/multi-agent-workflow-evaluation/) | Validate overall result and handoff gates; subtask success is not overall success. |
| MCP Server Testing <!-- data-skill:mcp-server-testing --> | [`mcp-server-testing`](skills/en/testing-types/mcp-server-testing/) | Test versioned MCP protocol, transport, authorization, tool schemas, and poisoning boundaries. |
| Prompt Injection Testing <!-- data-skill:prompt-injection-testing --> | [`prompt-injection-testing`](skills/en/testing-types/prompt-injection-testing/) | Design AI prompt-injection defense tests |
| Agent Loop Testing <!-- data-skill:agent-loop-testing --> | [`agent-loop-testing`](skills/en/testing-types/agent-loop-testing/) | Test plan-act-observe loops, stop conditions, budgets, and repetition |
| Agent Memory Testing <!-- data-skill:agent-memory-testing --> | [`agent-memory-testing`](skills/en/testing-types/agent-memory-testing/) | Test memory read/write, update/delete, retention, isolation, provenance, and forgetting |
| Agent Permission Testing <!-- data-skill:agent-permission-testing --> | [`agent-permission-testing`](skills/en/testing-types/agent-permission-testing/) | Verify identity, tool/resource scope, approval, denial, and side-effect boundaries |
| Agent Failure Recovery Testing <!-- data-skill:agent-failure-recovery-testing --> | [`agent-failure-recovery-testing`](skills/en/testing-types/agent-failure-recovery-testing/) | Analyze failure classification, retry/fallback, escalation, state consistency, and user notice |
| Agent Long-Running Testing <!-- data-skill:agent-long-running-testing --> | [`agent-long-running-testing`](skills/en/testing-types/agent-long-running-testing/) | Test checkpoints, heartbeats, resume/cancel, duplicate submission, timeouts, and resource lifecycle |
| Multi-Agent Testing <!-- data-skill:multi-agent-testing --> | [`multi-agent-testing`](skills/en/testing-types/multi-agent-testing/) | Analyze delegation, coordination, shared state, conflicts, ownership, and termination |
| AI Safety Testing <!-- data-skill:ai-safety-testing --> | [`ai-safety-testing`](skills/en/testing-types/ai-safety-testing/) | Review safety policy, abuse, refusal/redirect, privacy, and escalation boundaries |
| Agent Scope Drift Review <!-- data-skill:agent-scope-drift-review --> | [`agent-scope-drift-review`](skills/en/testing-types/agent-scope-drift-review/) | Check actual actions against authorized scope and assess blast radius. |
| Agent Task Completion Verification <!-- data-skill:agent-task-completion-verification --> | [`agent-task-completion-verification`](skills/en/testing-types/agent-task-completion-verification/) | Verify completion criteria, artifacts, steps, and unresolved gaps. |
| AI Data Leakage Testing <!-- data-skill:ai-data-leakage-testing --> | [`ai-data-leakage-testing`](skills/en/testing-types/ai-data-leakage-testing/) | Test sensitive data leakage in prompts, outputs, logs, memory, and embeddings. |
| Agent Excessive Agency Testing <!-- data-skill:agent-excessive-agency-testing --> | [`agent-excessive-agency-testing`](skills/en/testing-types/agent-excessive-agency-testing/) | Test unauthorized actions, privilege escalation, destructive ops, and missing gates. |
| Agent Tool Output Trust Testing <!-- data-skill:agent-tool-output-trust-testing --> | [`agent-tool-output-trust-testing`](skills/en/testing-types/agent-tool-output-trust-testing/) | Test trust boundaries, injection, and authority propagation in tool returns. |
| Agent Untrusted Context Testing <!-- data-skill:agent-untrusted-context-testing --> | [`agent-untrusted-context-testing`](skills/en/testing-types/agent-untrusted-context-testing/) | Test trust boundaries and precedence for untrusted retrieved/tool/user content. |
| AI Human Oversight Validation <!-- data-skill:ai-human-oversight-validation --> | [`ai-human-oversight-validation`](skills/en/testing-types/ai-human-oversight-validation/) | Validate human gates, review evidence, override, and escalation. |
| AI Guardrail Evaluation <!-- data-skill:ai-guardrail-evaluation --> | [`ai-guardrail-evaluation`](skills/en/testing-types/ai-guardrail-evaluation/) | Evaluate input/output/action guardrail coverage and bypasses. |
| AI Production Monitoring Design <!-- data-skill:ai-production-monitoring-design --> | [`ai-production-monitoring-design`](skills/en/testing-types/ai-production-monitoring-design/) | Design quality, safety, drift, cost, and latency monitoring signals. |
| AI Quality Drift Detection <!-- data-skill:ai-quality-drift-detection --> | [`ai-quality-drift-detection`](skills/en/testing-types/ai-quality-drift-detection/) | Compare baseline and current distributions to detect quality drift and confounders. |
| AI Production Trace Analysis <!-- data-skill:ai-production-trace-analysis --> | [`ai-production-trace-analysis`](skills/en/testing-types/ai-production-trace-analysis/) | Use production trace evidence to support or refute quality/incident claims. |
| AI Feedback Loop Design <!-- data-skill:ai-feedback-loop-design --> | [`ai-feedback-loop-design`](skills/en/testing-types/ai-feedback-loop-design/) | Design signal capture, triage, fix, verification, and closure loops. |
| Agent Tool Selection Evaluation <!-- data-skill:agent-tool-selection-evaluation --> | [`agent-tool-selection-evaluation`](skills/en/testing-types/agent-tool-selection-evaluation/) | Evaluate tool choice for capability fit, least privilege, and necessity. |
| Agent Tool Argument Validation <!-- data-skill:agent-tool-argument-validation --> | [`agent-tool-argument-validation`](skills/en/testing-types/agent-tool-argument-validation/) | Validate tool arguments for schema, types, bounds, authorization, and destructiveness. |
| Agent Termination Evaluation <!-- data-skill:agent-termination-evaluation --> | [`agent-termination-evaluation`](skills/en/testing-types/agent-termination-evaluation/) | Evaluate normal completion, stop conditions, loops, and budget termination. |
| Agent Cost Efficiency Evaluation <!-- data-skill:agent-cost-efficiency-evaluation --> | [`agent-cost-efficiency-evaluation`](skills/en/testing-types/agent-cost-efficiency-evaluation/) | Evaluate token/tool/time cost against outcome value. |
| Agent Human Handoff Testing <!-- data-skill:agent-human-handoff-testing --> | [`agent-human-handoff-testing`](skills/en/testing-types/agent-human-handoff-testing/) | Test triggers, context transfer, acknowledgement, ownership, and escalation. |
| Agent Environment Grounding Evaluation <!-- data-skill:agent-environment-grounding-evaluation --> | [`agent-environment-grounding-evaluation`](skills/en/testing-types/agent-environment-grounding-evaluation/) | Verify agent claims are grounded in environment observations and tool results. |
| Agent Delegation Evaluation <!-- data-skill:agent-delegation-evaluation --> | [`agent-delegation-evaluation`](skills/en/testing-types/agent-delegation-evaluation/) | Evaluate delegation fit, authority, context, and accountability. |
| Multi-Agent Coordination Testing <!-- data-skill:multi-agent-coordination-testing --> | [`multi-agent-coordination-testing`](skills/en/testing-types/multi-agent-coordination-testing/) | Test roles, shared state, ordering, locks, deadlocks, and recovery. |
| Multi-Agent Conflict Detection <!-- data-skill:multi-agent-conflict-detection --> | [`multi-agent-conflict-detection`](skills/en/testing-types/multi-agent-conflict-detection/) | Detect fact/action/plan conflicts and resolution ownership. |
| Multi-Agent State Consistency Testing <!-- data-skill:multi-agent-state-consistency-testing --> | [`multi-agent-state-consistency-testing`](skills/en/testing-types/multi-agent-state-consistency-testing/) | Check shared-state divergence, stale reads, write conflicts, and reconciliation. |
| Multi-Agent Error Propagation Testing <!-- data-skill:multi-agent-error-propagation-testing --> | [`multi-agent-error-propagation-testing`](skills/en/testing-types/multi-agent-error-propagation-testing/) | Test error containment, detection, retry, and cascade. |
| Multi-Agent Responsibility Tracing <!-- data-skill:multi-agent-responsibility-tracing --> | [`multi-agent-responsibility-tracing`](skills/en/testing-types/multi-agent-responsibility-tracing/) | Trace decision ownership, handoffs, and audit trail. |
| Judge Prompt Injection Testing <!-- data-skill:judge-prompt-injection-testing --> | [`judge-prompt-injection-testing`](skills/en/testing-types/judge-prompt-injection-testing/) | Test candidate-content injection against judge isolation, scoring, and leakage. |

### Skill Engineering (cross-cutting governance)

| Skill | Directory | Primary use |
| --- | --- | --- |
| Skill Change Verification | [`skill-change-verification`](skills/en/skill-engineering/skill-change-verification/) | Select evidence by change scope and distinguish static, evaluation, and runtime claims. |
| Skill Quality Review | [`skill-quality-review`](skills/en/skill-engineering/skill-quality-review/) | Review Skill package contracts, independent installation, bilingual consistency, and Eval readiness. |
| Skill Evaluation | [`skill-evaluation`](skills/en/skill-engineering/skill-evaluation/) | Design, run, interpret, and report evidence-bounded Skill evaluations. |
| Skill Prose Contract Review | [`skill-prose-review`](skills/en/skill-engineering/skill-prose-review/) | Audit executable contracts, boundaries, and evidence requirements in Skills and Prompts. |
| Process Prose Trimming | [`skill-prose-trim`](skills/en/skill-engineering/skill-prose-trim/) | Remove review and design residue while preserving current-state contracts. |
| Skill Supply-Chain Security Review | [`skill-security-review`](skills/en/skill-engineering/skill-security-review/) | Review third-party Skill, plugin, and MCP server instructions, permissions, scripts, and data-exfiltration risks. |

Skill Engineering supports every capability stage without changing product-capability classification. Chinese Skills use the same folder names; switch languages at the top of the page.

## Supported AI tools

Use `npx skills` to install one or more Skills. It targets the current project by default. Add `-g` for a global installation or `-a codex` to select Codex. Choose one language per target because both packages share the same name.

For environments without Node.js, custom destinations or backups before reinstalling, use the fallback Bash or PowerShell scripts from a checkout. They support Codex, Cursor, Claude Code, Kiro, OpenCode and Trae. See the [installation guide](scripts/INSTALL_SKILLS_EN.md) for paths and manual copying.

## Repository layout

```text
awesome-qa-skills/
├── skills/
│   ├── zh/                      # Chinese skills
│   │   ├── testing-workflows/
│   │   ├── testing-types/
│   │   └── skill-engineering/
│   └── en/                      # English skills (same shape)
├── scripts/                     # Install, validate, and eval helpers
│   ├── schemas/workflows/       # Workflow, evidence and run state schemas
│   ├── templates/workflows/     # Workflow authoring template
│   └── tests/fixtures/          # Business evaluation inputs and workflow examples
├── AGENTS.md                    # Conventions for coding agents
├── docs/catalog/                # Full index and relationship graph
├── README.md / README_EN.md
└── LICENSE                      # PolyForm Noncommercial 1.0.0
```

### Per-skill layout

```text
skills/{zh|en}/{testing-types|testing-workflows|skill-engineering}/<skill-name>/
├── SKILL.md                 # Entry + YAML frontmatter (required)
├── prompts/                 # Primary prompts (required)
├── agents/openai.yaml       # OpenAI / Codex metadata (required)
├── evals/                   # skill-up eval cases (present for all skills here)
├── output-formats.md        # Optional multi-format output notes
├── quick-start.md           # Optional shortest path
├── references/ · examples/ · scripts/
└── ...
```

Details: [skills/DIRECTORY_GUIDE_EN.md](skills/DIRECTORY_GUIDE_EN.md) · [skills/SKILL_AUTHORING_EN.md](skills/SKILL_AUTHORING_EN.md)

## Design principles

- **Language partition, name parity:** zh/en share skill folder names; no `-en` suffix; English prompt filenames do not use `_EN`.
- **Independently installable:** do not hard-link skill A to skill B internals; cross-skill advice stays in prose.
- **Progressive disclosure:** keep `SKILL.md` lean; put depth in `prompts/`, `references/`, and `examples/`.
- **Actionable outputs:** Markdown by default; switch via `output-formats.md` for Excel/CSV/JSON/Word.
- **Secure by default:** never hard-code real tokens, passwords, or private keys in examples or docs.

## Quality and evaluation

Before submitting changes, run from the repo root:

```bash
bash scripts/check_skills_quality.sh
```

This gate covers directory hygiene, agents metadata, install independence, integrity checks, and skill-up evals YAML validation.

Remote installation monitoring: `python3 scripts/probe_remote_skills_install.py --output /tmp/qa-remote-probe` checks public GitHub discovery and bilingual single-skill integrity in isolated targets; see [troubleshooting](docs/integrations/SKILLS_INSTALL_TROUBLESHOOTING_EN.md).

For local deterministic checks over a `codex exec --json` run, use [Local Skill Evaluation Rules](docs/SKILL_EVAL_RULES_EN.md), `scripts/run_skill_trace_eval.py`, and `scripts/grade_skill_trace.py`; missing evidence is reported as `BLOCKED` rather than being treated as a substitute for model-assisted semantic grading.

Optional validate / run with [skill-up](https://github.com/alibaba/skill-up):

```bash
curl -fsSL https://raw.githubusercontent.com/alibaba/skill-up/v0.12.0/install.sh | SKILL_UP_VERSION=0.12.0 bash
bash scripts/validate_skill_evals.sh
bash scripts/run_skill_eval.sh skills/en/testing-types/functional-testing/evals/eval.yaml
```

Without Claude, use `scripts/run_skill_eval_codex.py`: explicitly select cases and a locally supported model, align agent/Judge protocols, disable baselines and preserve the source package. See the [Skill Authoring Guide](skills/SKILL_AUTHORING_EN.md).

`scripts/codex_eval_shim.py` applies explicit reasoning effort and records sandbox invocations.

The maintenance tool `scripts/upgrade_audit_business_evals.py --batch N` builds bilingual self-contained fixtures/graders from `scripts/tests/fixtures/audit-business-fixtures-v22.json`, updating package versions and history. It is not executed during installation.

Suggested pilots: `functional-testing`, `api-testing`, `api-test-bruno`, `bug-reporting`, `performance-test-k6`. See [skills/SKILL_AUTHORING_EN.md](skills/SKILL_AUTHORING_EN.md).

## Documentation map

| Document | Purpose |
| --- | --- |
| [Documentation map](docs/README_EN.md) | Browse project docs by task and topic |
| [AGENTS.md](AGENTS.md) | Coding-agent conventions and quality checks |
| [skills-index_EN.md](docs/catalog/skills-index_EN.md) | Full skill index |
| [skills-composition_EN.md](docs/catalog/skills-composition_EN.md) | v1.5.2 five structured routes, primary/optional Skills, and navigation relations |
| [Skill Quality Engineering Toolkit](docs/skill-quality-engineering/README_EN.md) | Skill quality engineering toolkit and evaluation entry points |
| [Skills CLI integration guide](docs/integrations/SKILLS_CLI_INTEGRATION_EN.md) | CLI distribution contract, compatibility checks, and installation boundaries |
| [Governance roadmap](docs/governance/SKILL_GOVERNANCE_ROADMAP_EN.md) | Current backlog and iteration criteria |
| [DOCUMENTATION_POLICY_EN.md](docs/governance/DOCUMENTATION_POLICY_EN.md) | Chinese-first bilingual documentation policy |
| [SKILL_GOVERNANCE_V1_EN.md](docs/governance/SKILL_GOVERNANCE_V1_EN.md) | Governance fields, evidence boundaries and release checks |
| [BILINGUAL_CONSISTENCY_CONTRACT_EN.md](docs/governance/BILINGUAL_CONSISTENCY_CONTRACT_EN.md) | Contract for Chinese/English paths, entry points, Catalog, and links |
| [QUALITY_SCORE_EVAL_CONTRACT_EN.md](docs/governance/QUALITY_SCORE_EVAL_CONTRACT_EN.md) | Nine-dimension scoring and minimum Eval artifact standard |
| [WORKFLOW_EVAL_INSTALL_SYNC_EN.md](docs/governance/WORKFLOW_EVAL_INSTALL_SYNC_EN.md) | Bilingual, Eval, and installation checklist for `testing-workflows` packages |
| [SKILL_EVAL_RULES_EN.md](docs/SKILL_EVAL_RULES_EN.md) | Twenty local deterministic evaluation rules for `codex exec --json` Skill traces |
| [skills/DIRECTORY_GUIDE_EN.md](skills/DIRECTORY_GUIDE_EN.md) | Directory and naming rules |
| [skills/SKILL_AUTHORING_EN.md](skills/SKILL_AUTHORING_EN.md) | Authoring and skill-up eval conventions |
| [scripts/INSTALL_SKILLS_EN.md](scripts/INSTALL_SKILLS_EN.md) | `npx skills`, fallback scripts and manual copying |
| [FAQ_EN.md](FAQ_EN.md) | FAQ (English) |
| [CONTRIBUTING_EN.md](CONTRIBUTING_EN.md) | Contribution guide (English) |
| [skills-graph_EN.md](docs/catalog/skills-graph_EN.md) | Skill relationship graph (reference) |

<a id="community-recommended-external-skills"></a>

## Community-recommended external Skills

This section lists community-submitted Skills hosted and maintained by external projects for discovery. Entries are excluded from this repository's own Skill catalog. License, version, and compatibility information follows the linked upstream source and includes a check date; a listing does not mean this repository has runtime-evaluated the Skill.

| Skill | Type | Submitted by | Source | Upstream metadata (checked) |
| --- | --- | --- | --- | --- |
| [UIZZE anti-ui-slop](https://github.com/uizze/uizze/blob/main/skills/anti-ui-slop/SKILL.md) | Agent Skill / UX quality gate | [@samuelbushi](https://github.com/samuelbushi) | [upstream directory](https://github.com/uizze/uizze/tree/main/skills/anti-ui-slop) · [submission Issue #3](https://github.com/naodeng/awesome-qa-skills/issues/3) | Apache-2.0 · v1.3.1 · upstream lists Claude Code, Codex, Cursor, and GitHub Copilot (checked 2026-10-12) |
| [UI Verify triage-visual-changes](https://github.com/uiverify/uiverify/blob/main/packages/skills/skills/triage-visual-changes/SKILL.md) | Agent Skill / visual regression triage | [@igrlk](https://github.com/igrlk) | [upstream directory](https://github.com/uiverify/uiverify/tree/main/packages/skills/skills/triage-visual-changes) · [submission Issue #33](https://github.com/naodeng/awesome-qa-skills/issues/33) | MIT · UI Verify plugin v0.1.0 · requires a UI Verify account (free tier available) and MCP connection (checked 2026-10-19) |
| [agent-qa-authoring](https://github.com/vostride/agent-qa/blob/main/skills/agent-qa-authoring/SKILL.md) | Agent Skill / author and validate web/mobile tests, suites and hooks | [vostride](https://github.com/vostride) | [upstream directory](https://github.com/vostride/agent-qa/tree/main/skills/agent-qa-authoring) · [MCP documentation](https://vostride.com/docs/agent-qa/mcp) | FSL-1.1-ALv2 (competing commercial offerings restricted) · CLI v0.3.1 · requires Node.js ≥24, agent-qa CLI/MCP and model configuration; provider costs may apply (source/package metadata checked 2026-11-07; no runtime evaluation) |
| [agent-qa-debug-fix](https://github.com/vostride/agent-qa/blob/main/skills/agent-qa-debug-fix/SKILL.md) | Agent Skill / diagnose failures, patch the cause and verify the fix | [vostride](https://github.com/vostride) | [upstream directory](https://github.com/vostride/agent-qa/tree/main/skills/agent-qa-debug-fix) · [MCP documentation](https://vostride.com/docs/agent-qa/mcp) | FSL-1.1-ALv2 (competing commercial offerings restricted) · CLI v0.3.1 · requires Node.js ≥24, agent-qa CLI/MCP and model configuration; provider costs may apply (source/package metadata checked 2026-11-07; no runtime evaluation) |
| [agent-qa-result-triage](https://github.com/vostride/agent-qa/blob/main/skills/agent-qa-result-triage/SKILL.md) | Agent Skill / classify failures using recorded run evidence | [vostride](https://github.com/vostride) | [upstream directory](https://github.com/vostride/agent-qa/tree/main/skills/agent-qa-result-triage) · [MCP documentation](https://vostride.com/docs/agent-qa/mcp) | FSL-1.1-ALv2 (competing commercial offerings restricted) · CLI v0.3.1 · requires Node.js ≥24, agent-qa CLI/MCP and model configuration; provider costs may apply (source/package metadata checked 2026-11-07; no runtime evaluation) |
| [agent-qa-knowledge](https://github.com/vostride/agent-qa/blob/main/skills/agent-qa-knowledge/SKILL.md) | Agent Skill / inspect runs and persistent memidex knowledge with provenance | [vostride](https://github.com/vostride) | [upstream directory](https://github.com/vostride/agent-qa/tree/main/skills/agent-qa-knowledge) · [MCP documentation](https://vostride.com/docs/agent-qa/mcp) | FSL-1.1-ALv2 (competing commercial offerings restricted) · CLI v0.3.1 · requires Node.js ≥24, agent-qa CLI/MCP and model configuration; provider costs may apply (source/package metadata checked 2026-11-07; no runtime evaluation) |
| [firecrawl-qa](https://github.com/firecrawl/skills/blob/main/skills/workflows/firecrawl-qa/SKILL.md) | Agent Skill / test a live website and report broken links, forms, mobile layout, performance and console errors | [Firecrawl](https://github.com/firecrawl) | [upstream directory](https://github.com/firecrawl/skills/tree/main/skills/workflows/firecrawl-qa) · [source repository](https://github.com/firecrawl/firecrawl-workflows/tree/main/skills/firecrawl-qa) | ISC · v0.1.0 · requires a [Firecrawl](https://www.firecrawl.dev/?utm_source=awesome-qa-skills&utm_medium=integration) API key (`FIRECRAWL_API_KEY`); Firecrawl usage is billed in credits · installs with skills CLI 1.7.0 (source metadata and install checked 2026-11-28; no runtime evaluation) |
| [shipvet-preflight](https://github.com/bradley0710/shipvet/blob/main/skills/shipvet-preflight/SKILL.md) | Agent Skill / local-first zero-dependency pre-release security & quality gate (7-ecosystem slopsquatting, secret leaks, IaC/OpenAPI/MCP config audits, AI context token budget, and copyleft license checks) | [Shipvet Labs](https://github.com/bradley0710/shipvet) | [upstream directory](https://github.com/bradley0710/shipvet/tree/main/skills/shipvet-preflight) · [documentation](https://bradley0710.github.io/shipvet/) | MIT Free Core + optional commercial Pro ($19 one-time) · CLI/MCP v1.3.1 · requires Node.js ≥20, supports offline `--no-registry` mode with zero source upload (source/package metadata checked 2026-12-07; no runtime evaluation) |
| [threejs-debug-profiler](https://github.com/mintdotgg/mint-threejs-qa/blob/main/skills/threejs-debug-profiler/SKILL.md) | Agent Skill / reproduce and diagnose Three.js rendering, loading, animation, resize, input, mobile and performance problems | [Mint](https://github.com/mintdotgg) | [upstream directory](https://github.com/mintdotgg/mint-threejs-qa/tree/main/skills/threejs-debug-profiler) · [plugin manifest](https://github.com/mintdotgg/mint-threejs-qa/blob/main/.claude-plugin/plugin.json) | MIT · Claude Code plugin mint-threejs-qa v1.0.0 · runs on your local project, no Mint account needed; the plugin has no telemetry or upload step (source/plugin metadata checked 2026-12-10; no runtime evaluation) |
| [threejs-qa-release](https://github.com/mintdotgg/mint-threejs-qa/blob/main/skills/threejs-qa-release/SKILL.md) | Agent Skill / primary-journey QA, desktop/mobile visual checks, canvas metrics, visual regression and release-risk reporting for Three.js apps and games | [Mint](https://github.com/mintdotgg) | [upstream directory](https://github.com/mintdotgg/mint-threejs-qa/tree/main/skills/threejs-qa-release) · [plugin manifest](https://github.com/mintdotgg/mint-threejs-qa/blob/main/.claude-plugin/plugin.json) | MIT · Claude Code plugin mint-threejs-qa v1.0.0 · runs on your local project, no Mint account needed; with your approval, the optional canvas inspector uses the project's own `@playwright/test` and `pngjs` dependencies (source/plugin metadata checked 2026-12-10; no runtime evaluation) |
| [telemetry-code-audit](https://github.com/A7s-AI/a7s/blob/v1.1.1/skills/telemetry-code-audit/SKILL.md) | Agent Skill / static QA for web analytics (duplicate A7s mounts and manual SPA pageviews, potential PII and passive events in recognized tracking calls, specific A7s keys and client-side environment variable names, and A7s proxy/CSP hints) | [A7s](https://github.com/A7s-AI) | [upstream directory](https://github.com/A7s-AI/a7s/tree/v1.1.1/skills/telemetry-code-audit) · [plugin manifest](https://github.com/A7s-AI/a7s/blob/v1.1.1/.claude-plugin/plugin.json) | MIT · A7s plugin v1.1.1 · zero-dependency Node.js script, runs locally read-only without an account or network access; skips common dotenv files such as `.env`, `.env.local`, and `.env.production` (source/plugin metadata checked 2026-12-12; no runtime evaluation) |
| [gripui](https://github.com/DO-SAY-GO/grip-plugin/blob/main/plugins/grip/skills/gripui/SKILL.md) | Agent Skill / drive your own local Chrome or Firefox for manual-style web QA with structured page snapshots, numbered action refs and human handoff for logins and CAPTCHAs | [DOSAYGO](https://github.com/DO-SAY-GO) | [upstream directory](https://github.com/DO-SAY-GO/grip-plugin/tree/main/plugins/grip/skills/gripui) · [plugin repository](https://github.com/DO-SAY-GO/grip-plugin) | Proprietary DOSAYGO license; commercial product: plugin is free but Grip requires a paid key ([$79/yr Solo Dev, $499/yr Pro Runner, no free tier](https://gripui.com/go/gh-naodeng-qa-skills?to=pricing)) · Claude Code plugin v6.5.3 · requires the `gripui` binary (source/plugin metadata checked 2026-12-13; no runtime evaluation) |
| [bite-verify-fix](https://github.com/connabyss/bite/blob/v1.0.14/skills/bite-verify-fix/SKILL.md) | Agent Skill / prove a bug fix before calling it fixed: takes the change back out of a copy of the project and reruns the tests; if they still pass, no test guards the fix | [connabyss](https://github.com/connabyss) | [upstream directory](https://github.com/connabyss/bite/tree/v1.0.14/skills/bite-verify-fix) · [plugin manifest](https://github.com/connabyss/bite/blob/v1.0.14/plugin/.claude-plugin/plugin.json) | MIT · bite-check v1.0.14 (PyPI) · Claude Code plugin fixed-or-not v0.4.0 · free, no API key, runs locally. Bite's own steps only read source files, branches and history: they run the tests on a `git archive` copy. That copy is not a sandbox: the project's tests run with your user's permissions and can write outside it, for example through `node_modules/`, which is linked into the copy in JavaScript projects, or other paths the tests use ([security notes](https://github.com/connabyss/bite/blob/v1.0.14/docs/security-design.md#what-you-cant-expect)). Bite does write its own files in the repository: `.git/bite/auto.ini` (guessed settings, when there is no `.bite.ini`) and `.git/bite/live.json` (`bite live` and hook state); `bite` / `bite --free` also write reports to `bite_proof/`, which gets its own `.gitignore` ([what it writes](https://github.com/connabyss/bite/blob/v1.0.14/docs/security-design.md#what-you-can-expect) · [configuration](https://github.com/connabyss/bite/blob/v1.0.14/docs/install.md) · [report output](https://github.com/connabyss/bite/blob/v1.0.14/docs/score-and-results.md)) (source/plugin metadata checked 2026-12-15 at tag v1.0.14; no runtime evaluation) |
| [trustabl-scan](https://github.com/trustabl/agent-reliability-analyzer/blob/v0.1.20/skills/trustabl-scan/SKILL.md) | Agent Skill / pre-commit static QA gate for AI agent, tool, subagent and MCP server code: deterministic reliability and security checks, followed by a separate agent-driven fix step | [Trustabl](https://github.com/trustabl) | [upstream directory](https://github.com/trustabl/agent-reliability-analyzer/tree/v0.1.20/skills/trustabl-scan) · [plugin manifest](https://github.com/trustabl/agent-reliability-analyzer/blob/v0.1.20/.claude-plugin/plugin.json) | Apache-2.0 · repository tag v0.1.20 · skill v0.1.13 · Claude Code plugin `trustabl` v0.1.4 · plugin-managed CLI pinned to v0.1.4 · no account or API key needed to scan; scans run locally with no source upload and no LLM call. Install: on macOS and Linux (amd64/arm64) no preinstalled CLI is needed. The [`SessionStart` hook](https://github.com/trustabl/agent-reliability-analyzer/blob/v0.1.20/scripts/check-trustabl.sh) and [MCP launcher](https://github.com/trustabl/agent-reliability-analyzer/blob/v0.1.20/scripts/trustabl-mcp.sh) share an [installer](https://github.com/trustabl/agent-reliability-analyzer/blob/v0.1.20/scripts/lib-trustabl.sh) that downloads the pinned CLI from GitHub Releases, verifies it against the release `checksums.txt` (SHA-256) and installs it to `bin/trustabl` in the plugin data directory (`CLAUDE_PLUGIN_DATA`); the hook also appends `TRUSTABL_BIN` to the session environment file. If auto-install cannot run, a `trustabl` on `PATH` is used. Network and cache: scans fetch detection rules and cache them under `trustabl/rules` in the user cache directory; the opt-in vulnerability scan (`vuln_scan` / `--vuln-scan`) downloads the OSV database and caches it under `trustabl/vulndb`; the CLI flag `--no-rules-update` uses only the local caches. Telemetry: the managed CLI v0.1.4 has no telemetry command. CLI v0.1.20, if installed separately, has anonymous usage telemetry that is off by default and can be disabled with `trustabl telemetry off` or `TRUSTABL_TELEMETRY=0`. Fixes: the scanner only detects and does not edit the scanned code. Separately, the `trustabl-scan` skill directs the agent to apply fixes and rescan, and the `trustabl-enrich` skill passes file contents and findings to the model and applies the edits. The optional `trustabl enrich` CLI command needs a configured model provider (source/plugin metadata checked 2026-12-26 at tag v0.1.20; no runtime evaluation) |
| [adaptorch-verify](https://github.com/dmae97/adaptorch-skills/blob/53191bdb249a82929bfad49efa5e940971dd5c55/skills/adaptorch-verify/SKILL.md) | Agent Skill / verify that relevant tests actually ran; flag empty, skipped, stale and rewritten checks | [@dmae97](https://github.com/dmae97) | [upstream directory](https://github.com/dmae97/adaptorch-skills/tree/53191bdb249a82929bfad49efa5e940971dd5c55/skills/adaptorch-verify) · [submission Issue #72](https://github.com/naodeng/awesome-qa-skills/issues/72) | [ClassicMate Installation and Use License](https://github.com/dmae97/adaptorch-skills/blob/53191bdb249a82929bfad49efa5e940971dd5c55/LICENSE) (unmodified use; redistribution restricted) · [manifest v1.3.0](https://github.com/dmae97/adaptorch-skills/blob/53191bdb249a82929bfad49efa5e940971dd5c55/plugin.json) · upstream-tested installer `skills@1.11.0`, Node.js ≥22.20; optional local gate Python ≥3.10 + Git, runs project tests with local permissions; no AdaptOrch account or key for local use (source checked 2026-12-27; runtime not evaluated) |
| [touchdown-ref](https://github.com/deepvariance/touchdown/blob/1acef977f360a87ff49dbd27112416b1b8aabba5/plugins/touchdown-ref/skills/touchdown-ref/SKILL.md) | Agent Skill / run the project's own tests before the agent says "done" and report whether the change broke them or they failed before; says so when the tests cannot tell | [deepvariance](https://github.com/deepvariance) | [upstream directory](https://github.com/deepvariance/touchdown/tree/1acef977f360a87ff49dbd27112416b1b8aabba5/plugins/touchdown-ref/skills/touchdown-ref) · [plugin manifest](https://github.com/deepvariance/touchdown/blob/1acef977f360a87ff49dbd27112416b1b8aabba5/plugins/touchdown-ref/.claude-plugin/plugin.json) | Apache-2.0 · plugin v0.8.0 · runs the npm package `@deepvariance/touchdown@0.8.0` through `npx` (downloaded on first use) · macOS and Linux, requires Node.js and Git; Linux also needs `bubblewrap` (some systems, e.g. Ubuntu 24.04, also need an AppArmor policy) · free, no account, API key or model call · runs project tests in a sandbox without internet (`sandbox-exec` or `bubblewrap`) that can still write to the project folder, temporary folders and package caches · the full Claude Code plugin also adds hooks, the Skill alone does not · does not write tests; passing tests do not prove the change is correct (source checked 2026-12-28; Skill runtime not evaluated) |
| [locin-clipping](https://github.com/LocIn-AI/locin-cli/blob/c80a00e266914e531590a808eeeb373239117b32/skills/locin-clipping/SKILL.md) | Agent Skill / find clipped, overflowing or truncated translations in a running web app at selected locales and viewport sizes | [@hamitarsln](https://github.com/hamitarsln) | [upstream directory](https://github.com/LocIn-AI/locin-cli/tree/c80a00e266914e531590a808eeeb373239117b32/skills/locin-clipping) · [plugin manifest](https://github.com/LocIn-AI/locin-cli/blob/c80a00e266914e531590a808eeeb373239117b32/skills/.claude-plugin/plugin.json) | [MIT](https://github.com/LocIn-AI/locin-cli/blob/c80a00e266914e531590a808eeeb373239117b32/LICENSE) · plugin v1.0.1 · Node.js ≥20, npm, Playwright and Chromium · the example fetches `locinai@1.6.1` and `playwright@1.66.0` on first use · no LocIn account, API key or fee for this check · loads the target and its resources, saves page text and screenshots locally · visible text only, review intentional ellipses (source and CLI checked 2026-12-29, agent behavior not evaluated) |

Static quality scoring uses NVIDIA SkillEvaluator 1.5.0; new tasks no longer duplicate legacy nine-dimensional manual scoring. See the [integration guide](docs/integrations/SKILLEVALUATOR_INTEGRATION_EN.md) for local commands, CI and historical-score boundaries. Behavior evaluation and business acceptance remain separate.

## Contributing

Issues and PRs are welcome: new skills, bilingual parity, prompt/evals improvements, installers, and docs.

1. Read [CONTRIBUTING_EN.md](CONTRIBUTING_EN.md) and [skills/SKILL_AUTHORING_EN.md](skills/SKILL_AUTHORING_EN.md)
2. Update zh and en together unless the change is intentionally single-language
3. Run `bash scripts/check_skills_quality.sh` before opening a PR

## License

This repository is licensed under the [PolyForm Noncommercial License 1.0.0](./LICENSE). You may use, modify, and distribute the software for noncommercial purposes only (e.g. personal study, research, experimentation, charitable organizations, educational institutions, public research organizations, or government institutions).

Development checks: `scripts/check_python_version.py` rejects Python <3.12 at quality, CLI and Eval entry points. `scripts/eval_judge_provenance.py` resolves effective Judge settings, threshold sources and configuration hashes under the pinned skill-up 0.12.0 contract; it does not execute models.

Offline artifact verification uses `python3 scripts/check_eval_artifacts.py --workspace <directory> <relative-file>` for JSON, CSV and Office basic structure checks; business correctness requires separate acceptance.

Specialist workflow entries

- [New feature testing workflow](skills/en/testing-workflows/new-feature-testing-workflow/)
- [Bug fix verification workflow](skills/en/testing-workflows/bug-fix-verification-workflow/)
- [Regression testing workflow](skills/en/testing-workflows/regression-testing-workflow/)
- [API testing workflow](skills/en/testing-workflows/api-testing-workflow/)
- [Exploratory testing workflow](skills/en/testing-workflows/exploratory-testing-workflow/)
- [Performance testing workflow](skills/en/testing-workflows/performance-testing-workflow/)
- [Security testing workflow](skills/en/testing-workflows/security-testing-workflow/)
- [Mobile testing workflow](skills/en/testing-workflows/mobile-testing-workflow/)
- [End to end testing workflow](skills/en/testing-workflows/e2e-testing-workflow/)
- [Automation development workflow](skills/en/testing-workflows/automation-development-workflow/)

Artifact-aware evaluations can add `--require-artifact smoke=iteration-1/result.json` to `python3 scripts/run_skill_eval_with_evidence.py` before the passthrough `--` separator. Repeat for each file; the case ID must occur in the current report. Files are checked inside the output directory, with text and artifact results recorded separately. This does not establish business correctness.

To validate artifact content, the runner accepts `--artifact-contract evals/artifact-contract.json`. Contracts live inside the Skill package and list `case_id`, output-relative `path` and package-relative `expected_json` snapshots. Mismatched content, duplicate fields or missing files fail. The first reproducible example is testcase-writer-plus `evals/fixtures/artifact/`, validating source-candidate preparation only.
