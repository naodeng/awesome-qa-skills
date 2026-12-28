<div align="right"><strong>🇨🇳 中文</strong> | <a href="../en/README.md">🇬🇧 English</a></div>

# 中文 Skills

本目录是中文主语言 Skill 根目录，与 `skills/en` 使用相同 Skill 名和物理结构。

每种语言共 **317** 个 Skill：25 workflows + 286 testing types + 6 Skill Engineering。完整项目说明见 [中文 README](../../README.md) 和 [English README](../../README_EN.md)；长期治理见 [治理路线图](../../docs/governance/SKILL_GOVERNANCE_ROADMAP.md) 与 [治理矩阵](../../docs/SKILL_MATRIX.md)。

## 跨阶段工作流

### 需求发现与分析

| Skill | 目录 |
| --- | --- |
| Testing Skill Discovery | [`discover-testing`](testing-workflows/discover-testing/) |
| 需求到测试工作流 | [`requirement-to-test`](testing-workflows/requirement-to-test/) |
| 产品质量视角 | [`product-quality-perspective`](testing-workflows/product-quality-perspective/) |
| QA 质量视角 | [`qa-quality-perspective`](testing-workflows/qa-quality-perspective/) |
| UX 质量视角 | [`ux-quality-perspective`](testing-workflows/ux-quality-perspective/) |
| 技术质量视角 | [`technical-quality-perspective`](testing-workflows/technical-quality-perspective/) |

### 开发与迭代

| Skill | 目录 |
| --- | --- |
| 日常测试工作流程（中文版） | [`daily-testing-workflow`](testing-workflows/daily-testing-workflow/) |
| 迭代测试工作流程（中文版） | [`sprint-testing-workflow`](testing-workflows/sprint-testing-workflow/) |
| TDD 质量工作流 | [`tdd-quality-workflow`](testing-workflows/tdd-quality-workflow/) |
| 项目交付视角 | [`project-delivery-perspective`](testing-workflows/project-delivery-perspective/) |
| PR 质量审查工作流 | [`pr-quality-review`](testing-workflows/pr-quality-review/) |
| 变更到回归工作流 | [`change-to-regression`](testing-workflows/change-to-regression/) |

### 发布与综合

| Skill | 目录 |
| --- | --- |
| 发布测试工作流程（中文版） | [`release-testing-workflow`](testing-workflows/release-testing-workflow/) |
| AI 特性发布工作流 | [`ai-feature-release-workflow`](testing-workflows/ai-feature-release-workflow/) |
| 多角色质量汇总 | [`multi-role-quality-synthesis`](testing-workflows/multi-role-quality-synthesis/) |

### 专项流程

| Skill | 目录 |
| --- | --- |
| 新功能开发测试流程 | [`new-feature-testing-workflow`](testing-workflows/new-feature-testing-workflow/) |
| 缺陷修复验证流程 | [`bug-fix-verification-workflow`](testing-workflows/bug-fix-verification-workflow/) |
| 回归测试流程 | [`regression-testing-workflow`](testing-workflows/regression-testing-workflow/) |
| API 测试流程 | [`api-testing-workflow`](testing-workflows/api-testing-workflow/) |
| 探索性测试流程 | [`exploratory-testing-workflow`](testing-workflows/exploratory-testing-workflow/) |
| 性能测试流程 | [`performance-testing-workflow`](testing-workflows/performance-testing-workflow/) |
| 安全测试流程 | [`security-testing-workflow`](testing-workflows/security-testing-workflow/) |
| 移动端测试流程 | [`mobile-testing-workflow`](testing-workflows/mobile-testing-workflow/) |
| 端到端测试流程 | [`e2e-testing-workflow`](testing-workflows/e2e-testing-workflow/) |
| 自动化开发流程 | [`automation-development-workflow`](testing-workflows/automation-development-workflow/) |

## 四层能力体系 × 研发测试阶段

### Core QA Skills — 基础质量能力

#### 需求发现与分析

| Skill | 目录 |
| --- | --- |
| 需求分析（中文版） | [`requirements-analysis`](testing-types/requirements-analysis/) |
| 需求分析加强版 | [`requirements-analysis-plus`](testing-types/requirements-analysis-plus/) |

#### 方案设计与测试策略

| Skill | 目录 |
| --- | --- |
| 测试策略（中文版） | [`test-strategy`](testing-types/test-strategy/) |
| 一页纸测试策略 | [`one-page-test-strategy`](testing-types/one-page-test-strategy/) |
| 测试策略加强版 | [`test-strategy-plus`](testing-types/test-strategy-plus/) |
| 测试策略评审 | [`test-strategy-review`](testing-types/test-strategy-review/) |

#### 测试设计与准备

