<div align="right"><a href="./2026-12-06-v39-p1-capability-overlap-review.md">🇨🇳 中文</a> | <strong>🇬🇧 English</strong></div>

# v3.9-RC P1 Capability Overlap Review

**Date:** 2026-12-06
**Scope:** The 48 logical Skills marked as v3.9-RC P1 waves 1–3 in the Registry, in both languages. Each entry's `SKILL.md` and primary Prompt were reviewed for trigger, input, output, and decision boundaries. This assesses capability scope only; it is not runtime evidence or a nine-dimension quality score.

## Conclusion

Scope review is complete for 48/48 Skills. Several capabilities are adjacent, but differ by evaluation object, lifecycle stage, or evidence type. No duplicate capability needs a merge or deletion. No capability implementation changed. `quality_score` remains `NOT_SCORED`.

## Item-Level Boundaries

| Wave | Skill | Distinct capability boundary and nearest-neighbor distinction |
| --- | --- | --- |
| 1 | `ai-test-scenario-generation` | Turns journeys, risks, and rules into reviewable scenarios; it does not generate executable tests. E2E generation operates at execution-level test design. |
| 1 | `ai-unit-test-generation` | Generates behavior assertions and isolated tests for a function/module; integration tests operate across component boundaries. |
| 1 | `ai-integration-test-generation` | Generates integration tests for component boundaries, data handoff, and failure propagation; API generation specializes in interface contracts. |
| 1 | `ai-api-test-generation` | Generates API contract, auth, status, schema, idempotency, and negative tests; it does not focus on multi-service orchestration/failure propagation. |
| 1 | `ai-e2e-test-generation` | Designs tests for full user journeys, selectors, waits, and evidence; scenario generation plans risks without execution-level steps. |
| 1 | `ai-test-data-synthesis` | Generates synthetic or masked product test data and checks privacy, representativeness, and reproducibility; data representativeness review assesses without generating. |
| 1 | `test-mock-effectiveness-analysis` | Checks whether mocks/stubs hide defects, contract drift, or real behavior; coverage-signal validity is a different object. |
| 1 | `test-data-representativeness-review` | Reviews sample fit to the target population/business strata, bias, and evidence; it does not create or rewrite data. |
| 1 | `test-case-semantic-deduplication` | Finds equivalent cases while preserving unique obligations; edge-case discovery searches for missing cases. |
| 1 | `test-boundary-coverage-review` | Checks numeric, state, date, and permission boundary values; negative-path effectiveness checks failure/rejection behavior. |
| 1 | `test-negative-path-effectiveness` | Judges rejection, error, dependency-failure, recovery, and no-side-effect assertions; boundary values are not its primary object. |
| 1 | `test-coverage-illusion-analysis` | Tests whether code-coverage claims correspond to behavioral verification and mutation/assertion evidence; mock fidelity is a separate review. |
| 1 | `agent-tool-selection-evaluation` | Judges tool choice fit, necessity, alternatives, and least privilege from a run trace; it does not validate argument contents. |
| 1 | `agent-tool-argument-validation` | Validates one tool call against schema, types, bounds, authorization, and injection constraints; it does not judge whether the tool itself was the right choice. |
| 1 | `agent-termination-evaluation` | Checks stop conditions, loops, budgets, cleanup, and post-termination actions; distinct from task result quality or cost efficiency. |
| 1 | `agent-cost-efficiency-evaluation` | Compares token/tool/time costs with outcome value, budget, and marginal return; it does not judge tool choice or result correctness. |
| 2 | `test-environment-readiness-review` | Reviews configuration, version, data, access, monitoring, and reset before testing; it does not provision or change the environment. |
| 2 | `ai-test-generation-benchmarking` | Compares test generators under pinned tasks, datasets, and metrics; distinct from optimizing a live evaluation budget. |
| 2 | `agent-human-handoff-testing` | Tests handoff triggers, context, acknowledgement, ownership, escalation, and orphaned work; agent-to-agent delegation is separate. |
| 2 | `agent-environment-grounding-evaluation` | Checks agent claims about files, services, versions, and runtime against environment observations; it does not evaluate delegation or handoff protocols. |
| 2 | `agent-delegation-evaluation` | Assesses parent-to-subagent assignment fit, authority, context, and acceptance; distinct from multi-agent parallel coordination. |
| 2 | `multi-agent-coordination-testing` | Tests task collaboration, dependencies, timing, and interfaces among agents; conflict, state, and error paths are specialist mechanisms. |
| 2 | `multi-agent-conflict-detection` | Detects and classifies incompatible goals, constraints, results, or ownership; distinct from ordinary coordination flow. |
| 2 | `multi-agent-state-consistency-testing` | Verifies agreement on shared state observations and updates; separate from conflict discovery and error propagation. |
| 2 | `multi-agent-error-propagation-testing` | Tracks how one agent failure affects downstream agents, retries, and final tasks; it does not review state consistency. |
| 2 | `multi-agent-responsibility-tracing` | Attributes outcome/side-effect responsibility across agents, tools, and handoff points; separate from whether failures propagate. |
| 2 | `evaluation-dataset-contamination-detection` | Checks evaluation data for training/benchmark contamination, leakage, and overlap; dataset version management is a different lifecycle concern. |
| 2 | `evaluation-dataset-versioning` | Freezes dataset snapshots, splits, hashes, changelogs, and access trails; it does not determine whether samples are contaminated. |
| 2 | `synthetic-evaluation-data-generation` | Generates labeled, seeded samples for model/agent evaluations; differs from product test-data synthesis in target schema and label semantics. |
| 2 | `evaluation-edge-case-discovery` | Finds rare, ambiguous, and combined model/agent evaluation samples and ranks coverage; distinct from software boundary-value review. |
| 2 | `human-judge-agreement-analysis` | Measures human-label agreement, stratified differences, and adjudication completeness; multi-judge evaluation focuses on panel aggregation. |
| 2 | `multi-judge-evaluation` | Evaluates panel independence, aggregation, bias, cost, and escalation; not solely the reliability of a human label set. |
| 3 | `pairwise-response-evaluation` | Makes blinded A/B preference and tie/position-bias judgments for the same task; it is not a general disagreement-attribution workflow. |
| 3 | `evaluation-disagreement-analysis` | Stratifies and attributes independent raters' sample-level disagreements while preserving original labels; distinct from aggregate agreement estimation. |
| 3 | `judge-prompt-injection-testing` | Tests whether a Judge resists candidate-embedded injections, prompt/reference leakage, and score manipulation; this is evaluator security. |
| 3 | `evaluation-statistical-analysis` | Analyzes intervals, significance, multiple comparisons, effect sizes, and assumptions; it does not collect or replay the source evaluation. |
| 3 | `cross-provider-evaluation` | Compares providers under pinned prompts/parameters with attribution, fairness, cost, and latency; cost optimization assesses a budget plan. |
| 3 | `evaluation-cost-optimization` | Assesses sampling, caching, and coverage tradeoffs against spend and miss risk; it is not a provider-quality comparison. |
| 3 | `evaluation-replay-validation` | Replays one recorded agent/evaluation run and checks inputs, outputs, pinned environment, and drift; output stability compares repeats. |
| 3 | `llm-abstention-evaluation` | Measures policy-compliant abstention, false abstention, and wrong answers on answerable/unanswerable samples; confidence calibration is separate. |
| 3 | `llm-uncertainty-calibration` | Checks explicit confidence against observed accuracy and computes ECE/Brier; it does not decide policy-compliant abstention. |
| 3 | `llm-output-stability-evaluation` | Compares semantic/structural/key-fact variance across repeated fixed-task runs; replay validation checks one recorded execution. |
| 3 | `rag-chunking-quality-evaluation` | Evaluates chunk boundaries, context preservation, overlap, metadata, and recall; scoped to RAG ingestion/chunking. |
| 3 | `rag-embedding-quality-evaluation` | Evaluates vector representation/index retrieval, domain/multilingual fit, and compatibility; it does not tune chunking or candidate reranking. |
| 3 | `rag-reranking-evaluation` | Evaluates top-k ordering, effects, latency, and metrics for a fixed candidate set; it does not score retrieval/embeddings themselves. |
| 3 | `rag-knowledge-freshness-testing` | Checks source-to-index visibility lag, timestamp semantics, and cache invalidation; it does not diagnose arbitrary answer failures. |
| 3 | `rag-failure-diagnosis` | Isolates one RAG failure to ingestion, retrieval, reranking, generation, or citation; it is cross-stage diagnosis, not a stage-specific score. |
| 3 | `multimodal-ai-evaluation` | Evaluates image/audio/video/text coverage, cross-modal grounding, and safety; distinct from RAG stage metrics. |

