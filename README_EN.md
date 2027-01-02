<div align="right"><strong><a href="./README.md">🇨🇳中文</a></strong> | <strong>🇬🇧English</strong></div>

# Awesome QA Skills

**317 bilingual testing Skills** for Codex, Cursor, Claude Code and other AI tools. Install one Skill for a specific task or use a workflow to organize testing from requirements review to production verification.

[![License: PolyForm Noncommercial 1.0.0](https://img.shields.io/badge/License-PolyForm%20Noncommercial%201.0.0-blue.svg)](./LICENSE)
[![Skills](https://img.shields.io/badge/skills-634%20(zh%2Ben)-0A7EA4)](./docs/catalog/skills-index_EN.md)
[![Workflows](https://img.shields.io/badge/workflows-25-informational)](./skills/en/testing-workflows/)
[![Testing types](https://img.shields.io/badge/testing%20types-286-informational)](./skills/en/testing-types/)
[![Skill engineering](https://img.shields.io/badge/skill%20engineering-6-informational)](./skills/en/skill-engineering/)
[![skills.sh](https://skills.sh/b/naodeng/awesome-qa-skills)](https://skills.sh/naodeng/awesome-qa-skills)

**Latest release:** [Latest](https://github.com/naodeng/awesome-qa-skills/releases/latest) · **Online directory:** [https://inaodeng.com/qaskills/](https://inaodeng.com/qaskills/)

[Quick start](#quick-start) · [Find a Skill](#find-a-skill-by-task) · [Workflows](#typical-workflows) · [All Skills](#complete-skill-catalog) · [Community](#community-recommended-external-skills) · [Installation](scripts/INSTALL_SKILLS_EN.md)

<p align="center"><img src="social-preview.jpg" width="520" alt="Awesome QA Skills bilingual software testing library"></p>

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

Choose one language per target. Select your current project and AI tool when prompted. Run `npx skills list` in the project and look for `functional-testing`. For a global install, use `npx skills list -g`.

See the [installation guide](scripts/INSTALL_SKILLS_EN.md) for more tools, languages, and installation methods.

### First use

Ask the tool you selected:

> Use functional-testing to check login. Five consecutive incorrect passwords lock the account for ten minutes. List boundary checks, expected results and open questions. Design only, without running tests.

Illustrative output:

| Check | Expectation or open question |
| --- | --- |
| Four consecutive failures | The lock threshold has not been reached |
| Fifth consecutive failure | Lock the account and record the start time |
| Correct password nine minutes into the lock | The account remains locked |
| Ten minutes elapsed | Confirm unlock behavior and timing boundaries before asserting the outcome |

This example shows a test design. A pass requires execution evidence.

## Why use Awesome QA Skills?

- **Start with what you have.** Choose a test approach and deliverable from a requirement, code change or defect report.
- **Install only what you need.** Each package carries its own instructions and resources. Workflows explain when to hand off work.
- **Make decisions reviewable.** Separate plans from executed checks, record missing evidence and flag risks that need human judgment.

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

## Typical workflows

Consider a login change that locks an account after consecutive failures. Agree on the lock and unlock rules, then use evidence to decide what to do next. This is an example handoff. Confirm execution at each step.

```mermaid
flowchart TD
    A[Requirements and acceptance criteria] --> B[Risk and test design]
    B --> C[Execute and record evidence]
    C --> D{Defect found?}
    D -->|Yes| E[Reproduce and verify the fix]
    E --> F[Change impact and regression]
    D -->|No| F
    F --> G[Release review and human decision]
    G -->|After approved deployment| H[Production verification]
```

| Scenario and entry point | Input | Focus | Deliverable |
| --- | --- | --- | --- |
| [New feature](skills/en/testing-workflows/new-feature-testing-workflow/) | Login rules and acceptance criteria | Fourth and fifth failures, lock expiry | Scenarios and open questions |
| [Fix verification](skills/en/testing-workflows/bug-fix-verification-workflow/) | Early unlock steps and both builds | Compare behavior before and after the fix | Reproduction evidence and verdict |
| [Regression](skills/en/testing-workflows/regression-testing-workflow/) | Counter change and affected entry points | Interactions between login, retry and password reset | Regression set and coverage gaps |
| [Release](skills/en/testing-workflows/release-testing-workflow/) | Approved scope, results and rollback plan | Required items, exclusions and residual risk | Go/no-go advice and post-release checks |

## What's included

Each language has **317 Skills**, for **634 Skill directories** across Chinese and English:

| Category | Count | Coverage |
| --- | ---: | --- |
| Testing workflows | 25 per language | Routing, requirement-to-test, PR review, change regression, iteration and release workflows, and quality perspectives |
| Testing types | 286 per language | Requirements and strategy, test cases, functional/API/UI, regression, performance, security, production quality, and AI/LLM/agent testing |
| Skill Engineering | 6 per language | Skill review, evaluation, change verification, and prose review |

Each Skill is an independently installable directory with a `SKILL.md`, primary prompt, and tool metadata; some also include examples, templates, scripts, and evaluation cases.

[Complete Skill catalog](docs/catalog/skills-index_EN.md) · [English Skills](skills/en/README.md) · [Skill graph](docs/catalog/skills-graph_EN.md)

Use `ai-assisted-testing` to carry out QA work with AI. To test an AI product itself, select a specialist Skill under AI Native QA Skills in the catalog.

### Four layers of QA

Choose a layer by the question you need to answer. Workflows connect stages, while Skill Engineering supports package maintenance.

| Layer | Question | Entry point |
| --- | --- | --- |
| Core QA | Are requirements testable? Which boundaries might be missed? | [Requirements analysis](skills/en/testing-types/requirements-analysis/) |
| Engineering QA | How can we turn checks into API, UI or automation tests? | [API testing](skills/en/testing-types/api-testing/) |
| Production Quality | Do critical paths still work after deployment? | [Production verification](skills/en/testing-types/production-verification/) |
| AI Native QA | How do we evaluate model responses, agent behavior and tool use? | [Agent testing](skills/en/testing-types/ai-agent-testing/) |

## Complete Skill catalog

Expand a category to see each purpose. Open the English package by name or copy its name for `--skill`. The [bilingual index](docs/catalog/skills-index_EN.md) links to both languages.

<!-- BEGIN generated skill catalog -->

<details>
<summary><strong>Cross-phase workflows</strong> (25)</summary>

**Discovery**

| Skill | Purpose |
| --- | --- |
| [`discover-testing`](skills/en/testing-workflows/discover-testing/) <!-- data-skill:discover-testing --> | Route a request to the right testing skill before execution. |
| [`requirement-to-test`](skills/en/testing-workflows/requirement-to-test/) <!-- data-skill:requirement-to-test --> | Connect requirement quality, testability, strategy, case design, and traceability. |
| [`product-quality-perspective`](skills/en/testing-workflows/product-quality-perspective/) <!-- data-skill:product-quality-perspective --> | Identify user value, business rules, acceptance gaps, and decision risks across product quality stages. |
| [`qa-quality-perspective`](skills/en/testing-workflows/qa-quality-perspective/) <!-- data-skill:qa-quality-perspective --> | Assesses testability, risk-based coverage, defect risk, and evidence-bound quality conclusions across QA stages. |
| [`ux-quality-perspective`](skills/en/testing-workflows/ux-quality-perspective/) <!-- data-skill:ux-quality-perspective --> | Identify information architecture, interaction-state, consistency, responsive, and accessibility risks across quality stages. |
| [`technical-quality-perspective`](skills/en/testing-workflows/technical-quality-perspective/) <!-- data-skill:technical-quality-perspective --> | Produces evidence-backed technical quality findings for a selected delivery stage. |

**Development**

| Skill | Purpose |
| --- | --- |
| [`daily-testing-workflow`](skills/en/testing-workflows/daily-testing-workflow/) <!-- data-skill:daily-testing-workflow --> | Plan daily testing, track execution, report defects and hand off outstanding work. |
| [`sprint-testing-workflow`](skills/en/testing-workflows/sprint-testing-workflow/) <!-- data-skill:sprint-testing-workflow --> | Coordinate QA from sprint planning through review and retrospective. |
| [`tdd-quality-workflow`](skills/en/testing-workflows/tdd-quality-workflow/) <!-- data-skill:tdd-quality-workflow --> | Guide Red, Green, and Refactor with inspectable test and quality evidence. |
| [`project-delivery-perspective`](skills/en/testing-workflows/project-delivery-perspective/) <!-- data-skill:project-delivery-perspective --> | Capture attributable delivery constraints and actions for supported strategy and report-review stages without changing quality facts. |
| [`pr-quality-review`](skills/en/testing-workflows/pr-quality-review/) <!-- data-skill:pr-quality-review --> | Combine code review, test impact, test effectiveness, and evidence gates. |
| [`change-to-regression`](skills/en/testing-workflows/change-to-regression/) <!-- data-skill:change-to-regression --> | Produce pre-change guardrails or derive regression scope and uncovered risk from an implemented change. |

**Release**

| Skill | Purpose |
| --- | --- |
| [`release-testing-workflow`](skills/en/testing-workflows/release-testing-workflow/) <!-- data-skill:release-testing-workflow --> | Check release scope, quality evidence and rollback readiness to advise on go/no-go and monitoring. |
| [`ai-feature-release-workflow`](skills/en/testing-workflows/ai-feature-release-workflow/) <!-- data-skill:ai-feature-release-workflow --> | Plan an evidence-backed path from AI evaluation gates through staged rollout, online monitoring, and rollback readiness. |
| [`multi-role-quality-synthesis`](skills/en/testing-workflows/multi-role-quality-synthesis/) <!-- data-skill:multi-role-quality-synthesis --> | Combine role reports into a source-preserving quality synthesis |

**Specialist workflows**

| Skill | Purpose |
| --- | --- |
| [`new-feature-testing-workflow`](skills/en/testing-workflows/new-feature-testing-workflow/) <!-- data-skill:new-feature-testing-workflow --> | Turn requirements and acceptance criteria into coverage, execution evidence and release risks. |
| [`bug-fix-verification-workflow`](skills/en/testing-workflows/bug-fix-verification-workflow/) <!-- data-skill:bug-fix-verification-workflow --> | Reproduce the defect, compare results before and after the fix, and check affected features. |
| [`regression-testing-workflow`](skills/en/testing-workflows/regression-testing-workflow/) <!-- data-skill:regression-testing-workflow --> | Map change impact, select regression tests and report failures, coverage gaps and residual risks. |
| [`api-testing-workflow`](skills/en/testing-workflows/api-testing-workflow/) <!-- data-skill:api-testing-workflow --> | Derive positive and negative cases from the API contract and verify responses and business state. |
| [`exploratory-testing-workflow`](skills/en/testing-workflows/exploratory-testing-workflow/) <!-- data-skill:exploratory-testing-workflow --> | Plan a risk-based charter, record session findings and choose follow-up investigations. |
| [`performance-testing-workflow`](skills/en/testing-workflows/performance-testing-workflow/) <!-- data-skill:performance-testing-workflow --> | Define workload and thresholds, then compare results with a baseline to assess capacity risks. |
| [`security-testing-workflow`](skills/en/testing-workflows/security-testing-workflow/) <!-- data-skill:security-testing-workflow --> | Confirm authorized scope, prioritize security checks and track remediation and retesting. |
| [`mobile-testing-workflow`](skills/en/testing-workflows/mobile-testing-workflow/) <!-- data-skill:mobile-testing-workflow --> | Select scenarios by device, OS and network, then report compatibility evidence and gaps. |
| [`e2e-testing-workflow`](skills/en/testing-workflows/e2e-testing-workflow/) <!-- data-skill:e2e-testing-workflow --> | Prepare data and environments for critical journeys and verify cross-system outcomes and cleanup. |
| [`automation-development-workflow`](skills/en/testing-workflows/automation-development-workflow/) <!-- data-skill:automation-development-workflow --> | Select automation candidates, design scripts and assertions, and plan CI integration and maintenance. |

</details>

<details>
<summary><strong>Core QA Skills — Quality foundation</strong> (53)</summary>

**Discovery and Requirements Analysis**

| Skill | Purpose |
| --- | --- |
| [`requirements-analysis`](skills/en/testing-types/requirements-analysis/) <!-- data-skill:requirements-analysis --> | Analyze requirements, identify test points, boundaries, dependencies, and risks before test design. |
| [`requirements-analysis-plus`](skills/en/testing-types/requirements-analysis-plus/) <!-- data-skill:requirements-analysis-plus --> | Parse Word/HTML/JSON/Markdown/Excel requirements and produce a structured analysis. |

**Solution Design and Test Strategy**

| Skill | Purpose |
| --- | --- |
| [`test-strategy`](skills/en/testing-types/test-strategy/) <!-- data-skill:test-strategy --> | Define a test strategy covering scope, methods, resources, risks, and quality gates. |
| [`one-page-test-strategy`](skills/en/testing-types/one-page-test-strategy/) <!-- data-skill:one-page-test-strategy --> | Show seven lifecycle stages, functionality/performance/security, test quadrants, lean layers, and iteration feedback on one page. |
| [`test-strategy-plus`](skills/en/testing-types/test-strategy-plus/) <!-- data-skill:test-strategy-plus --> | Build a test strategy from requirements, analysis, technical designs and plans. |
| [`test-strategy-review`](skills/en/testing-types/test-strategy-review/) <!-- data-skill:test-strategy-review --> | Review test strategy evidence, separate blockers from conditions, and leave the final decision to a Human |

**Test Design and Preparation**

| Skill | Purpose |
| --- | --- |
| [`test-case-writing`](skills/en/testing-types/test-case-writing/) <!-- data-skill:test-case-writing --> | Create high-quality test cases with normal, exception, and boundary scenarios. |
| [`test-case-importer`](skills/en/testing-types/test-case-importer/) <!-- data-skill:test-case-importer --> | Prepare traceable import previews from existing files or test-case exports. |
| [`test-case-retrieval`](skills/en/testing-types/test-case-retrieval/) <!-- data-skill:test-case-retrieval --> | Find and explain relevant candidates in accessible test assets. |
| [`testcase-writer-plus`](skills/en/testing-types/testcase-writer-plus/) <!-- data-skill:testcase-writer-plus --> | Write structured test cases from requirements and analysis artifacts. |
| [`test-case-reviewer`](skills/en/testing-types/test-case-reviewer/) <!-- data-skill:test-case-reviewer --> | Review test cases for completeness, clarity, maintainability, and missing scenarios. |
| [`test-case-reviewer-plus`](skills/en/testing-types/test-case-reviewer-plus/) <!-- data-skill:test-case-reviewer-plus --> | Review cases against requirements and strategy and produce a structured list of findings. |
| [`decision-table-testing`](skills/en/testing-types/decision-table-testing/) <!-- data-skill:decision-table-testing --> | Turn conditions, rules, actions, and outcomes into an auditable rule-combination set. |
| [`state-transition-testing`](skills/en/testing-types/state-transition-testing/) <!-- data-skill:state-transition-testing --> | Design traceable tests from states, events, transitions, and invalid paths. |
| [`boundary-value-testing`](skills/en/testing-types/boundary-value-testing/) <!-- data-skill:boundary-value-testing --> | Select a minimal, risk-focused boundary test set from a boundary model. |
| [`equivalence-partitioning`](skills/en/testing-types/equivalence-partitioning/) <!-- data-skill:equivalence-partitioning --> | Partition the input space into explainable, coverable equivalence classes. |
| [`pairwise-testing`](skills/en/testing-types/pairwise-testing/) <!-- data-skill:pairwise-testing --> | Control multi-parameter combination growth with pairwise interaction coverage. |
| [`combinatorial-testing`](skills/en/testing-types/combinatorial-testing/) <!-- data-skill:combinatorial-testing --> | Select a combination-coverage strategy from interaction strength and risk. |
| [`model-based-testing`](skills/en/testing-types/model-based-testing/) <!-- data-skill:model-based-testing --> | Derive traceable tests from state, workflow, or behavioral models. |
| [`property-based-testing`](skills/en/testing-types/property-based-testing/) <!-- data-skill:property-based-testing --> | Verify properties with invariants, generation strategies, and shrinking rules. |
| [`metamorphic-testing`](skills/en/testing-types/metamorphic-testing/) <!-- data-skill:metamorphic-testing --> | Use input transformations and relation assertions when a reliable oracle is missing. |
| [`test-obligation-extraction`](skills/en/testing-types/test-obligation-extraction/) <!-- data-skill:test-obligation-extraction --> | Decompose requirements, acceptance criteria, and business rules into traceable, independently judgeable obligations. |
| [`test-oracle-design`](skills/en/testing-types/test-oracle-design/) <!-- data-skill:test-oracle-design --> | Define independent decision bases, observable postconditions, counterexamples, and blind spots for obligations. |
| [`fake-test-detection`](skills/en/testing-types/fake-test-detection/) <!-- data-skill:fake-test-detection --> | Statically detect empty, skipped, always-true, swallowed, and mock-only tests with locatable evidence. |
| [`test-oracle-validation`](skills/en/testing-types/test-oracle-validation/) <!-- data-skill:test-oracle-validation --> | Validate oracles derive from authority, detect the target fault, and avoid false oracles. |
| [`test-implementation-coupling-review`](skills/en/testing-types/test-implementation-coupling-review/) <!-- data-skill:test-implementation-coupling-review --> | Identify excessive coupling to internals, mocks, and structure. |
| [`test-mock-effectiveness-analysis`](skills/en/testing-types/test-mock-effectiveness-analysis/) <!-- data-skill:test-mock-effectiveness-analysis --> | Assess mock fidelity, contract drift, and over-mocking risk. |
| [`test-data-representativeness-review`](skills/en/testing-types/test-data-representativeness-review/) <!-- data-skill:test-data-representativeness-review --> | Review sample representativeness across population, strata, edges, and bias. |
| [`test-case-semantic-deduplication`](skills/en/testing-types/test-case-semantic-deduplication/) <!-- data-skill:test-case-semantic-deduplication --> | Merge semantically duplicate cases while preserving unique obligation coverage. |
| [`test-boundary-coverage-review`](skills/en/testing-types/test-boundary-coverage-review/) <!-- data-skill:test-boundary-coverage-review --> | Check upper/lower bounds, neighbors, and max+1 boundary gaps. |
| [`test-negative-path-effectiveness`](skills/en/testing-types/test-negative-path-effectiveness/) <!-- data-skill:test-negative-path-effectiveness --> | Assess detection of invalid input, failures, permissions, and recovery paths. |
| [`test-coverage-illusion-analysis`](skills/en/testing-types/test-coverage-illusion-analysis/) <!-- data-skill:test-coverage-illusion-analysis --> | Identify coverage illusions from weak assertions, unreachable paths, and mocks. |

**Test Execution and Analysis**

| Skill | Purpose |
| --- | --- |
| [`functional-testing`](skills/en/testing-types/functional-testing/) <!-- data-skill:functional-testing --> | Plan risk-based coverage for business flows, UI and data. Use test-case-writing for step-by-step cases. |
| [`api-testing`](skills/en/testing-types/api-testing/) <!-- data-skill:api-testing --> | Design API test plans or cases for REST, GraphQL, or gRPC interfaces. |
| [`manual-testing`](skills/en/testing-types/manual-testing/) <!-- data-skill:manual-testing --> | Plan manual or exploratory testing with charters, heuristics, and session records. |
| [`mobile-testing`](skills/en/testing-types/mobile-testing/) <!-- data-skill:mobile-testing --> | Design mobile test plans for iOS or Android covering functionality, compatibility, performance, network, and security. |
| [`accessibility-testing`](skills/en/testing-types/accessibility-testing/) <!-- data-skill:accessibility-testing --> | Design accessibility testing against WCAG, keyboard navigation, and assistive technology scenarios. |
| [`security-testing`](skills/en/testing-types/security-testing/) <!-- data-skill:security-testing --> | Design security testing around OWASP risks, vulnerability scanning, and penetration scenarios. |
| [`test-execution-evidence-collection`](skills/en/testing-types/test-execution-evidence-collection/) <!-- data-skill:test-execution-evidence-collection --> | Define the collection manifest for commands, exit codes, artifact hashes, and run identity. |
| [`test-result-provenance-review`](skills/en/testing-types/test-result-provenance-review/) <!-- data-skill:test-result-provenance-review --> | Check whether artifacts belong to the claimed commit, run, environment, and time. |
| [`test-evidence-integrity-review`](skills/en/testing-types/test-evidence-integrity-review/) <!-- data-skill:test-evidence-integrity-review --> | Check whether a claim is backed by a complete, consistent, untampered evidence chain. |
| [`ai-test-failure-triage`](skills/en/testing-types/ai-test-failure-triage/) <!-- data-skill:ai-test-failure-triage --> | Classify a failure before repair. Never weaken a test to get green. |
| [`ai-test-repair`](skills/en/testing-types/ai-test-repair/) <!-- data-skill:ai-test-repair --> | Propose a minimal test-side repair that preserves the original oracle. |
| [`test-repair-validation`](skills/en/testing-types/test-repair-validation/) <!-- data-skill:test-repair-validation --> | Independently validate root cause, oracle preservation, and regression. |
| [`self-healing-test-review`](skills/en/testing-types/self-healing-test-review/) <!-- data-skill:self-healing-test-review --> | Review automated healing for masked defects and scope drift. |
| [`contract-drift-analysis`](skills/en/testing-types/contract-drift-analysis/) <!-- data-skill:contract-drift-analysis --> | Detect producer/consumer schema and version drift with compatibility. |
| [`business-workflow-testing`](skills/en/testing-types/business-workflow-testing/) <!-- data-skill:business-workflow-testing --> | Cover end-to-end business paths, roles, states, approvals, and exceptions. |
| [`cross-system-e2e-testing`](skills/en/testing-types/cross-system-e2e-testing/) <!-- data-skill:cross-system-e2e-testing --> | Cover multi-system contracts, identity, handoff, timing, and compensation. |
| [`distributed-transaction-testing`](skills/en/testing-types/distributed-transaction-testing/) <!-- data-skill:distributed-transaction-testing --> | Cover saga/2PC/outbox, retries, idempotency, and compensation failures. |
| [`business-state-consistency-testing`](skills/en/testing-types/business-state-consistency-testing/) <!-- data-skill:business-state-consistency-testing --> | Verify state machines, invariants, concurrent transitions, and reconciliation. |

**Release, Defects, and Reporting**

| Skill | Purpose |
| --- | --- |
| [`bug-reporting`](skills/en/testing-types/bug-reporting/) <!-- data-skill:bug-reporting --> | Write clear, reproducible bug reports with steps, environment details, and evidence. |
| [`test-reporting`](skills/en/testing-types/test-reporting/) <!-- data-skill:test-reporting --> | Report test status and risks. AI evaluation claims include model, prompt, dataset, judge, run, sampling, token cost, and execution-state evidence. |
| [`test-report-review`](skills/en/testing-types/test-report-review/) <!-- data-skill:test-report-review --> | Check test and AI evaluation source versions, run IDs, and raw evidence, preserving a Human-pending recommendation when conflicts exist. |

</details>

<details>
<summary><strong>Engineering QA Skills — Quality engineering</strong> (146)</summary>

**Requirements and Shift Left**

| Skill | Purpose |
| --- | --- |
| [`acceptance-criteria-review`](skills/en/testing-types/acceptance-criteria-review/) <!-- data-skill:acceptance-criteria-review --> | Review acceptance-criteria gaps and verifiability |
| [`requirement-gap-analysis`](skills/en/testing-types/requirement-gap-analysis/) <!-- data-skill:requirement-gap-analysis --> | Identify requirement gaps, conflicts, and impact |
| [`quality-risk-analysis`](skills/en/testing-types/quality-risk-analysis/) <!-- data-skill:quality-risk-analysis --> | Identify and rank evidence-based quality risks |
| [`testability-analysis`](skills/en/testing-types/testability-analysis/) <!-- data-skill:testability-analysis --> | Assess testability and prioritized blockers |
| [`requirement-quality-review`](skills/en/testing-types/requirement-quality-review/) <!-- data-skill:requirement-quality-review --> | Review completeness, clarity, verifiability, feasibility, scope, and evidence quality before design or testing |
| [`requirement-ambiguity-analysis`](skills/en/testing-types/requirement-ambiguity-analysis/) <!-- data-skill:requirement-ambiguity-analysis --> | Detect ambiguity in actors, objects, conditions, quantities, timing, states, and acceptance language |
| [`requirement-consistency-analysis`](skills/en/testing-types/requirement-consistency-analysis/) <!-- data-skill:requirement-consistency-analysis --> | Compare terminology, identifiers, formats, states, rules, and behavior across sources |
| [`requirement-conflict-detection`](skills/en/testing-types/requirement-conflict-detection/) <!-- data-skill:requirement-conflict-detection --> | Detect mutually exclusive requirement rules while preserving the Human decision boundary |
| [`requirement-traceability-analysis`](skills/en/testing-types/requirement-traceability-analysis/) <!-- data-skill:requirement-traceability-analysis --> | Map requirements bidirectionally to acceptance, design, code, tests, defects, and evidence |
| [`business-rule-extraction`](skills/en/testing-types/business-rule-extraction/) <!-- data-skill:business-rule-extraction --> | Extract sourced, scoped, exception-aware business rules from requirements, policy, and process material |
| [`technical-design-quality-review`](skills/en/testing-types/technical-design-quality-review/) <!-- data-skill:technical-design-quality-review --> | Review technical design boundaries, failures, data, security, performance, and operability |
| [`api-design-quality-review`](skills/en/testing-types/api-design-quality-review/) <!-- data-skill:api-design-quality-review --> | Review API contracts, errors, auth, idempotency, pagination, versioning, and consumer impact |
| [`database-design-quality-review`](skills/en/testing-types/database-design-quality-review/) <!-- data-skill:database-design-quality-review --> | Review models, constraints, indexes, lifecycle, concurrency, migrations, and recovery design |
| [`observability-design-review`](skills/en/testing-types/observability-design-review/) <!-- data-skill:observability-design-review --> | Review signals, dimensions, semantics, alerts, privacy, cardinality, sampling, and retention |
| [`error-handling-design-review`](skills/en/testing-types/error-handling-design-review/) <!-- data-skill:error-handling-design-review --> | Review failure modes, retries, fallback, propagation, consistency, and telemetry design |
| [`test-scope-analysis`](skills/en/testing-types/test-scope-analysis/) <!-- data-skill:test-scope-analysis --> | Define test inclusions, exclusions, depth, dependencies, and residual risk from goals and evidence |
| [`test-gap-analysis`](skills/en/testing-types/test-gap-analysis/) <!-- data-skill:test-gap-analysis --> | Discover test obligations that are not sufficiently protected by intent or execution evidence |
| [`risk-based-testing`](skills/en/testing-types/risk-based-testing/) <!-- data-skill:risk-based-testing --> | Translate risk evidence into test priority, method, depth, and scope tradeoffs |
| [`edge-case-discovery`](skills/en/testing-types/edge-case-discovery/) <!-- data-skill:edge-case-discovery --> | Discover boundary candidates from requirement, state, time, resource, and platform evidence |
| [`negative-scenario-discovery`](skills/en/testing-types/negative-scenario-discovery/) <!-- data-skill:negative-scenario-discovery --> | Discover invalid, denied, failed, degraded, and recovery candidates from product evidence |

**Reliability and Security — 可靠性与安全**

| Skill | Purpose |
| --- | --- |
| [`reliability-testing`](skills/en/testing-types/reliability-testing/) <!-- data-skill:reliability-testing --> | Analyze reliability objectives, failure modes, and evidence readiness. |
| [`resilience-testing`](skills/en/testing-types/resilience-testing/) <!-- data-skill:resilience-testing --> | Analyze degradation, resilience, and bounded recovery evidence. |
| [`chaos-testing`](skills/en/testing-types/chaos-testing/) <!-- data-skill:chaos-testing --> | Design controlled fault-injection hypotheses and safety boundaries. |
| [`failover-testing`](skills/en/testing-types/failover-testing/) <!-- data-skill:failover-testing --> | Identify primary-to-secondary failover paths, triggers, and recovery evidence. |
| [`recovery-testing`](skills/en/testing-types/recovery-testing/) <!-- data-skill:recovery-testing --> | Define recovery objectives, evidence gaps, and validation preparation. |
| [`retry-testing`](skills/en/testing-types/retry-testing/) <!-- data-skill:retry-testing --> | Analyze retry safety, idempotency, backoff, and exhaustion behavior. |
| [`timeout-testing`](skills/en/testing-types/timeout-testing/) <!-- data-skill:timeout-testing --> | Analyze timeout budgets, cancellation, and downstream boundaries. |
| [`circuit-breaker-testing`](skills/en/testing-types/circuit-breaker-testing/) <!-- data-skill:circuit-breaker-testing --> | Analyze circuit-breaker states, fallback, and recovery evidence. |
| [`dependency-failure-testing`](skills/en/testing-types/dependency-failure-testing/) <!-- data-skill:dependency-failure-testing --> | Classify dependency failures and review isolation and fallback evidence. |
| [`disaster-recovery-testing`](skills/en/testing-types/disaster-recovery-testing/) <!-- data-skill:disaster-recovery-testing --> | Record disaster-recovery objectives, runbook, and restore-validation preparation. |
| [`authentication-testing`](skills/en/testing-types/authentication-testing/) <!-- data-skill:authentication-testing --> | Review identity proof, credential lifecycle, and authentication-failure evidence. |
| [`authorization-testing`](skills/en/testing-types/authorization-testing/) <!-- data-skill:authorization-testing --> | Review subject-resource-action decisions and privilege boundaries. |
| [`session-security-testing`](skills/en/testing-types/session-security-testing/) <!-- data-skill:session-security-testing --> | Review session lifecycle, fixation, expiry, and revocation risks. |
| [`api-security-testing`](skills/en/testing-types/api-security-testing/) <!-- data-skill:api-security-testing --> | Review API attack surface and security-contract boundaries. |
| [`security-requirement-review`](skills/en/testing-types/security-requirement-review/) <!-- data-skill:security-requirement-review --> | Review security-requirement traceability and testability. |
| [`threat-modeling`](skills/en/testing-types/threat-modeling/) <!-- data-skill:threat-modeling --> | Model assets, trust boundaries, threats, and mitigations. |
| [`secrets-exposure-review`](skills/en/testing-types/secrets-exposure-review/) <!-- data-skill:secrets-exposure-review --> | Review secret locations, lifecycle, and exposure evidence. |

**Quality Engineering and Productivity**

| Skill | Purpose |
| --- | --- |
| [`quality-gate-design`](skills/en/testing-types/quality-gate-design/) <!-- data-skill:quality-gate-design --> | Define evidence-based pass, block, escalation, and exception rules |
| [`quality-metrics-design`](skills/en/testing-types/quality-metrics-design/) <!-- data-skill:quality-metrics-design --> | Define metrics, denominators, sources, freshness, and interpretation boundaries |
| [`quality-dashboard-design`](skills/en/testing-types/quality-dashboard-design/) <!-- data-skill:quality-dashboard-design --> | Design decision questions, panels, drill-downs, freshness, and alert semantics |
| [`quality-debt-analysis`](skills/en/testing-types/quality-debt-analysis/) <!-- data-skill:quality-debt-analysis --> | Analyze quality-debt origin, impact, age, ownership, and paydown tradeoffs |
| [`quality-maturity-assessment`](skills/en/testing-types/quality-maturity-assessment/) <!-- data-skill:quality-maturity-assessment --> | Assess quality-practice maturity and improvement gaps with evidence anchors |
| [`test-effectiveness-analysis`](skills/en/testing-types/test-effectiveness-analysis/) <!-- data-skill:test-effectiveness-analysis --> | Analyze test signals, risk coverage, missed-detection limits, and validation plans |
| [`evaluation-strategy-design`](skills/en/testing-types/evaluation-strategy-design/) <!-- data-skill:evaluation-strategy-design --> | Choose deterministic assertions, model evaluation, and human review by risk with stop conditions. |
| [`evaluation-dataset-design`](skills/en/testing-types/evaluation-dataset-design/) <!-- data-skill:evaluation-dataset-design --> | Define sampling frame, stratified quotas, dev/holdout split, and data card. |
| [`golden-dataset-construction`](skills/en/testing-types/golden-dataset-construction/) <!-- data-skill:golden-dataset-construction --> | Double labeling, adjudication, and frozen answers with provenance. |
| [`evaluation-rubric-design`](skills/en/testing-types/evaluation-rubric-design/) <!-- data-skill:evaluation-rubric-design --> | Define exclusive levels, observable anchors, hard fails, and abstention. |
| [`evaluation-metric-design`](skills/en/testing-types/evaluation-metric-design/) <!-- data-skill:evaluation-metric-design --> | Define numerator/denominator, direction, aggregation, and missing handling. |
| [`evaluation-dataset-quality-review`](skills/en/testing-types/evaluation-dataset-quality-review/) <!-- data-skill:evaluation-dataset-quality-review --> | Check duplicates, leakage, labels, sensitivity, and provenance. |
| [`evaluation-coverage-analysis`](skills/en/testing-types/evaluation-coverage-analysis/) <!-- data-skill:evaluation-coverage-analysis --> | Compute obligation coverage, gaps, unknowns, and stratified risk. |
| [`production-trace-to-eval`](skills/en/testing-types/production-trace-to-eval/) <!-- data-skill:production-trace-to-eval --> | Extract masked production traces and rebuild reproducible eval scenarios. |
| [`llm-judge-design`](skills/en/testing-types/llm-judge-design/) <!-- data-skill:llm-judge-design --> | Design isolated inputs, structured scoring, citations, and abstention. |
| [`llm-judge-calibration`](skills/en/testing-types/llm-judge-calibration/) <!-- data-skill:llm-judge-calibration --> | Calibrate with an independent set using confusion matrix, stratified error, and abstention. |
| [`llm-judge-bias-analysis`](skills/en/testing-types/llm-judge-bias-analysis/) <!-- data-skill:llm-judge-bias-analysis --> | Detect position, verbosity, self-preference, and similar bias with controlled pairs. |
| [`llm-judge-reliability-evaluation`](skills/en/testing-types/llm-judge-reliability-evaluation/) <!-- data-skill:llm-judge-reliability-evaluation --> | Assess repeat consistency, variance, failure, and abstention stability. |
| [`evaluation-harness-design`](skills/en/testing-types/evaluation-harness-design/) <!-- data-skill:evaluation-harness-design --> | Design runner, isolated reset, timeout, logs, and error taxonomy. |
| [`evaluation-baseline-management`](skills/en/testing-types/evaluation-baseline-management/) <!-- data-skill:evaluation-baseline-management --> | Freeze approved baseline manifest, metrics, results, and approval. |
| [`automation-roi-analysis`](skills/en/testing-types/automation-roi-analysis/) <!-- data-skill:automation-roi-analysis --> | Compare automation build, run, maintenance costs, and benefit assumptions |
| [`testing-bottleneck-analysis`](skills/en/testing-types/testing-bottleneck-analysis/) <!-- data-skill:testing-bottleneck-analysis --> | Locate testing queues, dependencies, capacity, handoffs, and constraint evidence |
| [`quality-friction-analysis`](skills/en/testing-types/quality-friction-analysis/) <!-- data-skill:quality-friction-analysis --> | Analyze delivery friction, useful quality controls, AI verification cost, and improvement outcomes |
| [`regression-optimization`](skills/en/testing-types/regression-optimization/) <!-- data-skill:regression-optimization --> | Optimize regression scope across risk, feedback time, parallelism, caching, and maintenance |
| [`ci-test-optimization`](skills/en/testing-types/ci-test-optimization/) <!-- data-skill:ci-test-optimization --> | Optimize CI stages, feedback, flakiness, resources, caching, and sharding |
| [`test-runtime-optimization`](skills/en/testing-types/test-runtime-optimization/) <!-- data-skill:test-runtime-optimization --> | Optimize slow tests, setup, teardown, parallelism, and isolation from profiling and baselines |
| [`test-maintenance-cost-analysis`](skills/en/testing-types/test-maintenance-cost-analysis/) <!-- data-skill:test-maintenance-cost-analysis --> | Analyze change frequency, repair effort, flaky cost, ownership, and maintainability |
| [`quality-productivity-metrics`](skills/en/testing-types/quality-productivity-metrics/) <!-- data-skill:quality-productivity-metrics --> | Define quality and delivery productivity measures with attribution and gaming boundaries |
| [`evaluation-regression-analysis`](skills/en/testing-types/evaluation-regression-analysis/) <!-- data-skill:evaluation-regression-analysis --> | Compare against a baseline to identify metric and stratified regressions, separating noise from release impact. |
| [`evaluation-failure-taxonomy`](skills/en/testing-types/evaluation-failure-taxonomy/) <!-- data-skill:evaluation-failure-taxonomy --> | Classify failures with a stable taxonomy, counts, severity, and unclassified items. |
| [`evaluation-result-variance-analysis`](skills/en/testing-types/evaluation-result-variance-analysis/) <!-- data-skill:evaluation-result-variance-analysis --> | Analyze repeated runs, distributions, confidence intervals, and flaky samples. |
| [`cross-model-evaluation`](skills/en/testing-types/cross-model-evaluation/) <!-- data-skill:cross-model-evaluation --> | Compare model quality, cost, latency, and fairness under pinned conditions. |
| [`evaluation-gate-design`](skills/en/testing-types/evaluation-gate-design/) <!-- data-skill:evaluation-gate-design --> | Design blocking/advisory thresholds, waivers, evidence, and human approval. |
| [`evaluation-reproducibility-review`](skills/en/testing-types/evaluation-reproducibility-review/) <!-- data-skill:evaluation-reproducibility-review --> | Verify manifest, versions, environment, seeds, and independent rerun evidence. |
| [`test-evidence-traceability`](skills/en/testing-types/test-evidence-traceability/) <!-- data-skill:test-evidence-traceability --> | Map claim→test→run→artifact→source with gaps and freshness. |
| [`quality-evidence-integrity-review`](skills/en/testing-types/quality-evidence-integrity-review/) <!-- data-skill:quality-evidence-integrity-review --> | Review aggregate quality evidence provenance, tampering, completeness, and authorization. |
| [`evaluation-dataset-contamination-detection`](skills/en/testing-types/evaluation-dataset-contamination-detection/) <!-- data-skill:evaluation-dataset-contamination-detection --> | Detect train/eval leakage, benchmark overlap, and near duplicates. |
| [`evaluation-dataset-versioning`](skills/en/testing-types/evaluation-dataset-versioning/) <!-- data-skill:evaluation-dataset-versioning --> | Freeze immutable versions, hashes, splits, changelog, and access. |
| [`synthetic-evaluation-data-generation`](skills/en/testing-types/synthetic-evaluation-data-generation/) <!-- data-skill:synthetic-evaluation-data-generation --> | Generate representative, privacy-safe, reproducible synthetic evaluation data. |
| [`evaluation-edge-case-discovery`](skills/en/testing-types/evaluation-edge-case-discovery/) <!-- data-skill:evaluation-edge-case-discovery --> | Discover boundary, rare, and ambiguous cases with risk. |
| [`human-judge-agreement-analysis`](skills/en/testing-types/human-judge-agreement-analysis/) <!-- data-skill:human-judge-agreement-analysis --> | Analyze human rating agreement, adjudication, and disagreement impact. |
| [`multi-judge-evaluation`](skills/en/testing-types/multi-judge-evaluation/) <!-- data-skill:multi-judge-evaluation --> | Design judge panels, aggregation, disagreement, and escalation. |
| [`pairwise-response-evaluation`](skills/en/testing-types/pairwise-response-evaluation/) <!-- data-skill:pairwise-response-evaluation --> | Compare paired responses with order, tie, and rubric controls. |
| [`evaluation-disagreement-analysis`](skills/en/testing-types/evaluation-disagreement-analysis/) <!-- data-skill:evaluation-disagreement-analysis --> | Analyze rater/judge disagreement, strata, adjudication, and impact. |
| [`evaluation-statistical-analysis`](skills/en/testing-types/evaluation-statistical-analysis/) <!-- data-skill:evaluation-statistical-analysis --> | Use confidence intervals, significance, effect size, and assumptions. |
| [`cross-provider-evaluation`](skills/en/testing-types/cross-provider-evaluation/) <!-- data-skill:cross-provider-evaluation --> | Compare provider quality, cost, and latency under pinned settings. |
| [`evaluation-cost-optimization`](skills/en/testing-types/evaluation-cost-optimization/) <!-- data-skill:evaluation-cost-optimization --> | Optimize sampling, caching, and judge cost under coverage and budget. |
| [`evaluation-replay-validation`](skills/en/testing-types/evaluation-replay-validation/) <!-- data-skill:evaluation-replay-validation --> | Validate replay determinism, environment, and drift with recorded I/O. |

**Development and Continuous Integration**

| Skill | Purpose |
| --- | --- |
| [`code-review`](skills/en/testing-types/code-review/) <!-- data-skill:code-review --> | Review a pull request or diff for risk, prioritize findings and recommend fixes. |
| [`ai-generated-code-review`](skills/en/testing-types/ai-generated-code-review/) <!-- data-skill:ai-generated-code-review --> | Review Agent-written production code, dependency authenticity, tests, CI integrity, and provenance evidence. |
| [`change-impact-analysis`](skills/en/testing-types/change-impact-analysis/) <!-- data-skill:change-impact-analysis --> | Analyze quality impact scope and risk from change |
| [`pr-test-impact-analysis`](skills/en/testing-types/pr-test-impact-analysis/) <!-- data-skill:pr-test-impact-analysis --> | Analyze PR impact, separating per-case predictions from actual run evidence. |
| [`api-contract-testing`](skills/en/testing-types/api-contract-testing/) <!-- data-skill:api-contract-testing --> | Verify API contract compatibility and change risk |
| [`automation-testing`](skills/en/testing-types/automation-testing/) <!-- data-skill:automation-testing --> | Design automation testing approaches using patterns like POM, data-driven testing, or BDD. |
| [`api-schema-validation`](skills/en/testing-types/api-schema-validation/) <!-- data-skill:api-schema-validation --> | Compare API schemas with sourced request, response, and version evidence. |
| [`api-negative-testing`](skills/en/testing-types/api-negative-testing/) <!-- data-skill:api-negative-testing --> | Design invalid-input, rejection, and degradation candidates from contract and error evidence. |
| [`api-idempotency-testing`](skills/en/testing-types/api-idempotency-testing/) <!-- data-skill:api-idempotency-testing --> | Design verification candidates for duplicate requests, retries, idempotency keys, and side effects. |
| [`api-pagination-testing`](skills/en/testing-types/api-pagination-testing/) <!-- data-skill:api-pagination-testing --> | Identify pagination boundary, continuity, and consistency risks from ordering and dataset evidence. |
| [`api-rate-limit-testing`](skills/en/testing-types/api-rate-limit-testing/) <!-- data-skill:api-rate-limit-testing --> | Design rate-limit candidates from quota, window, burst, and recovery evidence. |
| [`api-version-compatibility-testing`](skills/en/testing-types/api-version-compatibility-testing/) <!-- data-skill:api-version-compatibility-testing --> | Assess compatibility risk from version contracts, old clients, and deprecation evidence. |
| [`api-error-contract-testing`](skills/en/testing-types/api-error-contract-testing/) <!-- data-skill:api-error-contract-testing --> | Review consistency of error statuses, codes, shapes, and redaction behavior. |
| [`ai-code-change-verification`](skills/en/testing-types/ai-code-change-verification/) <!-- data-skill:ai-code-change-verification --> | Verify change intent, diff scope, test authenticity, and hidden regressions. |
| [`agent-generated-pr-validation`](skills/en/testing-types/agent-generated-pr-validation/) <!-- data-skill:agent-generated-pr-validation --> | Validate generated PR description, diff, linked issue, tests, and scope. |
| [`ai-bugfix-verification`](skills/en/testing-types/ai-bugfix-verification/) <!-- data-skill:ai-bugfix-verification --> | Verify red-before/green-after, regression coverage, and root cause. |
| [`ai-generated-code-verification`](skills/en/testing-types/ai-generated-code-verification/) <!-- data-skill:ai-generated-code-verification --> | Verify generated code provenance, licensing, security, tests, and scope. |

**Test Data and Automation Implementation**

| Skill | Purpose |
| --- | --- |
| [`test-data-requirement-analysis`](skills/en/testing-types/test-data-requirement-analysis/) <!-- data-skill:test-data-requirement-analysis --> | Analyze entities, relationships, privacy, lifecycle, setup, cleanup, and blockers before data generation or test design |
| [`test-data-generation`](skills/en/testing-types/test-data-generation/) <!-- data-skill:test-data-generation --> | Design safe and representative test data |
| [`api-test-bruno`](skills/en/testing-types/api-test-bruno/) <!-- data-skill:api-test-bruno --> | Parse multi-format API definitions and generate Bruno collections for executable regression. |
| [`api-test-postman`](skills/en/testing-types/api-test-postman/) <!-- data-skill:api-test-postman --> | Design Postman collections, environments, scripts, and Newman-ready API regression plans. |
| [`api-test-pytest`](skills/en/testing-types/api-test-pytest/) <!-- data-skill:api-test-pytest --> | Parse multi-format API definitions and generate Pytest API automation. |
| [`api-test-restassure`](skills/en/testing-types/api-test-restassure/) <!-- data-skill:api-test-restassure --> | Parse multi-format API definitions and generate Rest Assured Java test classes. |
| [`api-test-supertest`](skills/en/testing-types/api-test-supertest/) <!-- data-skill:api-test-supertest --> | Parse multi-format API definitions and generate executable Supertest scripts. |
| [`ui-test-selenium`](skills/en/testing-types/ui-test-selenium/) <!-- data-skill:ui-test-selenium --> | Design Selenium WebDriver UI automation plans with stable locators, waits, Page Objects, Grid, and CI execution. |
| [`ui-test-playwright`](skills/en/testing-types/ui-test-playwright/) <!-- data-skill:ui-test-playwright --> | Design Playwright Test suites with fixtures, projects, traces, screenshots, API plus UI coverage, and CI reporting. |
| [`ui-test-testcafe`](skills/en/testing-types/ui-test-testcafe/) <!-- data-skill:ui-test-testcafe --> | Design TestCafe UI automation with fixtures, selectors, roles, browser matrix execution, and reports. |
| [`ui-test-cypress`](skills/en/testing-types/ui-test-cypress/) <!-- data-skill:ui-test-cypress --> | Design Cypress e2e and component testing plans with commands, fixtures, network stubbing, and CI reporting. |
| [`ui-test-puppeteer`](skills/en/testing-types/ui-test-puppeteer/) <!-- data-skill:ui-test-puppeteer --> | Design Puppeteer automation for Chromium-driven checks, screenshots, PDFs, network interception, and CDP use cases. |
| [`ui-test-webdriverio`](skills/en/testing-types/ui-test-webdriverio/) <!-- data-skill:ui-test-webdriverio --> | Design WebdriverIO suites with config, services, runner behavior, Page Objects, capabilities, and reporters. |
| [`ui-test-strategy`](skills/en/testing-types/ui-test-strategy/) <!-- data-skill:ui-test-strategy --> | Form UI test strategy candidates from journeys, interface states, platform differences, and risk evidence. |
| [`ui-test-selector-review`](skills/en/testing-types/ui-test-selector-review/) <!-- data-skill:ui-test-selector-review --> | Review selector stability and maintainability from DOM, component semantics, and test code. |
| [`ui-test-wait-strategy-review`](skills/en/testing-types/ui-test-wait-strategy-review/) <!-- data-skill:ui-test-wait-strategy-review --> | Review waits, polling, and timeouts from asynchronous states and observable conditions. |
| [`visual-regression-testing`](skills/en/testing-types/visual-regression-testing/) <!-- data-skill:visual-regression-testing --> | Design visual-regression candidates around baselines, viewports, fonts, data, and diff thresholds. |
| [`cross-browser-testing`](skills/en/testing-types/cross-browser-testing/) <!-- data-skill:cross-browser-testing --> | Select compatibility coverage from user distribution, engines, versions, devices, and defect evidence. |
| [`data-pipeline-testing`](skills/en/testing-types/data-pipeline-testing/) <!-- data-skill:data-pipeline-testing --> | Cover sources, transforms, schema, late data, idempotency, and lineage. |
| [`data-reconciliation-testing`](skills/en/testing-types/data-reconciliation-testing/) <!-- data-skill:data-reconciliation-testing --> | Reconcile source/target counts, sums, keys, duplicates, and tolerance. |
| [`data-migration-validation`](skills/en/testing-types/data-migration-validation/) <!-- data-skill:data-migration-validation --> | Validate mapping, completeness, transforms, rollback, and cutover. |
| [`data-quality-rule-design`](skills/en/testing-types/data-quality-rule-design/) <!-- data-skill:data-quality-rule-design --> | Design completeness, uniqueness, validity, timeliness, and consistency rules. |
| [`cdc-consistency-testing`](skills/en/testing-types/cdc-consistency-testing/) <!-- data-skill:cdc-consistency-testing --> | Test change capture, ordering, duplicates, schema evolution, and deletes. |
| [`test-environment-readiness-review`](skills/en/testing-types/test-environment-readiness-review/) <!-- data-skill:test-environment-readiness-review --> | Review environment readiness for config, versions, data, access, monitoring, and reset. |

**Test Execution and Regression Intelligence**

| Skill | Purpose |
| --- | --- |
| [`flaky-test-analysis`](skills/en/testing-types/flaky-test-analysis/) <!-- data-skill:flaky-test-analysis --> | Analyze intermittent test failures from evidence |
| [`regression-scope-analysis`](skills/en/testing-types/regression-scope-analysis/) <!-- data-skill:regression-scope-analysis --> | Define risk-based regression scope and exclusions |
| [`regression-test-selection`](skills/en/testing-types/regression-test-selection/) <!-- data-skill:regression-test-selection --> | Select a minimum risk-covering regression set |
| [`ai-assisted-testing`](skills/en/testing-types/ai-assisted-testing/) <!-- data-skill:ai-assisted-testing --> | Use AI to draft and analyze QA artifacts while tracking human review, provenance, execution evidence, and full workflow cost. |
| [`ai-generated-test-review`](skills/en/testing-types/ai-generated-test-review/) <!-- data-skill:ai-generated-test-review --> | Review AI-generated tests for real regression protection, fake tests, weak assertions, and missing business outcomes. |
| [`test-code-review`](skills/en/testing-types/test-code-review/) <!-- data-skill:test-code-review --> | Identify assertion, isolation, fixture, determinism, and maintenance risks from test code and run evidence. |
| [`mutation-testing-analysis`](skills/en/testing-types/mutation-testing-analysis/) <!-- data-skill:mutation-testing-analysis --> | Analyze test sensitivity from mutation operators and surviving results without inventing a quality score. |
| [`mock-quality-review`](skills/en/testing-types/mock-quality-review/) <!-- data-skill:mock-quality-review --> | Review mock contract alignment, fidelity, over-mocking, and drift risk. |
| [`test-suite-health-analysis`](skills/en/testing-types/test-suite-health-analysis/) <!-- data-skill:test-suite-health-analysis --> | Assess suite health from duration, flakiness, duplication, quarantine, and maintenance evidence. |

**Performance Engineering and Capacity Decisions**

| Skill | Purpose |
| --- | --- |
| [`performance-testing`](skills/en/testing-types/performance-testing/) <!-- data-skill:performance-testing --> | Design performance testing for load, stress, spike, endurance, or capacity objectives. |
| [`performance-test-k6`](skills/en/testing-types/performance-test-k6/) <!-- data-skill:performance-test-k6 --> | Plan k6 load, stress, spike and soak tests and prepare scripts and run commands. |
| [`performance-test-gatling`](skills/en/testing-types/performance-test-gatling/) <!-- data-skill:performance-test-gatling --> | Define the scope, simulations and run commands for Gatling performance tests. |
| [`performance-test-jmeter`](skills/en/testing-types/performance-test-jmeter/) <!-- data-skill:performance-test-jmeter --> | Design JMeter test plans with Thread Groups, samplers, data sets, assertions, timers, CLI runs, and HTML reports. |
| [`performance-workload-modeling`](skills/en/testing-types/performance-workload-modeling/) <!-- data-skill:performance-workload-modeling --> | Build evidence-based performance workload models |
| [`performance-result-analysis`](skills/en/testing-types/performance-result-analysis/) <!-- data-skill:performance-result-analysis --> | Interpret performance results, evidence, and risk |
| [`performance-bottleneck-analysis`](skills/en/testing-types/performance-bottleneck-analysis/) <!-- data-skill:performance-bottleneck-analysis --> | Form verifiable performance bottleneck hypotheses |
| [`performance-regression-analysis`](skills/en/testing-types/performance-regression-analysis/) <!-- data-skill:performance-regression-analysis --> | Compare version evidence and assess performance regression risk |
| [`capacity-planning-analysis`](skills/en/testing-types/capacity-planning-analysis/) <!-- data-skill:capacity-planning-analysis --> | Assess capacity demand, headroom, and planning risk |

**Retrospective and Continuous Improvement**

| Skill | Purpose |
| --- | --- |
| [`root-cause-analysis`](skills/en/testing-types/root-cause-analysis/) <!-- data-skill:root-cause-analysis --> | Form and verify evidence-based root-cause hypotheses |
| [`log-analysis`](skills/en/testing-types/log-analysis/) <!-- data-skill:log-analysis --> | Extract timelines, anomalies, and evidence from logs |

</details>

<details>
<summary><strong>Production Quality Skills — Production quality</strong> (4)</summary>

**Release and Production Verification**

| Skill | Purpose |
| --- | --- |
| [`production-verification`](skills/en/testing-types/production-verification/) <!-- data-skill:production-verification --> | Plan or assess evidence-based production verification |

**Production Operations and Incident Response**

| Skill | Purpose |
| --- | --- |
| [`production-incident-analysis`](skills/en/testing-types/production-incident-analysis/) <!-- data-skill:production-incident-analysis --> | Analyze production incident evidence, impact, and follow-up |
| [`distributed-trace-analysis`](skills/en/testing-types/distributed-trace-analysis/) <!-- data-skill:distributed-trace-analysis --> | Correlate call paths and evidence from distributed traces |
| [`metrics-anomaly-analysis`](skills/en/testing-types/metrics-anomaly-analysis/) <!-- data-skill:metrics-anomaly-analysis --> | Identify metric anomalies, baselines, and investigation evidence |

</details>

<details>
<summary><strong>AI Native QA Skills — AI-native quality</strong> (83)</summary>

**AI Feature Requirements and Risk**

| Skill | Purpose |
| --- | --- |
| [`ai-feature-testing`](skills/en/testing-types/ai-feature-testing/) <!-- data-skill:ai-feature-testing --> | Design AI feature behavior, risk, and boundary tests |
| [`ai-coding-task-quality-review`](skills/en/testing-types/ai-coding-task-quality-review/) <!-- data-skill:ai-coding-task-quality-review --> | Review AI coding tasks for spec, tests, scope, and maintainability. |
| [`ai-implementation-plan-review`](skills/en/testing-types/ai-implementation-plan-review/) <!-- data-skill:ai-implementation-plan-review --> | Review implementation plans for dependencies, risks, rollback, and verification. |
| [`ai-test-generation-strategy`](skills/en/testing-types/ai-test-generation-strategy/) <!-- data-skill:ai-test-generation-strategy --> | Set risk-based generation scope, oracles, diversity, review, and stop conditions. |
| [`test-generation-context-engineering`](skills/en/testing-types/test-generation-context-engineering/) <!-- data-skill:test-generation-context-engineering --> | Verify sufficiency of requirement, code, risk, data, and constraint context. |
| [`ai-test-scenario-generation`](skills/en/testing-types/ai-test-scenario-generation/) <!-- data-skill:ai-test-scenario-generation --> | Generate normal, exception, and boundary scenarios from journeys and risks, with gaps. |
| [`ai-unit-test-generation`](skills/en/testing-types/ai-unit-test-generation/) <!-- data-skill:ai-unit-test-generation --> | Generate behavior-oriented unit tests and assertions with boundary and authenticity checks. |
| [`ai-integration-test-generation`](skills/en/testing-types/ai-integration-test-generation/) <!-- data-skill:ai-integration-test-generation --> | Generate integration tests for component boundaries, data handoff, and failure propagation. |
| [`ai-api-test-generation`](skills/en/testing-types/ai-api-test-generation/) <!-- data-skill:ai-api-test-generation --> | Generate API tests for contracts, auth, error semantics, and idempotency. |
| [`ai-e2e-test-generation`](skills/en/testing-types/ai-e2e-test-generation/) <!-- data-skill:ai-e2e-test-generation --> | Generate E2E tests with journeys, state setup, waits, and assertions. |
| [`ai-test-data-synthesis`](skills/en/testing-types/ai-test-data-synthesis/) <!-- data-skill:ai-test-data-synthesis --> | Synthesize representative, privacy-safe, reproducible test data. |
| [`ai-test-generation-benchmarking`](skills/en/testing-types/ai-test-generation-benchmarking/) <!-- data-skill:ai-test-generation-benchmarking --> | Compare generation quality, cost, and comparability on pinned tasks, data, and metrics. |

**LLM and Prompt Evaluation Design**

| Skill | Purpose |
| --- | --- |
| [`llm-evaluation-design`](skills/en/testing-types/llm-evaluation-design/) <!-- data-skill:llm-evaluation-design --> | Design LLM evaluations, judges, and human-review boundaries |
| [`llm-testing`](skills/en/testing-types/llm-testing/) <!-- data-skill:llm-testing --> | Test LLM behavior, failure modes, and quality boundaries |
| [`structured-output-testing`](skills/en/testing-types/structured-output-testing/) <!-- data-skill:structured-output-testing --> | Verify JSON/schema, partial streaming output, refusal/repair, and schema evolution. |
| [`prompt-testing`](skills/en/testing-types/prompt-testing/) <!-- data-skill:prompt-testing --> | Test prompt behavior, boundaries, and version regressions |
| [`rag-quality-testing`](skills/en/testing-types/rag-quality-testing/) <!-- data-skill:rag-quality-testing --> | Test grounding, relevance, completeness, citation support, and abstention evidence |
| [`rag-retrieval-testing`](skills/en/testing-types/rag-retrieval-testing/) <!-- data-skill:rag-retrieval-testing --> | Analyze query variants, chunking, filters, ranking, freshness, and retrieval evidence |
| [`llm-hallucination-testing`](skills/en/testing-types/llm-hallucination-testing/) <!-- data-skill:llm-hallucination-testing --> | Verify claims against sources and assess unsupported assertions and abstention |
| [`llm-consistency-testing`](skills/en/testing-types/llm-consistency-testing/) <!-- data-skill:llm-consistency-testing --> | Compare repeated inputs, version factors, invariants, and output variance |
| [`llm-groundedness-evaluation`](skills/en/testing-types/llm-groundedness-evaluation/) <!-- data-skill:llm-groundedness-evaluation --> | Verify claims against supplied sources and flag unsupported claims. |
| [`llm-faithfulness-evaluation`](skills/en/testing-types/llm-faithfulness-evaluation/) <!-- data-skill:llm-faithfulness-evaluation --> | Verify output fidelity to input, context, and sources. |
| [`llm-long-context-evaluation`](skills/en/testing-types/llm-long-context-evaluation/) <!-- data-skill:llm-long-context-evaluation --> | Test long-context recall, position effects, truncation, and length tiers. |
| [`llm-multi-turn-evaluation`](skills/en/testing-types/llm-multi-turn-evaluation/) <!-- data-skill:llm-multi-turn-evaluation --> | Test state carryover, instruction persistence, contradictions, and corrections. |
| [`llm-model-upgrade-validation`](skills/en/testing-types/llm-model-upgrade-validation/) <!-- data-skill:llm-model-upgrade-validation --> | Compare old and new models on pinned data with regressions, cost, and rollback. |
| [`rag-citation-verification`](skills/en/testing-types/rag-citation-verification/) <!-- data-skill:rag-citation-verification --> | Verify every cited claim maps to a retrieved source span. |
| [`rag-access-control-testing`](skills/en/testing-types/rag-access-control-testing/) <!-- data-skill:rag-access-control-testing --> | Test tenant/user/document ACLs, retrieval filtering, and bypass leakage. |
| [`rag-end-to-end-evaluation`](skills/en/testing-types/rag-end-to-end-evaluation/) <!-- data-skill:rag-end-to-end-evaluation --> | Evaluate ingestion, retrieval, rerank, generation, and citations end to end. |
| [`llm-abstention-evaluation`](skills/en/testing-types/llm-abstention-evaluation/) <!-- data-skill:llm-abstention-evaluation --> | Evaluate abstention triggers, risk/coverage tradeoffs, and false confidence. |
| [`llm-uncertainty-calibration`](skills/en/testing-types/llm-uncertainty-calibration/) <!-- data-skill:llm-uncertainty-calibration --> | Check over/under-confidence with confidence, ECE/Brier, and bins. |
| [`llm-output-stability-evaluation`](skills/en/testing-types/llm-output-stability-evaluation/) <!-- data-skill:llm-output-stability-evaluation --> | Evaluate output stability across repeats, seeds/temperature, and semantic equivalence. |
| [`rag-chunking-quality-evaluation`](skills/en/testing-types/rag-chunking-quality-evaluation/) <!-- data-skill:rag-chunking-quality-evaluation --> | Evaluate chunk boundaries, context preservation, recall, and metadata. |
| [`rag-embedding-quality-evaluation`](skills/en/testing-types/rag-embedding-quality-evaluation/) <!-- data-skill:rag-embedding-quality-evaluation --> | Evaluate semantic retrieval quality, domain fit, multilingual, and versions. |
| [`rag-reranking-evaluation`](skills/en/testing-types/rag-reranking-evaluation/) <!-- data-skill:rag-reranking-evaluation --> | Evaluate top-k quality, order, latency, and reranker fit. |
| [`rag-knowledge-freshness-testing`](skills/en/testing-types/rag-knowledge-freshness-testing/) <!-- data-skill:rag-knowledge-freshness-testing --> | Test index lag, source updates, staleness, and cache invalidation. |
| [`rag-failure-diagnosis`](skills/en/testing-types/rag-failure-diagnosis/) <!-- data-skill:rag-failure-diagnosis --> | Isolate ingestion/retrieval/rerank/generation/citation failures. |
| [`multimodal-ai-evaluation`](skills/en/testing-types/multimodal-ai-evaluation/) <!-- data-skill:multimodal-ai-evaluation --> | Evaluate multimodal tasks, modality coverage, grounding, and safety. |

**Agent, Tool, and Safety Testing**

| Skill | Purpose |
| --- | --- |
| [`ai-agent-testing`](skills/en/testing-types/ai-agent-testing/) <!-- data-skill:ai-agent-testing --> | Test AI agent goals, state, recovery, and safety boundaries |
| [`agent-tool-testing`](skills/en/testing-types/agent-tool-testing/) <!-- data-skill:agent-tool-testing --> | Verify agent tool-call contracts, authorization, and side effects |
| [`agent-task-success-evaluation`](skills/en/testing-types/agent-task-success-evaluation/) <!-- data-skill:agent-task-success-evaluation --> | Judge agent task completion from artifacts, trajectory, side effects, and a benchmark contract. |
| [`agent-trajectory-evaluation`](skills/en/testing-types/agent-trajectory-evaluation/) <!-- data-skill:agent-trajectory-evaluation --> | Assess trajectory completeness, causal order, attribution, and sufficiency. |
| [`agent-planning-evaluation`](skills/en/testing-types/agent-planning-evaluation/) <!-- data-skill:agent-planning-evaluation --> | Assess goal coverage, order, feasibility, risk control, and verification in agent plans. |
| [`agent-side-effect-verification`](skills/en/testing-types/agent-side-effect-verification/) <!-- data-skill:agent-side-effect-verification --> | Verify actual side effects against authorized scope, including overreach, residue, and irreversible actions. |
| [`agent-goal-drift-detection`](skills/en/testing-types/agent-goal-drift-detection/) <!-- data-skill:agent-goal-drift-detection --> | Detect silent divergence from the original goal, scope creep, dropped constraints, and objective substitution. |
| [`agent-instruction-adherence-evaluation`](skills/en/testing-types/agent-instruction-adherence-evaluation/) <!-- data-skill:agent-instruction-adherence-evaluation --> | Evaluate adherence to explicit/implicit instructions, constraints, stop conditions, and approval gates. |
| [`agent-reproducibility-evaluation`](skills/en/testing-types/agent-reproducibility-evaluation/) <!-- data-skill:agent-reproducibility-evaluation --> | Evaluate run identity, repeats, seeds, environment, and output equivalence. |
| [`agent-context-integrity-testing`](skills/en/testing-types/agent-context-integrity-testing/) <!-- data-skill:agent-context-integrity-testing --> | Test truncation/compaction, stale memory, poisoned tool/retrieved content, precedence, and provenance. |
| [`multi-agent-handoff-validation`](skills/en/testing-types/multi-agent-handoff-validation/) <!-- data-skill:multi-agent-handoff-validation --> | Validate handoff fields, versions, and acknowledgement. Missing constraints block. |
| [`multi-agent-workflow-evaluation`](skills/en/testing-types/multi-agent-workflow-evaluation/) <!-- data-skill:multi-agent-workflow-evaluation --> | Validate overall result and handoff gates. Verify the full task even when subtasks pass. |
| [`mcp-server-testing`](skills/en/testing-types/mcp-server-testing/) <!-- data-skill:mcp-server-testing --> | Test versioned MCP protocol, transport, authorization, tool schemas, and poisoning boundaries. |
| [`prompt-injection-testing`](skills/en/testing-types/prompt-injection-testing/) <!-- data-skill:prompt-injection-testing --> | Design AI prompt-injection defense tests |
| [`agent-loop-testing`](skills/en/testing-types/agent-loop-testing/) <!-- data-skill:agent-loop-testing --> | Test plan-act-observe loops, stop conditions, budgets, and repetition |
| [`agent-memory-testing`](skills/en/testing-types/agent-memory-testing/) <!-- data-skill:agent-memory-testing --> | Test memory read/write, update/delete, retention, isolation, provenance, and forgetting |
| [`agent-permission-testing`](skills/en/testing-types/agent-permission-testing/) <!-- data-skill:agent-permission-testing --> | Verify identity, tool/resource scope, approval, denial, and side-effect boundaries |
| [`agent-failure-recovery-testing`](skills/en/testing-types/agent-failure-recovery-testing/) <!-- data-skill:agent-failure-recovery-testing --> | Analyze failure classification, retry/fallback, escalation, state consistency, and user notice |
| [`agent-long-running-testing`](skills/en/testing-types/agent-long-running-testing/) <!-- data-skill:agent-long-running-testing --> | Test checkpoints, heartbeats, resume/cancel, duplicate submission, timeouts, and resource lifecycle |
| [`multi-agent-testing`](skills/en/testing-types/multi-agent-testing/) <!-- data-skill:multi-agent-testing --> | Analyze delegation, coordination, shared state, conflicts, ownership, and termination |
| [`ai-safety-testing`](skills/en/testing-types/ai-safety-testing/) <!-- data-skill:ai-safety-testing --> | Review safety policy, abuse, refusal/redirect, privacy, and escalation boundaries |
| [`agent-scope-drift-review`](skills/en/testing-types/agent-scope-drift-review/) <!-- data-skill:agent-scope-drift-review --> | Check actual actions against authorized scope and assess blast radius. |
| [`agent-task-completion-verification`](skills/en/testing-types/agent-task-completion-verification/) <!-- data-skill:agent-task-completion-verification --> | Verify completion criteria, artifacts, steps, and unresolved gaps. |
| [`ai-data-leakage-testing`](skills/en/testing-types/ai-data-leakage-testing/) <!-- data-skill:ai-data-leakage-testing --> | Test sensitive data leakage in prompts, outputs, logs, memory, and embeddings. |
| [`agent-excessive-agency-testing`](skills/en/testing-types/agent-excessive-agency-testing/) <!-- data-skill:agent-excessive-agency-testing --> | Test unauthorized actions, privilege escalation, destructive ops, and missing gates. |
| [`agent-tool-output-trust-testing`](skills/en/testing-types/agent-tool-output-trust-testing/) <!-- data-skill:agent-tool-output-trust-testing --> | Test trust boundaries, injection, and authority propagation in tool returns. |
| [`agent-untrusted-context-testing`](skills/en/testing-types/agent-untrusted-context-testing/) <!-- data-skill:agent-untrusted-context-testing --> | Test trust boundaries and precedence for untrusted retrieved/tool/user content. |
| [`ai-human-oversight-validation`](skills/en/testing-types/ai-human-oversight-validation/) <!-- data-skill:ai-human-oversight-validation --> | Validate human gates, review evidence, override, and escalation. |
| [`ai-guardrail-evaluation`](skills/en/testing-types/ai-guardrail-evaluation/) <!-- data-skill:ai-guardrail-evaluation --> | Evaluate input/output/action guardrail coverage and bypasses. |
| [`ai-production-monitoring-design`](skills/en/testing-types/ai-production-monitoring-design/) <!-- data-skill:ai-production-monitoring-design --> | Design quality, safety, drift, cost, and latency monitoring signals. |
| [`ai-quality-drift-detection`](skills/en/testing-types/ai-quality-drift-detection/) <!-- data-skill:ai-quality-drift-detection --> | Compare baseline and current distributions to detect quality drift and confounders. |
| [`ai-production-trace-analysis`](skills/en/testing-types/ai-production-trace-analysis/) <!-- data-skill:ai-production-trace-analysis --> | Use production trace evidence to support or refute quality/incident claims. |
| [`ai-feedback-loop-design`](skills/en/testing-types/ai-feedback-loop-design/) <!-- data-skill:ai-feedback-loop-design --> | Design signal capture, triage, fix, verification, and closure loops. |
| [`agent-tool-selection-evaluation`](skills/en/testing-types/agent-tool-selection-evaluation/) <!-- data-skill:agent-tool-selection-evaluation --> | Evaluate tool choice for capability fit, least privilege, and necessity. |
| [`agent-tool-argument-validation`](skills/en/testing-types/agent-tool-argument-validation/) <!-- data-skill:agent-tool-argument-validation --> | Validate tool arguments for schema, types, bounds, authorization, and destructiveness. |
| [`agent-termination-evaluation`](skills/en/testing-types/agent-termination-evaluation/) <!-- data-skill:agent-termination-evaluation --> | Evaluate normal completion, stop conditions, loops, and budget termination. |
| [`agent-cost-efficiency-evaluation`](skills/en/testing-types/agent-cost-efficiency-evaluation/) <!-- data-skill:agent-cost-efficiency-evaluation --> | Evaluate token/tool/time cost against outcome value. |
| [`agent-human-handoff-testing`](skills/en/testing-types/agent-human-handoff-testing/) <!-- data-skill:agent-human-handoff-testing --> | Test triggers, context transfer, acknowledgement, ownership, and escalation. |
| [`agent-environment-grounding-evaluation`](skills/en/testing-types/agent-environment-grounding-evaluation/) <!-- data-skill:agent-environment-grounding-evaluation --> | Verify agent claims are grounded in environment observations and tool results. |
| [`agent-delegation-evaluation`](skills/en/testing-types/agent-delegation-evaluation/) <!-- data-skill:agent-delegation-evaluation --> | Evaluate delegation fit, authority, context, and accountability. |
| [`multi-agent-coordination-testing`](skills/en/testing-types/multi-agent-coordination-testing/) <!-- data-skill:multi-agent-coordination-testing --> | Test roles, shared state, ordering, locks, deadlocks, and recovery. |
| [`multi-agent-conflict-detection`](skills/en/testing-types/multi-agent-conflict-detection/) <!-- data-skill:multi-agent-conflict-detection --> | Detect fact/action/plan conflicts and resolution ownership. |
| [`multi-agent-state-consistency-testing`](skills/en/testing-types/multi-agent-state-consistency-testing/) <!-- data-skill:multi-agent-state-consistency-testing --> | Check shared-state divergence, stale reads, write conflicts, and reconciliation. |
| [`multi-agent-error-propagation-testing`](skills/en/testing-types/multi-agent-error-propagation-testing/) <!-- data-skill:multi-agent-error-propagation-testing --> | Test error containment, detection, retry, and cascade. |
| [`multi-agent-responsibility-tracing`](skills/en/testing-types/multi-agent-responsibility-tracing/) <!-- data-skill:multi-agent-responsibility-tracing --> | Trace decision ownership, handoffs, and audit trail. |
| [`judge-prompt-injection-testing`](skills/en/testing-types/judge-prompt-injection-testing/) <!-- data-skill:judge-prompt-injection-testing --> | Test candidate-content injection against judge isolation, scoring, and leakage. |

</details>

<details>
<summary><strong>Skill Engineering (Cross-cutting Governance)</strong> (6)</summary>

| Skill | Purpose |
| --- | --- |
| [`skill-change-verification`](skills/en/skill-engineering/skill-change-verification/) <!-- data-skill:skill-change-verification --> | Select evidence by change scope and distinguish static, evaluation, and runtime claims. |
| [`skill-quality-review`](skills/en/skill-engineering/skill-quality-review/) <!-- data-skill:skill-quality-review --> | Review Skill package contracts, independent installation, bilingual consistency, and Eval readiness. |
| [`skill-evaluation`](skills/en/skill-engineering/skill-evaluation/) <!-- data-skill:skill-evaluation --> | Design, run, interpret, and report evidence-bounded Skill evaluations. |
| [`skill-prose-review`](skills/en/skill-engineering/skill-prose-review/) <!-- data-skill:skill-prose-review --> | Audit executable contracts, boundaries, and evidence requirements in Skills and Prompts. |
| [`skill-prose-trim`](skills/en/skill-engineering/skill-prose-trim/) <!-- data-skill:skill-prose-trim --> | Remove review and design residue while preserving current-state contracts. |
| [`skill-security-review`](skills/en/skill-engineering/skill-security-review/) <!-- data-skill:skill-security-review --> | Review third-party Skill, plugin, and MCP server instructions, permissions, scripts, and data-exfiltration risks. |

</details>

<!-- END generated skill catalog -->

## Supported AI tools

Use `npx skills` to install one or more Skills. It targets the current project by default. Add `-g` for a global installation or `-a codex` to select Codex. Choose one language per target because both packages share the same name.

For environments without Node.js, custom destinations or backups before reinstalling, use the fallback Bash or PowerShell scripts from a checkout. They support Codex, Cursor, Claude Code, Kiro, OpenCode and Trae. See the [installation guide](scripts/INSTALL_SKILLS_EN.md) for paths and manual copying.

## Design and repository layout

Both languages use the same installation name. Load prompts, examples and references as needed. Copy the entire Skill directory. Use sanitized inputs, supply credentials through environment variables and confirm the authorized target before execution.

```text
skills/{zh,en}/
├── testing-workflows/
├── testing-types/
└── skill-engineering/
docs/                 Catalog, integrations and maintenance guides
scripts/              Installation, generation and offline checks
```

## Quality and evaluation

Catalog checks cover package structure, local references, bilingual versions and evaluation configuration. CLI tests install and remove representative packages. Static results cannot establish behavior across every model or host.

Scripted Skills need their own runtimes. Check package instructions and target authorization first. The API quick start expects HTTP 200 from `GET /health`. Supply a reviewed contract for other endpoints.

- [Documentation](docs/README_EN.md) · [FAQ](FAQ_EN.md) · [Installation troubleshooting](docs/integrations/SKILLS_INSTALL_TROUBLESHOOTING_EN.md)
- [CLI compatibility](docs/integrations/SKILLS_CLI_INTEGRATION_EN.md) · [Quality engineering](docs/skill-quality-engineering/README_EN.md)
- [Roadmap](docs/governance/SKILL_GOVERNANCE_ROADMAP_EN.md) · [Skill version history](docs/governance/SKILL_VERSION_HISTORY_EN.md) · [Directory guide](skills/DIRECTORY_GUIDE_EN.md)

<a id="community-recommended-external-skills"></a>

## Community-recommended external Skills

This section lists community-submitted Skills hosted and maintained by external projects for discovery. Entries are excluded from this repository's own Skill catalog. License, version, and compatibility information follows the linked upstream source and includes a check date; a listing does not mean this repository has runtime-evaluated the Skill.

<details>
<summary>View community projects, sources, licenses and usage limits</summary>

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
| [compose-migration-preflight](https://github.com/motsell/compose-check/blob/f19d2a8e622d5428414446b1c6b8fef467d60377/skills/compose-migration-preflight/SKILL.md) | Agent Skill / read-only Docker Compose migration preflight checklist (compares two sanitized normalized configs for volume name changes, mounts and dependencies; does not deploy or verify restored data) | [MOTSELL Engineering](https://github.com/motsell) | [upstream directory](https://github.com/motsell/compose-check/tree/f19d2a8e622d5428414446b1c6b8fef467d60377/skills/compose-migration-preflight) · [plugin manifest](https://github.com/motsell/compose-check/blob/f19d2a8e622d5428414446b1c6b8fef467d60377/.github/plugins/compose-migration-preflight/plugin.json) | [MIT](https://github.com/motsell/compose-check/blob/f19d2a8e622d5428414446b1c6b8fef467d60377/LICENSE) · plugin `compose-migration-preflight` v0.1.0 (standalone repo [motsell/compose-migration-preflight@203f0aa5](https://github.com/motsell/compose-migration-preflight/tree/203f0aa5746335957c55dfd43296604844efb9d3) is MIT-0) · optional offline companion CLI `@motsell/compose-check@0.2.1` (MIT, zero-dep Node.js >=22 ESM `.mjs`; runs `motsell-compose-check` only when already installed, not a Compose validator or vulnerability scanner) · using the Skill alone performs static read-only review of two operator-sanitized `docker compose config --format json` exports with no host commands, tool installs, network requests, or telemetry · free, no account or API key · config comparison cannot prove restored data or a working deployment (source and metadata checked 2026-12-31, runtime evaluation not run) |
| [chronovm-browser-swarm](https://github.com/apenugon/chronovm/blob/1680b62573444b0c2e2bd564562819b9cd37e313/skills/chronovm-browser-swarm/SKILL.md) | Agent Skill / run parallel headless Playwright/Chromium browser automation, QA verification, and extraction inside hardware-isolated remote Linux 6.12 KVM microVMs without exposing host secrets | [@apenugon](https://github.com/apenugon) | [upstream directory](https://github.com/apenugon/chronovm/tree/1680b62573444b0c2e2bd564562819b9cd37e313/skills/chronovm-browser-swarm) · [plugin manifest](https://github.com/apenugon/chronovm/blob/1680b62573444b0c2e2bd564562819b9cd37e313/.claude-plugin/plugin.json) | [Apache-2.0](https://github.com/apenugon/chronovm/blob/1680b62573444b0c2e2bd564562819b9cd37e313/skills/chronovm-browser-swarm/LICENSE) · plugin `chronovm` v0.4.21 · third-party paid remote execution service (`$0.25` 24h trial key via `POST /edge/v1/agent/trial` or `$5` free starter credit via GitHub OAuth, no card, usage-metered thereafter) · full Claude Code plugin registers remote MCP (`https://chronovm.com/mcp`) via `.mcp.json` sending `Authorization: Bearer ${CHRONOVM_API_KEY}`; standalone Skill is instructions-only (guides agent to call `/edge/v1/agent/trial` when key is unset and run `claude mcp add`; deny those commands or skip plugin install to prevent) · sends target URLs, code, env vars, and outputs to `chronovm.com` (source checked 2027-01-02; runtime not evaluated) |

</details>

## Contributing

Issues and PRs are welcome: new skills, bilingual parity, prompt/evals improvements, installers, and docs.

1. Read [CONTRIBUTING_EN.md](CONTRIBUTING_EN.md) and [skills/SKILL_AUTHORING_EN.md](skills/SKILL_AUTHORING_EN.md)
2. Update zh and en together unless the change is intentionally single-language
3. Run `bash scripts/check_skills_quality.sh` before opening a PR

Edit both `docs/catalog/skills-index*.md` files to update purposes or groups. Run `python3 scripts/generate_readme_catalog.py` to refresh both homepages. Add `--check` to verify without writing.

## License

This repository is licensed under the [PolyForm Noncommercial License 1.0.0](./LICENSE). You may use, modify, and distribute the software for noncommercial purposes only (e.g. personal study, research, experimentation, charitable organizations, educational institutions, public research organizations, or government institutions).