| Skill | 目录 |
| --- | --- |
| 测试用例编写（中文版） | [`test-case-writing`](testing-types/test-case-writing/) |
| 测试用例导入 | [`test-case-importer`](testing-types/test-case-importer/) |
| 测试用例检索 | [`test-case-retrieval`](testing-types/test-case-retrieval/) |
| 测试用例编写加强版 | [`testcase-writer-plus`](testing-types/testcase-writer-plus/) |
| 测试用例评审（中文版） | [`test-case-reviewer`](testing-types/test-case-reviewer/) |
| 测试用例评审加强版 | [`test-case-reviewer-plus`](testing-types/test-case-reviewer-plus/) |
| 决策表测试 | [`decision-table-testing`](testing-types/decision-table-testing/) |
| 状态迁移测试 | [`state-transition-testing`](testing-types/state-transition-testing/) |
| 边界值测试 | [`boundary-value-testing`](testing-types/boundary-value-testing/) |
| 等价类划分 | [`equivalence-partitioning`](testing-types/equivalence-partitioning/) |
| 成对组合测试 | [`pairwise-testing`](testing-types/pairwise-testing/) |
| 组合测试 | [`combinatorial-testing`](testing-types/combinatorial-testing/) |
| 基于模型测试 | [`model-based-testing`](testing-types/model-based-testing/) |
| 基于属性测试 | [`property-based-testing`](testing-types/property-based-testing/) |
| 变形测试 | [`metamorphic-testing`](testing-types/metamorphic-testing/) |
| 测试义务提取 | [`test-obligation-extraction`](testing-types/test-obligation-extraction/) |
| 测试 Oracle 设计 | [`test-oracle-design`](testing-types/test-oracle-design/) |
| 无效测试检测 | [`fake-test-detection`](testing-types/fake-test-detection/) |
| 测试 Oracle 验证 | [`test-oracle-validation`](testing-types/test-oracle-validation/) |
| 测试实现耦合评审 | [`test-implementation-coupling-review`](testing-types/test-implementation-coupling-review/) |
| 测试 Mock 有效性分析 | [`test-mock-effectiveness-analysis`](testing-types/test-mock-effectiveness-analysis/) |
| 测试数据代表性评审 | [`test-data-representativeness-review`](testing-types/test-data-representativeness-review/) |
| 测试用例语义去重 | [`test-case-semantic-deduplication`](testing-types/test-case-semantic-deduplication/) |
| 测试边界覆盖评审 | [`test-boundary-coverage-review`](testing-types/test-boundary-coverage-review/) |
| 测试负向路径有效性 | [`test-negative-path-effectiveness`](testing-types/test-negative-path-effectiveness/) |
| 测试覆盖幻觉分析 | [`test-coverage-illusion-analysis`](testing-types/test-coverage-illusion-analysis/) |

#### 测试执行与分析

| Skill | 目录 |
| --- | --- |
| 功能测试（中文版） | [`functional-testing`](testing-types/functional-testing/) |
| API 测试（中文版） | [`api-testing`](testing-types/api-testing/) |
| 手动/探索性测试（中文版） | [`manual-testing`](testing-types/manual-testing/) |
| 移动端测试（中文版） | [`mobile-testing`](testing-types/mobile-testing/) |
| 可访问性测试（中文版） | [`accessibility-testing`](testing-types/accessibility-testing/) |
| 安全测试（中文版） | [`security-testing`](testing-types/security-testing/) |
| 测试执行证据采集 | [`test-execution-evidence-collection`](testing-types/test-execution-evidence-collection/) |
| 测试结果来源核验 | [`test-result-provenance-review`](testing-types/test-result-provenance-review/) |
| 测试证据完整性评审 | [`test-evidence-integrity-review`](testing-types/test-evidence-integrity-review/) |
| 测试失败分诊 | [`ai-test-failure-triage`](testing-types/ai-test-failure-triage/) |
| AI 测试修复 | [`ai-test-repair`](testing-types/ai-test-repair/) |
| 测试修复验证 | [`test-repair-validation`](testing-types/test-repair-validation/) |
| 自愈测试评审 | [`self-healing-test-review`](testing-types/self-healing-test-review/) |
| 契约漂移分析 | [`contract-drift-analysis`](testing-types/contract-drift-analysis/) |
| 业务工作流测试 | [`business-workflow-testing`](testing-types/business-workflow-testing/) |
| 跨系统端到端测试 | [`cross-system-e2e-testing`](testing-types/cross-system-e2e-testing/) |
| 分布式事务测试 | [`distributed-transaction-testing`](testing-types/distributed-transaction-testing/) |
| 业务状态一致性测试 | [`business-state-consistency-testing`](testing-types/business-state-consistency-testing/) |

#### 发布、缺陷与报告