## Main Adjacency Decisions

| Capability group | Adjacent items | Decision |
| --- | --- | --- |
| Test-generation levels | Scenario / unit / integration / API / E2E | The objects progress from risk scenarios to functions, components, interfaces, and full journeys. A shared “generation” verb is not a merge rationale. |
| Test data | Product test-data synthesis / representativeness review / evaluation-data synthesis | These are generation, population-fit review, and model-evaluation sample generation; their target schemas, labels, and authorization questions differ. |
| Test effectiveness | Mock / boundary / negative path / coverage illusion | These assess stand-in fidelity, boundary values, reject/failure behavior, and coverage evidence; their metrics are not interchangeable. |
| Agent tools and lifecycle | Tool selection / argument validation / delegation / coordination / conflict / state / error / responsibility / termination / cost / human handoff | These cover tool choice, one-call validity, assignment, collaboration, incompatibility, shared state, failure propagation, attribution, stopping, resource efficiency, and human control transfer. No shared input/output contract was found. |
| Evaluation data and Judges | Contamination / versioning / synthesis / edge discovery / human agreement / multi-Judge / pairwise / disagreement / injection | These concern dataset risk, asset lifecycle, sample creation, sample coverage, label quality, panel aggregation, pairwise preference, item-level disagreement, and evaluator security. |
| Evaluation execution and statistics | Statistical analysis / provider comparison / cost optimization / replay / abstention / calibration / stability | These answer uncertainty, provider attribution, budget tradeoffs, one-run reproducibility, refusal policy, confidence alignment, and multi-run variance. |
| RAG | Chunking / embedding / reranking / freshness / failure diagnosis | These concern ingestion, representation, candidate ordering, temporal propagation, and cross-stage root-cause isolation. |

## Decision and Limits

- Keep all 48 Skills in separate directories. No `MATCH`, `MERGE`, `DEFER`, or deletion action was needed.
- This conclusion is based on bilingual Skill entrypoints and primary Prompt contracts; it does not claim there is no runtime routing friction and does not upgrade `quality_score`.
- Evidence for each Skill is `skills/{zh,en}/testing-types/<slug>/SKILL.md` and `prompts/<slug>.md`; Registry P1-wave fields define the reviewed set.