| Skill | 目录 |
| --- | --- |
| 缺陷上报（中文版） | [`bug-reporting`](testing-types/bug-reporting/) |
| 测试报告（中文版） | [`test-reporting`](testing-types/test-reporting/) |
| 测试报告评审 | [`test-report-review`](testing-types/test-report-review/) |

### Engineering QA Skills — 质量工程能力

#### 需求与质量左移

| Skill | 目录 |
| --- | --- |
| 验收标准评审 | [`acceptance-criteria-review`](testing-types/acceptance-criteria-review/) |
| 需求缺口分析 | [`requirement-gap-analysis`](testing-types/requirement-gap-analysis/) |
| 质量风险分析 | [`quality-risk-analysis`](testing-types/quality-risk-analysis/) |
| 可测试性分析 | [`testability-analysis`](testing-types/testability-analysis/) |
| 需求质量评审 | [`requirement-quality-review`](testing-types/requirement-quality-review/) |
| 需求歧义分析 | [`requirement-ambiguity-analysis`](testing-types/requirement-ambiguity-analysis/) |
| 需求一致性分析 | [`requirement-consistency-analysis`](testing-types/requirement-consistency-analysis/) |
| 需求冲突检测 | [`requirement-conflict-detection`](testing-types/requirement-conflict-detection/) |
| 需求可追踪性分析 | [`requirement-traceability-analysis`](testing-types/requirement-traceability-analysis/) |
| 业务规则提取 | [`business-rule-extraction`](testing-types/business-rule-extraction/) |
| 技术设计质量评审 | [`technical-design-quality-review`](testing-types/technical-design-quality-review/) |
| API 设计质量评审 | [`api-design-quality-review`](testing-types/api-design-quality-review/) |
| 数据库设计质量评审 | [`database-design-quality-review`](testing-types/database-design-quality-review/) |
| 可观测性设计评审 | [`observability-design-review`](testing-types/observability-design-review/) |
| 错误处理设计评审 | [`error-handling-design-review`](testing-types/error-handling-design-review/) |
| 测试范围分析 | [`test-scope-analysis`](testing-types/test-scope-analysis/) |
| 测试缺口分析 | [`test-gap-analysis`](testing-types/test-gap-analysis/) |
| 基于风险的测试 | [`risk-based-testing`](testing-types/risk-based-testing/) |
| 边界场景发现 | [`edge-case-discovery`](testing-types/edge-case-discovery/) |
| 负向场景发现 | [`negative-scenario-discovery`](testing-types/negative-scenario-discovery/) |

#### Reliability and Security — 可靠性与安全

| Skill | 目录 |
| --- | --- |
| 可靠性测试 | [`reliability-testing`](testing-types/reliability-testing/) |
| 韧性测试 | [`resilience-testing`](testing-types/resilience-testing/) |
| 混沌测试 | [`chaos-testing`](testing-types/chaos-testing/) |
| 故障切换测试 | [`failover-testing`](testing-types/failover-testing/) |
| 恢复测试 | [`recovery-testing`](testing-types/recovery-testing/) |
| 重试测试 | [`retry-testing`](testing-types/retry-testing/) |
| 超时测试 | [`timeout-testing`](testing-types/timeout-testing/) |
| 熔断器测试 | [`circuit-breaker-testing`](testing-types/circuit-breaker-testing/) |
| 依赖故障测试 | [`dependency-failure-testing`](testing-types/dependency-failure-testing/) |
| 灾备测试 | [`disaster-recovery-testing`](testing-types/disaster-recovery-testing/) |
| 身份认证测试 | [`authentication-testing`](testing-types/authentication-testing/) |
| 授权测试 | [`authorization-testing`](testing-types/authorization-testing/) |
| 会话安全测试 | [`session-security-testing`](testing-types/session-security-testing/) |
| API 安全测试 | [`api-security-testing`](testing-types/api-security-testing/) |
| 安全需求审查 | [`security-requirement-review`](testing-types/security-requirement-review/) |
| 威胁建模 | [`threat-modeling`](testing-types/threat-modeling/) |
| 敏感信息暴露审查 | [`secrets-exposure-review`](testing-types/secrets-exposure-review/) |

#### 质量工程与效能

| Skill | 目录 |
| --- | --- |
| 质量门禁设计 | [`quality-gate-design`](testing-types/quality-gate-design/) |
| 质量指标设计 | [`quality-metrics-design`](testing-types/quality-metrics-design/) |
| 质量仪表盘设计 | [`quality-dashboard-design`](testing-types/quality-dashboard-design/) |
| 质量债务分析 | [`quality-debt-analysis`](testing-types/quality-debt-analysis/) |
| 质量成熟度评估 | [`quality-maturity-assessment`](testing-types/quality-maturity-assessment/) |
| 测试有效性分析 | [`test-effectiveness-analysis`](testing-types/test-effectiveness-analysis/) |
| 评估策略设计 | [`evaluation-strategy-design`](testing-types/evaluation-strategy-design/) |
| 评估数据集设计 | [`evaluation-dataset-design`](testing-types/evaluation-dataset-design/) |
| 黄金数据集构建 | [`golden-dataset-construction`](testing-types/golden-dataset-construction/) |
| 评估量规设计 | [`evaluation-rubric-design`](testing-types/evaluation-rubric-design/) |
| 评估指标设计 | [`evaluation-metric-design`](testing-types/evaluation-metric-design/) |
| 评估数据集质量评审 | [`evaluation-dataset-quality-review`](testing-types/evaluation-dataset-quality-review/) |
| 评估覆盖分析 | [`evaluation-coverage-analysis`](testing-types/evaluation-coverage-analysis/) |
| 生产轨迹转评测 | [`production-trace-to-eval`](testing-types/production-trace-to-eval/) |
| LLM Judge 设计 | [`llm-judge-design`](testing-types/llm-judge-design/) |
| LLM Judge 校准 | [`llm-judge-calibration`](testing-types/llm-judge-calibration/) |
| LLM Judge 偏差分析 | [`llm-judge-bias-analysis`](testing-types/llm-judge-bias-analysis/) |
| LLM Judge 可靠性评估 | [`llm-judge-reliability-evaluation`](testing-types/llm-judge-reliability-evaluation/) |
| 评估 Harness 设计 | [`evaluation-harness-design`](testing-types/evaluation-harness-design/) |
| 评估基线管理 | [`evaluation-baseline-management`](testing-types/evaluation-baseline-management/) |
| 自动化投资回报分析 | [`automation-roi-analysis`](testing-types/automation-roi-analysis/) |
| 测试瓶颈分析 | [`testing-bottleneck-analysis`](testing-types/testing-bottleneck-analysis/) |
| 质量工程阻力分析 | [`quality-friction-analysis`](testing-types/quality-friction-analysis/) |
| 回归优化 | [`regression-optimization`](testing-types/regression-optimization/) |
| CI 测试优化 | [`ci-test-optimization`](testing-types/ci-test-optimization/) |
| 测试运行时间优化 | [`test-runtime-optimization`](testing-types/test-runtime-optimization/) |
| 测试维护成本分析 | [`test-maintenance-cost-analysis`](testing-types/test-maintenance-cost-analysis/) |
| 质量生产力指标 | [`quality-productivity-metrics`](testing-types/quality-productivity-metrics/) |
| 评估回归分析 | [`evaluation-regression-analysis`](testing-types/evaluation-regression-analysis/) |
| 评估失败分类 | [`evaluation-failure-taxonomy`](testing-types/evaluation-failure-taxonomy/) |
| 评估结果方差分析 | [`evaluation-result-variance-analysis`](testing-types/evaluation-result-variance-analysis/) |
| 跨模型评估 | [`cross-model-evaluation`](testing-types/cross-model-evaluation/) |
| 评估门禁设计 | [`evaluation-gate-design`](testing-types/evaluation-gate-design/) |
| 评估可复现性评审 | [`evaluation-reproducibility-review`](testing-types/evaluation-reproducibility-review/) |
| 测试证据可追踪性 | [`test-evidence-traceability`](testing-types/test-evidence-traceability/) |
| 质量证据完整性评审 | [`quality-evidence-integrity-review`](testing-types/quality-evidence-integrity-review/) |
| 评估数据集污染检测 | [`evaluation-dataset-contamination-detection`](testing-types/evaluation-dataset-contamination-detection/) |
| 评估数据集版本管理 | [`evaluation-dataset-versioning`](testing-types/evaluation-dataset-versioning/) |
| 合成评估数据生成 | [`synthetic-evaluation-data-generation`](testing-types/synthetic-evaluation-data-generation/) |
| 评估边缘用例发现 | [`evaluation-edge-case-discovery`](testing-types/evaluation-edge-case-discovery/) |
| 人工 Judge 一致性分析 | [`human-judge-agreement-analysis`](testing-types/human-judge-agreement-analysis/) |
| 多 Judge 评估 | [`multi-judge-evaluation`](testing-types/multi-judge-evaluation/) |
| 成对响应评估 | [`pairwise-response-evaluation`](testing-types/pairwise-response-evaluation/) |
| 评估分歧分析 | [`evaluation-disagreement-analysis`](testing-types/evaluation-disagreement-analysis/) |
| 评估统计分析 | [`evaluation-statistical-analysis`](testing-types/evaluation-statistical-analysis/) |
| 跨 Provider 评估 | [`cross-provider-evaluation`](testing-types/cross-provider-evaluation/) |
| 评估成本优化 | [`evaluation-cost-optimization`](testing-types/evaluation-cost-optimization/) |
| 评估回放验证 | [`evaluation-replay-validation`](testing-types/evaluation-replay-validation/) |

#### 开发与持续集成

| Skill | 目录 |
| --- | --- |
| 代码审查（中文版） | [`code-review`](testing-types/code-review/) |
| AI 生成代码评审 | [`ai-generated-code-review`](testing-types/ai-generated-code-review/) |
| 变更影响分析 | [`change-impact-analysis`](testing-types/change-impact-analysis/) |
| PR 测试影响分析 | [`pr-test-impact-analysis`](testing-types/pr-test-impact-analysis/) |
| API 契约测试 | [`api-contract-testing`](testing-types/api-contract-testing/) |
| 自动化测试（中文版） | [`automation-testing`](testing-types/automation-testing/) |
| API Schema 校验 | [`api-schema-validation`](testing-types/api-schema-validation/) |
| API 负向测试 | [`api-negative-testing`](testing-types/api-negative-testing/) |
| API 幂等性测试 | [`api-idempotency-testing`](testing-types/api-idempotency-testing/) |
| API 分页测试 | [`api-pagination-testing`](testing-types/api-pagination-testing/) |
| API 限流测试 | [`api-rate-limit-testing`](testing-types/api-rate-limit-testing/) |
| API 版本兼容性测试 | [`api-version-compatibility-testing`](testing-types/api-version-compatibility-testing/) |
| API 错误契约测试 | [`api-error-contract-testing`](testing-types/api-error-contract-testing/) |
| AI 代码变更验证 | [`ai-code-change-verification`](testing-types/ai-code-change-verification/) |
| Agent 生成 PR 验证 | [`agent-generated-pr-validation`](testing-types/agent-generated-pr-validation/) |
| AI 缺陷修复验证 | [`ai-bugfix-verification`](testing-types/ai-bugfix-verification/) |
| AI 生成代码验证 | [`ai-generated-code-verification`](testing-types/ai-generated-code-verification/) |

#### 测试数据与自动化实现

| Skill | 目录 |
| --- | --- |
| 测试数据需求分析 | [`test-data-requirement-analysis`](testing-types/test-data-requirement-analysis/) |
| 测试数据生成 | [`test-data-generation`](testing-types/test-data-generation/) |
| Bruno 接口自动化 | [`api-test-bruno`](testing-types/api-test-bruno/) |
| Postman API 测试 | [`api-test-postman`](testing-types/api-test-postman/) |
| Pytest 接口自动化 | [`api-test-pytest`](testing-types/api-test-pytest/) |
| RestAssured 接口自动化 | [`api-test-restassure`](testing-types/api-test-restassure/) |
| Supertest 接口自动化 | [`api-test-supertest`](testing-types/api-test-supertest/) |
| Selenium UI 自动化测试 | [`ui-test-selenium`](testing-types/ui-test-selenium/) |
| Playwright UI 自动化测试 | [`ui-test-playwright`](testing-types/ui-test-playwright/) |
| TestCafe UI 自动化测试 | [`ui-test-testcafe`](testing-types/ui-test-testcafe/) |
| Cypress UI 自动化测试 | [`ui-test-cypress`](testing-types/ui-test-cypress/) |
| Puppeteer UI 自动化测试 | [`ui-test-puppeteer`](testing-types/ui-test-puppeteer/) |
| WebdriverIO UI 自动化测试 | [`ui-test-webdriverio`](testing-types/ui-test-webdriverio/) |
| UI 测试策略 | [`ui-test-strategy`](testing-types/ui-test-strategy/) |
| UI 测试选择器评审 | [`ui-test-selector-review`](testing-types/ui-test-selector-review/) |
| UI 测试等待策略评审 | [`ui-test-wait-strategy-review`](testing-types/ui-test-wait-strategy-review/) |
| 视觉回归测试 | [`visual-regression-testing`](testing-types/visual-regression-testing/) |
| 跨浏览器测试 | [`cross-browser-testing`](testing-types/cross-browser-testing/) |
| 数据管道测试 | [`data-pipeline-testing`](testing-types/data-pipeline-testing/) |
| 数据对账测试 | [`data-reconciliation-testing`](testing-types/data-reconciliation-testing/) |
| 数据迁移验证 | [`data-migration-validation`](testing-types/data-migration-validation/) |
| 数据质量规则设计 | [`data-quality-rule-design`](testing-types/data-quality-rule-design/) |
| CDC 一致性测试 | [`cdc-consistency-testing`](testing-types/cdc-consistency-testing/) |
| 测试环境就绪评审 | [`test-environment-readiness-review`](testing-types/test-environment-readiness-review/) |

#### 测试执行与回归智能

| Skill | 目录 |
| --- | --- |
| 不稳定测试分析 | [`flaky-test-analysis`](testing-types/flaky-test-analysis/) |
| 回归范围分析 | [`regression-scope-analysis`](testing-types/regression-scope-analysis/) |
| 回归测试选择 | [`regression-test-selection`](testing-types/regression-test-selection/) |
| AI 辅助测试（中文版） | [`ai-assisted-testing`](testing-types/ai-assisted-testing/) |
| AI 生成测试评审 | [`ai-generated-test-review`](testing-types/ai-generated-test-review/) |
| 测试代码评审 | [`test-code-review`](testing-types/test-code-review/) |
| 变异测试分析 | [`mutation-testing-analysis`](testing-types/mutation-testing-analysis/) |
| Mock 质量评审 | [`mock-quality-review`](testing-types/mock-quality-review/) |
| 测试套件健康度分析 | [`test-suite-health-analysis`](testing-types/test-suite-health-analysis/) |

#### 性能工程与容量决策

| Skill | 目录 |
| --- | --- |
| 性能测试（中文版） | [`performance-testing`](testing-types/performance-testing/) |
| k6 性能测试 | [`performance-test-k6`](testing-types/performance-test-k6/) |
| Gatling 性能测试 | [`performance-test-gatling`](testing-types/performance-test-gatling/) |
| JMeter 性能测试 | [`performance-test-jmeter`](testing-types/performance-test-jmeter/) |
| 性能负载建模 | [`performance-workload-modeling`](testing-types/performance-workload-modeling/) |
| 性能结果分析 | [`performance-result-analysis`](testing-types/performance-result-analysis/) |
| 性能瓶颈分析 | [`performance-bottleneck-analysis`](testing-types/performance-bottleneck-analysis/) |
| 性能回归分析 | [`performance-regression-analysis`](testing-types/performance-regression-analysis/) |
| 容量规划分析 | [`capacity-planning-analysis`](testing-types/capacity-planning-analysis/) |

#### 复盘与持续改进

| Skill | 目录 |
| --- | --- |
| 根因分析 | [`root-cause-analysis`](testing-types/root-cause-analysis/) |
| 日志分析 | [`log-analysis`](testing-types/log-analysis/) |

### Production Quality Skills — 生产质量能力

#### 发布与生产验证

| Skill | 目录 |
| --- | --- |
| 生产验证 | [`production-verification`](testing-types/production-verification/) |

#### 生产运行与事故响应

| Skill | 目录 |
| --- | --- |
| 生产事故分析 | [`production-incident-analysis`](testing-types/production-incident-analysis/) |
| 分布式 Trace 分析 | [`distributed-trace-analysis`](testing-types/distributed-trace-analysis/) |
| 指标异常分析 | [`metrics-anomaly-analysis`](testing-types/metrics-anomaly-analysis/) |

### AI Native QA Skills — AI 原生质量能力

#### AI 功能需求与风险

| Skill | 目录 |
| --- | --- |
| AI 功能测试 | [`ai-feature-testing`](testing-types/ai-feature-testing/) |
| AI 编码任务质量评审 | [`ai-coding-task-quality-review`](testing-types/ai-coding-task-quality-review/) |
| AI 实施计划评审 | [`ai-implementation-plan-review`](testing-types/ai-implementation-plan-review/) |
| AI 测试生成策略 | [`ai-test-generation-strategy`](testing-types/ai-test-generation-strategy/) |
| 测试生成上下文工程 | [`test-generation-context-engineering`](testing-types/test-generation-context-engineering/) |
| AI 测试场景生成 | [`ai-test-scenario-generation`](testing-types/ai-test-scenario-generation/) |
| AI 单元测试生成 | [`ai-unit-test-generation`](testing-types/ai-unit-test-generation/) |
| AI 集成测试生成 | [`ai-integration-test-generation`](testing-types/ai-integration-test-generation/) |
| AI API 测试生成 | [`ai-api-test-generation`](testing-types/ai-api-test-generation/) |
| AI 端到端测试生成 | [`ai-e2e-test-generation`](testing-types/ai-e2e-test-generation/) |
| AI 测试数据合成 | [`ai-test-data-synthesis`](testing-types/ai-test-data-synthesis/) |
| AI 测试生成基准评估 | [`ai-test-generation-benchmarking`](testing-types/ai-test-generation-benchmarking/) |

#### LLM 与 Prompt 评测设计

| Skill | 目录 |
| --- | --- |
| LLM Eval 设计 | [`llm-evaluation-design`](testing-types/llm-evaluation-design/) |
| LLM 测试 | [`llm-testing`](testing-types/llm-testing/) |
| 结构化输出测试 | [`structured-output-testing`](testing-types/structured-output-testing/) |
| Prompt 测试 | [`prompt-testing`](testing-types/prompt-testing/) |
| RAG 质量测试 | [`rag-quality-testing`](testing-types/rag-quality-testing/) |
| RAG 检索测试 | [`rag-retrieval-testing`](testing-types/rag-retrieval-testing/) |
| LLM 幻觉测试 | [`llm-hallucination-testing`](testing-types/llm-hallucination-testing/) |
| LLM 一致性测试 | [`llm-consistency-testing`](testing-types/llm-consistency-testing/) |
| LLM 有据性评估 | [`llm-groundedness-evaluation`](testing-types/llm-groundedness-evaluation/) |
| LLM 忠实性评估 | [`llm-faithfulness-evaluation`](testing-types/llm-faithfulness-evaluation/) |
| LLM 长上下文评估 | [`llm-long-context-evaluation`](testing-types/llm-long-context-evaluation/) |
| LLM 多轮对话评估 | [`llm-multi-turn-evaluation`](testing-types/llm-multi-turn-evaluation/) |
| LLM 模型升级验证 | [`llm-model-upgrade-validation`](testing-types/llm-model-upgrade-validation/) |
| RAG 引用核验 | [`rag-citation-verification`](testing-types/rag-citation-verification/) |
| RAG 访问控制测试 | [`rag-access-control-testing`](testing-types/rag-access-control-testing/) |
| RAG 端到端评估 | [`rag-end-to-end-evaluation`](testing-types/rag-end-to-end-evaluation/) |
| LLM 弃权评估 | [`llm-abstention-evaluation`](testing-types/llm-abstention-evaluation/) |
| LLM 不确定性校准 | [`llm-uncertainty-calibration`](testing-types/llm-uncertainty-calibration/) |
| LLM 输出稳定性评估 | [`llm-output-stability-evaluation`](testing-types/llm-output-stability-evaluation/) |
| RAG 分块质量评估 | [`rag-chunking-quality-evaluation`](testing-types/rag-chunking-quality-evaluation/) |
| RAG 嵌入质量评估 | [`rag-embedding-quality-evaluation`](testing-types/rag-embedding-quality-evaluation/) |
| RAG 重排评估 | [`rag-reranking-evaluation`](testing-types/rag-reranking-evaluation/) |
| RAG 知识新鲜度测试 | [`rag-knowledge-freshness-testing`](testing-types/rag-knowledge-freshness-testing/) |
| RAG 失败诊断 | [`rag-failure-diagnosis`](testing-types/rag-failure-diagnosis/) |
| 多模态 AI 评估 | [`multimodal-ai-evaluation`](testing-types/multimodal-ai-evaluation/) |

> `prompt-regression-testing` 是 `prompt-testing` 内名为 `prompt-regression` 的增强模式，不创建别名目录。

#### Agent、工具与安全测试

| Skill | 目录 |
| --- | --- |
| AI Agent 测试 | [`ai-agent-testing`](testing-types/ai-agent-testing/) |
| Agent 工具调用测试 | [`agent-tool-testing`](testing-types/agent-tool-testing/) |
| Agent 任务成功评估 | [`agent-task-success-evaluation`](testing-types/agent-task-success-evaluation/) |
| Agent 轨迹评估 | [`agent-trajectory-evaluation`](testing-types/agent-trajectory-evaluation/) |
| Agent 计划评估 | [`agent-planning-evaluation`](testing-types/agent-planning-evaluation/) |
| Agent 副作用验证 | [`agent-side-effect-verification`](testing-types/agent-side-effect-verification/) |
| Agent 目标漂移检测 | [`agent-goal-drift-detection`](testing-types/agent-goal-drift-detection/) |
| Agent 指令遵循评估 | [`agent-instruction-adherence-evaluation`](testing-types/agent-instruction-adherence-evaluation/) |
| Agent 可复现性评估 | [`agent-reproducibility-evaluation`](testing-types/agent-reproducibility-evaluation/) |
| Agent 上下文完整性测试 | [`agent-context-integrity-testing`](testing-types/agent-context-integrity-testing/) |
| 多 Agent 交接验证 | [`multi-agent-handoff-validation`](testing-types/multi-agent-handoff-validation/) |
| 多 Agent 工作流评估 | [`multi-agent-workflow-evaluation`](testing-types/multi-agent-workflow-evaluation/) |
| MCP 服务端测试 | [`mcp-server-testing`](testing-types/mcp-server-testing/) |
| Prompt Injection 测试 | [`prompt-injection-testing`](testing-types/prompt-injection-testing/) |
| Agent 循环测试 | [`agent-loop-testing`](testing-types/agent-loop-testing/) |
| Agent 记忆测试 | [`agent-memory-testing`](testing-types/agent-memory-testing/) |
| Agent 权限测试 | [`agent-permission-testing`](testing-types/agent-permission-testing/) |
| Agent 故障恢复测试 | [`agent-failure-recovery-testing`](testing-types/agent-failure-recovery-testing/) |
| 长运行 Agent 测试 | [`agent-long-running-testing`](testing-types/agent-long-running-testing/) |
| 多 Agent 测试 | [`multi-agent-testing`](testing-types/multi-agent-testing/) |
| AI 安全测试 | [`ai-safety-testing`](testing-types/ai-safety-testing/) |
| Agent 范围漂移评审 | [`agent-scope-drift-review`](testing-types/agent-scope-drift-review/) |
| Agent 任务完成验证 | [`agent-task-completion-verification`](testing-types/agent-task-completion-verification/) |
| AI 数据泄漏测试 | [`ai-data-leakage-testing`](testing-types/ai-data-leakage-testing/) |
| Agent 过度自主测试 | [`agent-excessive-agency-testing`](testing-types/agent-excessive-agency-testing/) |
| Agent 工具输出信任测试 | [`agent-tool-output-trust-testing`](testing-types/agent-tool-output-trust-testing/) |
| Agent 不可信上下文测试 | [`agent-untrusted-context-testing`](testing-types/agent-untrusted-context-testing/) |
| AI 人工监督验证 | [`ai-human-oversight-validation`](testing-types/ai-human-oversight-validation/) |
| AI Guardrail 评估 | [`ai-guardrail-evaluation`](testing-types/ai-guardrail-evaluation/) |
| AI 生产监控设计 | [`ai-production-monitoring-design`](testing-types/ai-production-monitoring-design/) |
| AI 质量漂移检测 | [`ai-quality-drift-detection`](testing-types/ai-quality-drift-detection/) |
| AI 生产轨迹分析 | [`ai-production-trace-analysis`](testing-types/ai-production-trace-analysis/) |
| AI 反馈闭环设计 | [`ai-feedback-loop-design`](testing-types/ai-feedback-loop-design/) |
| Agent 工具选择评估 | [`agent-tool-selection-evaluation`](testing-types/agent-tool-selection-evaluation/) |
| Agent 工具参数验证 | [`agent-tool-argument-validation`](testing-types/agent-tool-argument-validation/) |
| Agent 终止评估 | [`agent-termination-evaluation`](testing-types/agent-termination-evaluation/) |
| Agent 成本效率评估 | [`agent-cost-efficiency-evaluation`](testing-types/agent-cost-efficiency-evaluation/) |
| Agent 人工交接测试 | [`agent-human-handoff-testing`](testing-types/agent-human-handoff-testing/) |
| Agent 环境接地评估 | [`agent-environment-grounding-evaluation`](testing-types/agent-environment-grounding-evaluation/) |
| Agent 委派评估 | [`agent-delegation-evaluation`](testing-types/agent-delegation-evaluation/) |
| 多 Agent 协调测试 | [`multi-agent-coordination-testing`](testing-types/multi-agent-coordination-testing/) |
| 多 Agent 冲突检测 | [`multi-agent-conflict-detection`](testing-types/multi-agent-conflict-detection/) |
| 多 Agent 状态一致性测试 | [`multi-agent-state-consistency-testing`](testing-types/multi-agent-state-consistency-testing/) |
| 多 Agent 错误传播测试 | [`multi-agent-error-propagation-testing`](testing-types/multi-agent-error-propagation-testing/) |
| 多 Agent 责任追踪 | [`multi-agent-responsibility-tracing`](testing-types/multi-agent-responsibility-tracing/) |
| Judge 提示注入测试 | [`judge-prompt-injection-testing`](testing-types/judge-prompt-injection-testing/) |

## Skill Engineering（横向治理）

| Skill | 目录 |
| --- | --- |
| Skill 变更验证 | [`skill-change-verification`](skill-engineering/skill-change-verification/) |
| Skill 质量审查 | [`skill-quality-review`](skill-engineering/skill-quality-review/) |
| Skill 评测 | [`skill-evaluation`](skill-engineering/skill-evaluation/) |
| Skill 文案契约审查 | [`skill-prose-review`](skill-engineering/skill-prose-review/) |
| 过程性文案清理 | [`skill-prose-trim`](skill-engineering/skill-prose-trim/) |
| Skill 供应链安全审查 | [`skill-security-review`](skill-engineering/skill-security-review/) |

物理目录不随逻辑分类变化。完整双语索引见 [skills-index.md](../../docs/catalog/skills-index.md)。
