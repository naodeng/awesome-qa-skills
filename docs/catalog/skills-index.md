<div align="right"><strong>🇨🇳 中文</strong> | <a href="./skills-index_EN.md">🇬🇧 English</a></div>

# Skills 全量索引

每种语言包含 25 个工作流、286 个测试类型和 6 个 Skill Engineering，共 317 个；中英文合计 634 个目录。以下是逻辑导航，实际目录不变。长期治理入口见 [Skill 治理路线图](../governance/SKILL_GOVERNANCE_ROADMAP.md)、[治理矩阵](../SKILL_MATRIX.md)、[匹配登记表](../SKILL_MATCHING_REGISTER.md)。

Composition 路由和组合关系见 [v1.5.2 Composition Catalog](skills-composition.md)；它是导航元数据，不是安装依赖或自动执行链。

## 跨阶段工作流

### 需求发现与分析

| Skill | 中文 | English | 主要用途 |
| --- | --- | --- | --- |
| `discover-testing` | [中文](../../skills/zh/testing-workflows/discover-testing/) | [English](../../skills/en/testing-workflows/discover-testing/) | 在执行前根据需求、阶段和风险选择合适的测试 Skill。 |
| `requirement-to-test` | [中文](../../skills/zh/testing-workflows/requirement-to-test/) | [English](../../skills/en/testing-workflows/requirement-to-test/) | 串联需求质量、可测试性、策略、用例设计与需求追踪。 |
| `product-quality-perspective` | [中文](../../skills/zh/testing-workflows/product-quality-perspective/) | [English](../../skills/en/testing-workflows/product-quality-perspective/) | 从产品视角在需求、策略、评审、用例和报告阶段识别用户价值、业务规则、验收与风险。 |
| `qa-quality-perspective` | [中文](../../skills/zh/testing-workflows/qa-quality-perspective/) | [English](../../skills/en/testing-workflows/qa-quality-perspective/) | 在质量各阶段基于证据评估可测试性、风险驱动覆盖、缺陷风险与质量结论边界。 |
| `ux-quality-perspective` | [中文](../../skills/zh/testing-workflows/ux-quality-perspective/) | [English](../../skills/en/testing-workflows/ux-quality-perspective/) | 以 UX 视角在质量阶段识别信息架构、交互状态、一致性、响应式与无障碍风险。 |
| `technical-quality-perspective` | [中文](../../skills/zh/testing-workflows/technical-quality-perspective/) | [English](../../skills/en/testing-workflows/technical-quality-perspective/) | 在指定交付阶段基于证据输出技术质量发现。 |

### 开发与迭代

| Skill | 中文 | English | 主要用途 |
| --- | --- | --- | --- |
| `daily-testing-workflow` | [中文](../../skills/zh/testing-workflows/daily-testing-workflow/) | [English](../../skills/en/testing-workflows/daily-testing-workflow/) | 安排当日测试、执行跟踪、缺陷报告和收尾交接。 |
| `sprint-testing-workflow` | [中文](../../skills/zh/testing-workflows/sprint-testing-workflow/) | [English](../../skills/en/testing-workflows/sprint-testing-workflow/) | 安排从迭代计划到评审和复盘的测试工作。 |
| `tdd-quality-workflow` | [中文](../../skills/zh/testing-workflows/tdd-quality-workflow/) | [English](../../skills/en/testing-workflows/tdd-quality-workflow/) | 按 Red、Green、Refactor 记录可核对的测试与质量证据。 |
| `project-delivery-perspective` | [中文](../../skills/zh/testing-workflows/project-delivery-perspective/) | [English](../../skills/en/testing-workflows/project-delivery-perspective/) | 在支持的策略与报告评审阶段记录带来源的交付约束和行动，不改变质量事实。 |
| `pr-quality-review` | [中文](../../skills/zh/testing-workflows/pr-quality-review/) | [English](../../skills/en/testing-workflows/pr-quality-review/) | 汇总代码审查、测试影响、测试有效性和证据门禁。 |
| `change-to-regression` | [中文](../../skills/zh/testing-workflows/change-to-regression/) | [English](../../skills/en/testing-workflows/change-to-regression/) | 编码前生成回归护栏，或从已实现变更推导回归范围和未覆盖风险。 |

### 发布与综合

| Skill | 中文 | English | 主要用途 |
| --- | --- | --- | --- |
| `release-testing-workflow` | [中文](../../skills/zh/testing-workflows/release-testing-workflow/) | [English](../../skills/en/testing-workflows/release-testing-workflow/) | 核对发布范围、质量证据和回滚准备，给出上线建议及发布后监控计划。 |
| `ai-feature-release-workflow` | [中文](../../skills/zh/testing-workflows/ai-feature-release-workflow/) | [English](../../skills/en/testing-workflows/ai-feature-release-workflow/) | 连接 AI 评测门禁、灰度/影子、线上质量观察与回滚准备。 |
| `multi-role-quality-synthesis` | [中文](../../skills/zh/testing-workflows/multi-role-quality-synthesis/) | [English](../../skills/en/testing-workflows/multi-role-quality-synthesis/) | 将同一阶段的多角色报告合并为保留来源、分歧和质量边界的可追溯汇总 |

### 专项流程

| Skill | 中文 | English | 主要用途 |
| --- | --- | --- | --- |
| `new-feature-testing-workflow` | [中文](../../skills/zh/testing-workflows/new-feature-testing-workflow/) | [English](../../skills/en/testing-workflows/new-feature-testing-workflow/) | 从需求和验收条件确定测试范围，汇总执行证据与发布风险。 |
| `bug-fix-verification-workflow` | [中文](../../skills/zh/testing-workflows/bug-fix-verification-workflow/) | [English](../../skills/en/testing-workflows/bug-fix-verification-workflow/) | 复现原缺陷，对照修复前后的结果，检查受影响的相邻功能。 |
| `regression-testing-workflow` | [中文](../../skills/zh/testing-workflows/regression-testing-workflow/) | [English](../../skills/en/testing-workflows/regression-testing-workflow/) | 分析变更影响，选择回归集，汇总失败、未测范围和剩余风险。 |
| `api-testing-workflow` | [中文](../../skills/zh/testing-workflows/api-testing-workflow/) | [English](../../skills/en/testing-workflows/api-testing-workflow/) | 从接口合同选择正反例，核对响应与业务状态，整理可复查的证据。 |
| `exploratory-testing-workflow` | [中文](../../skills/zh/testing-workflows/exploratory-testing-workflow/) | [English](../../skills/en/testing-workflows/exploratory-testing-workflow/) | 围绕风险制定探索章程，记录会话发现和下一轮探索方向。 |
| `performance-testing-workflow` | [中文](../../skills/zh/testing-workflows/performance-testing-workflow/) | [English](../../skills/en/testing-workflows/performance-testing-workflow/) | 明确负载模型和指标门槛，对照基线分析瓶颈与容量风险。 |
| `security-testing-workflow` | [中文](../../skills/zh/testing-workflows/security-testing-workflow/) | [English](../../skills/en/testing-workflows/security-testing-workflow/) | 确认授权边界，按风险安排安全检查，跟踪修复和复验结果。 |
| `mobile-testing-workflow` | [中文](../../skills/zh/testing-workflows/mobile-testing-workflow/) | [English](../../skills/en/testing-workflows/mobile-testing-workflow/) | 按设备、系统和网络条件选择场景，汇总兼容性证据与覆盖缺口。 |
| `e2e-testing-workflow` | [中文](../../skills/zh/testing-workflows/e2e-testing-workflow/) | [English](../../skills/en/testing-workflows/e2e-testing-workflow/) | 选择关键用户旅程，准备数据和环境，核对跨系统结果与清理情况。 |
| `automation-development-workflow` | [中文](../../skills/zh/testing-workflows/automation-development-workflow/) | [English](../../skills/en/testing-workflows/automation-development-workflow/) | 评估自动化候选，设计脚本与断言，规划持续集成和维护交接。 |

## 四层能力体系 × 研发测试阶段

### Core QA Skills — 基础质量能力

#### 需求发现与分析

| Skill | 中文 | English | 主要用途 |
| --- | --- | --- | --- |
| `requirements-analysis` | [中文](../../skills/zh/testing-types/requirements-analysis/) | [English](../../skills/en/testing-types/requirements-analysis/) | 在测试设计前识别需求测试点、边界、依赖和风险。 |
| `requirements-analysis-plus` | [中文](../../skills/zh/testing-types/requirements-analysis-plus/) | [English](../../skills/en/testing-types/requirements-analysis-plus/) | 解析多种需求文档并输出结构化的需求分析。 |

#### 方案设计与测试策略

| Skill | 中文 | English | 主要用途 |
| --- | --- | --- | --- |
| `test-strategy` | [中文](../../skills/zh/testing-types/test-strategy/) | [English](../../skills/en/testing-types/test-strategy/) | 定义测试范围、方法、资源、风险和质量门禁。 |
| `one-page-test-strategy` | [中文](../../skills/zh/testing-types/one-page-test-strategy/) | [English](../../skills/en/testing-types/one-page-test-strategy/) | 一页呈现七阶段生命周期、功能/性能/安全、测试象限、精益分层与迭代反馈。 |
| `test-strategy-plus` | [中文](../../skills/zh/testing-types/test-strategy-plus/) | [English](../../skills/en/testing-types/test-strategy-plus/) | 结合需求、分析、技术与计划文档编写结构化测试策略。 |
| `test-strategy-review` | [中文](../../skills/zh/testing-types/test-strategy-review/) | [English](../../skills/en/testing-types/test-strategy-review/) | 基于证据评审测试策略，区分阻塞项与条件项并给出 Human 待决的 AI 建议 |

#### 测试设计与准备

| Skill | 中文 | English | 主要用途 |
| --- | --- | --- | --- |
| `test-case-writing` | [中文](../../skills/zh/testing-types/test-case-writing/) | [English](../../skills/en/testing-types/test-case-writing/) | 编写覆盖正常、异常和边界场景的高质量测试用例。 |
| `test-case-importer` | [中文](../../skills/zh/testing-types/test-case-importer/) | [English](../../skills/en/testing-types/test-case-importer/) | 将已有用例映射为可追溯的导入预览，并在写入前确认目标与字段。 |
| `test-case-retrieval` | [中文](../../skills/zh/testing-types/test-case-retrieval/) | [English](../../skills/en/testing-types/test-case-retrieval/) | 从可访问的测试资产中查找带来源 ID 和匹配理由的候选用例。 |
| `testcase-writer-plus` | [中文](../../skills/zh/testing-types/testcase-writer-plus/) | [English](../../skills/en/testing-types/testcase-writer-plus/) | 根据需求与分析产物编写结构化用例。 |
| `test-case-reviewer` | [中文](../../skills/zh/testing-types/test-case-reviewer/) | [English](../../skills/en/testing-types/test-case-reviewer/) | 评审测试用例的完整性、清晰度、可维护性和遗漏场景。 |
| `test-case-reviewer-plus` | [中文](../../skills/zh/testing-types/test-case-reviewer-plus/) | [English](../../skills/en/testing-types/test-case-reviewer-plus/) | 对照需求与策略评审用例，输出结构化问题清单。 |
| `decision-table-testing` | [中文](../../skills/zh/testing-types/decision-table-testing/) | [English](../../skills/en/testing-types/decision-table-testing/) | 将条件、规则、动作和结果整理为可审计的规则组合。 |
| `state-transition-testing` | [中文](../../skills/zh/testing-types/state-transition-testing/) | [English](../../skills/en/testing-types/state-transition-testing/) | 从状态、事件、迁移和非法路径设计可追溯测试。 |
| `boundary-value-testing` | [中文](../../skills/zh/testing-types/boundary-value-testing/) | [English](../../skills/en/testing-types/boundary-value-testing/) | 基于边界模型选择最小且高风险的边界测试集。 |
| `equivalence-partitioning` | [中文](../../skills/zh/testing-types/equivalence-partitioning/) | [English](../../skills/en/testing-types/equivalence-partitioning/) | 将输入空间划分为可解释、可覆盖的等价类。 |
| `pairwise-testing` | [中文](../../skills/zh/testing-types/pairwise-testing/) | [English](../../skills/en/testing-types/pairwise-testing/) | 用成对交互覆盖控制多参数组合爆炸。 |
| `combinatorial-testing` | [中文](../../skills/zh/testing-types/combinatorial-testing/) | [English](../../skills/en/testing-types/combinatorial-testing/) | 根据交互强度和风险选择组合覆盖策略。 |
| `model-based-testing` | [中文](../../skills/zh/testing-types/model-based-testing/) | [English](../../skills/en/testing-types/model-based-testing/) | 从状态、流程或行为模型派生可追溯测试。 |
| `property-based-testing` | [中文](../../skills/zh/testing-types/property-based-testing/) | [English](../../skills/en/testing-types/property-based-testing/) | 用不变量、生成策略和收缩规则验证属性。 |
| `metamorphic-testing` | [中文](../../skills/zh/testing-types/metamorphic-testing/) | [English](../../skills/en/testing-types/metamorphic-testing/) | 在缺少可靠预言机时用输入变换和关系断言验证结果。 |
| `test-obligation-extraction` | [中文](../../skills/zh/testing-types/test-obligation-extraction/) | [English](../../skills/en/testing-types/test-obligation-extraction/) | 把需求、验收标准和业务规则拆成可独立判定、可追溯的测试义务。 |
| `test-oracle-design` | [中文](../../skills/zh/testing-types/test-oracle-design/) | [English](../../skills/en/testing-types/test-oracle-design/) | 为测试义务定义独立判定依据、可观察后置条件、反例与盲区。 |
| `fake-test-detection` | [中文](../../skills/zh/testing-types/fake-test-detection/) | [English](../../skills/en/testing-types/fake-test-detection/) | 静态识别空测试、跳过、恒真断言、异常吞噬与只断言 mock 等假绿模式。 |
| `test-oracle-validation` | [中文](../../skills/zh/testing-types/test-oracle-validation/) | [English](../../skills/en/testing-types/test-oracle-validation/) | 验证 Oracle 来自权威依据、能检出目标故障且无误判。 |
| `test-implementation-coupling-review` | [中文](../../skills/zh/testing-types/test-implementation-coupling-review/) | [English](../../skills/en/testing-types/test-implementation-coupling-review/) | 识别测试对内部实现、Mock 与结构的过度耦合。 |
| `test-mock-effectiveness-analysis` | [中文](../../skills/zh/testing-types/test-mock-effectiveness-analysis/) | [English](../../skills/en/testing-types/test-mock-effectiveness-analysis/) | 评估 Mock 保真度、契约漂移与过度 Mock 风险。 |
| `test-data-representativeness-review` | [中文](../../skills/zh/testing-types/test-data-representativeness-review/) | [English](../../skills/en/testing-types/test-data-representativeness-review/) | 评审样本与总体、分层、边界和偏差的代表性。 |
| `test-case-semantic-deduplication` | [中文](../../skills/zh/testing-types/test-case-semantic-deduplication/) | [English](../../skills/en/testing-types/test-case-semantic-deduplication/) | 按语义合并重复用例并保留唯一义务覆盖。 |
| `test-boundary-coverage-review` | [中文](../../skills/zh/testing-types/test-boundary-coverage-review/) | [English](../../skills/en/testing-types/test-boundary-coverage-review/) | 检查上下界、邻点与最大值加一等边界缺口。 |
| `test-negative-path-effectiveness` | [中文](../../skills/zh/testing-types/test-negative-path-effectiveness/) | [English](../../skills/en/testing-types/test-negative-path-effectiveness/) | 评估无效输入、失败、权限与恢复路径的检出能力。 |
| `test-coverage-illusion-analysis` | [中文](../../skills/zh/testing-types/test-coverage-illusion-analysis/) | [English](../../skills/en/testing-types/test-coverage-illusion-analysis/) | 识别弱断言、不可达路径与 Mock 造成的覆盖幻觉。 |

#### 测试执行与分析

| Skill | 中文 | English | 主要用途 |
| --- | --- | --- | --- |
| `functional-testing` | [中文](../../skills/zh/testing-types/functional-testing/) | [English](../../skills/en/testing-types/functional-testing/) | 按业务流程、界面和数据风险设计测试覆盖与验证点。逐步用例交给 test-case-writing。 |
| `api-testing` | [中文](../../skills/zh/testing-types/api-testing/) | [English](../../skills/en/testing-types/api-testing/) | 为 REST、GraphQL 或 gRPC 接口设计 API 测试方案或用例。 |
| `manual-testing` | [中文](../../skills/zh/testing-types/manual-testing/) | [English](../../skills/en/testing-types/manual-testing/) | 使用章程、启发式方法和会话记录规划手动或探索性测试。 |
| `mobile-testing` | [中文](../../skills/zh/testing-types/mobile-testing/) | [English](../../skills/en/testing-types/mobile-testing/) | 覆盖功能、兼容性、性能、网络和安全的 iOS/Android 测试。 |
| `accessibility-testing` | [中文](../../skills/zh/testing-types/accessibility-testing/) | [English](../../skills/en/testing-types/accessibility-testing/) | 按 WCAG、键盘导航和辅助技术场景设计可访问性测试。 |
| `security-testing` | [中文](../../skills/zh/testing-types/security-testing/) | [English](../../skills/en/testing-types/security-testing/) | 围绕 OWASP 风险、漏洞扫描和渗透场景设计安全测试。 |
| `test-execution-evidence-collection` | [中文](../../skills/zh/testing-types/test-execution-evidence-collection/) | [English](../../skills/en/testing-types/test-execution-evidence-collection/) | 定义命令、退出码、产物哈希与运行身份的采集清单。 |
| `test-result-provenance-review` | [中文](../../skills/zh/testing-types/test-result-provenance-review/) | [English](../../skills/en/testing-types/test-result-provenance-review/) | 核验产物是否属于被主张的 commit、run、环境与时间。 |
| `test-evidence-integrity-review` | [中文](../../skills/zh/testing-types/test-evidence-integrity-review/) | [English](../../skills/en/testing-types/test-evidence-integrity-review/) | 核验主张背后的证据链是否完整、一致、未被篡改。 |
| `ai-test-failure-triage` | [中文](../../skills/zh/testing-types/ai-test-failure-triage/) | [English](../../skills/en/testing-types/ai-test-failure-triage/) | 在修复前把失败归因到产品、测试、环境、数据或偶发。 |
| `ai-test-repair` | [中文](../../skills/zh/testing-types/ai-test-repair/) | [English](../../skills/en/testing-types/ai-test-repair/) | 为测试侧失败提出最小、保持 Oracle 的修复建议。 |
| `test-repair-validation` | [中文](../../skills/zh/testing-types/test-repair-validation/) | [English](../../skills/en/testing-types/test-repair-validation/) | 独立核验修复是否解决根因、未削弱测试。 |
| `self-healing-test-review` | [中文](../../skills/zh/testing-types/self-healing-test-review/) | [English](../../skills/en/testing-types/self-healing-test-review/) | 评审自动修复是否掩盖产品缺陷或扩大范围。 |
| `contract-drift-analysis` | [中文](../../skills/zh/testing-types/contract-drift-analysis/) | [English](../../skills/en/testing-types/contract-drift-analysis/) | 检测生产者/消费者 schema 与版本漂移及兼容性。 |
| `business-workflow-testing` | [中文](../../skills/zh/testing-types/business-workflow-testing/) | [English](../../skills/en/testing-types/business-workflow-testing/) | 覆盖端到端业务路径、角色、状态、审批与异常。 |
| `cross-system-e2e-testing` | [中文](../../skills/zh/testing-types/cross-system-e2e-testing/) | [English](../../skills/en/testing-types/cross-system-e2e-testing/) | 覆盖多系统契约、身份、数据交接、时序与补偿。 |
| `distributed-transaction-testing` | [中文](../../skills/zh/testing-types/distributed-transaction-testing/) | [English](../../skills/en/testing-types/distributed-transaction-testing/) | 覆盖 saga/2PC/outbox、重试、幂等与补偿失败。 |
| `business-state-consistency-testing` | [中文](../../skills/zh/testing-types/business-state-consistency-testing/) | [English](../../skills/en/testing-types/business-state-consistency-testing/) | 验证状态机、不变量、并发迁移与对账。 |

#### 发布、缺陷与报告

| Skill | 中文 | English | 主要用途 |
| --- | --- | --- | --- |
| `bug-reporting` | [中文](../../skills/zh/testing-types/bug-reporting/) | [English](../../skills/en/testing-types/bug-reporting/) | 编写包含复现步骤、环境信息和证据的清晰缺陷报告。 |
| `test-reporting` | [中文](../../skills/zh/testing-types/test-reporting/) | [English](../../skills/en/testing-types/test-reporting/) | 汇总测试状态与风险。AI 评测结论需附模型、Prompt、数据集、judge、run、采样、token 成本及执行状态。 |
| `test-report-review` | [中文](../../skills/zh/testing-types/test-report-review/) | [English](../../skills/en/testing-types/test-report-review/) | 核对测试与 AI 评测的来源版本、run ID 和原始证据，发现冲突后保留 Human 待决建议。 |

### Engineering QA Skills — 质量工程能力

#### 需求与质量左移

| Skill | 中文 | English | 主要用途 |
| --- | --- | --- | --- |
| `acceptance-criteria-review` | [中文](../../skills/zh/testing-types/acceptance-criteria-review/) | [English](../../skills/en/testing-types/acceptance-criteria-review/) | 评审验收标准的可验证性与缺口 |
| `requirement-gap-analysis` | [中文](../../skills/zh/testing-types/requirement-gap-analysis/) | [English](../../skills/en/testing-types/requirement-gap-analysis/) | 识别需求信息缺口、冲突与影响 |
| `quality-risk-analysis` | [中文](../../skills/zh/testing-types/quality-risk-analysis/) | [English](../../skills/en/testing-types/quality-risk-analysis/) | 基于证据识别并排序质量风险 |
| `testability-analysis` | [中文](../../skills/zh/testing-types/testability-analysis/) | [English](../../skills/en/testing-types/testability-analysis/) | 评估需求或设计的可测试性与阻碍 |
| `requirement-quality-review` | [中文](../../skills/zh/testing-types/requirement-quality-review/) | [English](../../skills/en/testing-types/requirement-quality-review/) | 在测试设计前，从完整性、清晰度、可验证性、可行性、范围和证据质量评审需求 |
| `requirement-ambiguity-analysis` | [中文](../../skills/zh/testing-types/requirement-ambiguity-analysis/) | [English](../../skills/en/testing-types/requirement-ambiguity-analysis/) | 识别角色、对象、条件、数量、时间、状态和验收语句中的歧义 |
| `requirement-consistency-analysis` | [中文](../../skills/zh/testing-types/requirement-consistency-analysis/) | [English](../../skills/en/testing-types/requirement-consistency-analysis/) | 比较跨来源术语、标识、格式、状态、规则和行为的一致性 |
| `requirement-conflict-detection` | [中文](../../skills/zh/testing-types/requirement-conflict-detection/) | [English](../../skills/en/testing-types/requirement-conflict-detection/) | 识别同一适用范围内互斥的需求规则并保留 Human 决策边界 |
| `requirement-traceability-analysis` | [中文](../../skills/zh/testing-types/requirement-traceability-analysis/) | [English](../../skills/en/testing-types/requirement-traceability-analysis/) | 建立需求与验收、设计、代码、测试、缺陷和证据的双向追踪 |
| `business-rule-extraction` | [中文](../../skills/zh/testing-types/business-rule-extraction/) | [English](../../skills/en/testing-types/business-rule-extraction/) | 从需求、政策和流程材料中提取有来源、有范围、有例外的业务规则 |
| `technical-design-quality-review` | [中文](../../skills/zh/testing-types/technical-design-quality-review/) | [English](../../skills/en/testing-types/technical-design-quality-review/) | 从边界、失败、数据、安全、性能和可运维性评审技术设计 |
| `api-design-quality-review` | [中文](../../skills/zh/testing-types/api-design-quality-review/) | [English](../../skills/en/testing-types/api-design-quality-review/) | 评审 API 契约、错误、认证、幂等、分页、版本和消费者影响 |
| `database-design-quality-review` | [中文](../../skills/zh/testing-types/database-design-quality-review/) | [English](../../skills/en/testing-types/database-design-quality-review/) | 评审模型、约束、索引、生命周期、并发、迁移和恢复设计 |
| `observability-design-review` | [中文](../../skills/zh/testing-types/observability-design-review/) | [English](../../skills/en/testing-types/observability-design-review/) | 评审信号、维度、语义、告警、隐私、基数、采样和保留策略 |
| `error-handling-design-review` | [中文](../../skills/zh/testing-types/error-handling-design-review/) | [English](../../skills/en/testing-types/error-handling-design-review/) | 评审失败模式、重试、降级、传播、一致性和遥测设计 |
| `test-scope-analysis` | [中文](../../skills/zh/testing-types/test-scope-analysis/) | [English](../../skills/en/testing-types/test-scope-analysis/) | 基于目标、风险、依赖和证据明确测试纳入、排除与深度 |
| `test-gap-analysis` | [中文](../../skills/zh/testing-types/test-gap-analysis/) | [English](../../skills/en/testing-types/test-gap-analysis/) | 从需求、风险、变更、缺陷和测试证据中发现未被充分保护的测试义务 |
| `risk-based-testing` | [中文](../../skills/zh/testing-types/risk-based-testing/) | [English](../../skills/en/testing-types/risk-based-testing/) | 将风险证据转换为测试优先级、方法、深度和范围取舍 |
| `edge-case-discovery` | [中文](../../skills/zh/testing-types/edge-case-discovery/) | [English](../../skills/en/testing-types/edge-case-discovery/) | 从需求、状态、时间、资源和平台证据中发现边界候选 |
| `negative-scenario-discovery` | [中文](../../skills/zh/testing-types/negative-scenario-discovery/) | [English](../../skills/en/testing-types/negative-scenario-discovery/) | 从产品证据中发现非法、拒绝、失败、降级和恢复候选 |

> v1.1 后续卡片中的 `business-rule-consistency-review`、`architecture-testability-review` 和 `test-coverage-analysis` 登记为现有物理 Skill 的增强模式，不创建重复目录；详见[能力匹配登记表](../SKILL_MATCHING_REGISTER.md)。

#### Reliability and Security — 可靠性与安全

| Skill | 中文 | English | 主要用途 |
| --- | --- | --- | --- |
| `reliability-testing` | [中文](../../skills/zh/testing-types/reliability-testing/) | [English](../../skills/en/testing-types/reliability-testing/) | 围绕可靠性目标、故障模式和证据准备形成分析候选。 |
| `resilience-testing` | [中文](../../skills/zh/testing-types/resilience-testing/) | [English](../../skills/en/testing-types/resilience-testing/) | 分析降级、韧性和有限恢复证据。 |
| `chaos-testing` | [中文](../../skills/zh/testing-types/chaos-testing/) | [English](../../skills/en/testing-types/chaos-testing/) | 设计受控故障注入假设和安全边界。 |
| `failover-testing` | [中文](../../skills/zh/testing-types/failover-testing/) | [English](../../skills/en/testing-types/failover-testing/) | 识别主备切换路径、触发条件和恢复证据。 |
| `recovery-testing` | [中文](../../skills/zh/testing-types/recovery-testing/) | [English](../../skills/en/testing-types/recovery-testing/) | 定义恢复目标、证据缺口和验证准备。 |
| `retry-testing` | [中文](../../skills/zh/testing-types/retry-testing/) | [English](../../skills/en/testing-types/retry-testing/) | 分析重试安全、幂等、退避和耗尽行为。 |
| `timeout-testing` | [中文](../../skills/zh/testing-types/timeout-testing/) | [English](../../skills/en/testing-types/timeout-testing/) | 分析超时预算、取消和下游边界。 |
| `circuit-breaker-testing` | [中文](../../skills/zh/testing-types/circuit-breaker-testing/) | [English](../../skills/en/testing-types/circuit-breaker-testing/) | 分析熔断器状态、降级和恢复证据。 |
| `dependency-failure-testing` | [中文](../../skills/zh/testing-types/dependency-failure-testing/) | [English](../../skills/en/testing-types/dependency-failure-testing/) | 分类依赖故障并审查隔离与兜底证据。 |
| `disaster-recovery-testing` | [中文](../../skills/zh/testing-types/disaster-recovery-testing/) | [English](../../skills/en/testing-types/disaster-recovery-testing/) | 记录灾备目标、Runbook 和恢复验证准备。 |
| `authentication-testing` | [中文](../../skills/zh/testing-types/authentication-testing/) | [English](../../skills/en/testing-types/authentication-testing/) | 审查身份凭证、生命周期和认证失败证据。 |
| `authorization-testing` | [中文](../../skills/zh/testing-types/authorization-testing/) | [English](../../skills/en/testing-types/authorization-testing/) | 审查主体、资源、动作和权限边界决策。 |
| `session-security-testing` | [中文](../../skills/zh/testing-types/session-security-testing/) | [English](../../skills/en/testing-types/session-security-testing/) | 审查会话生命周期、固定、过期和撤销风险。 |
| `api-security-testing` | [中文](../../skills/zh/testing-types/api-security-testing/) | [English](../../skills/en/testing-types/api-security-testing/) | 审查 API 攻击面和安全契约边界。 |
| `security-requirement-review` | [中文](../../skills/zh/testing-types/security-requirement-review/) | [English](../../skills/en/testing-types/security-requirement-review/) | 审查安全需求的可追踪性和可测试性。 |
| `threat-modeling` | [中文](../../skills/zh/testing-types/threat-modeling/) | [English](../../skills/en/testing-types/threat-modeling/) | 建立资产、信任边界、威胁和缓解模型。 |
| `secrets-exposure-review` | [中文](../../skills/zh/testing-types/secrets-exposure-review/) | [English](../../skills/en/testing-types/secrets-exposure-review/) | 审查敏感信息位置、生命周期和暴露证据。 |

#### 质量工程与效能

| Skill | 中文 | English | 主要用途 |
| --- | --- | --- | --- |
| `quality-gate-design` | [中文](../../skills/zh/testing-types/quality-gate-design/) | [English](../../skills/en/testing-types/quality-gate-design/) | 定义有证据的通过、阻塞、升级和例外规则 |
| `quality-metrics-design` | [中文](../../skills/zh/testing-types/quality-metrics-design/) | [English](../../skills/en/testing-types/quality-metrics-design/) | 定义指标、分子分母、数据源、时效和解释边界 |
| `quality-dashboard-design` | [中文](../../skills/zh/testing-types/quality-dashboard-design/) | [English](../../skills/en/testing-types/quality-dashboard-design/) | 设计决策问题、面板、钻取、刷新和告警语义 |
| `quality-debt-analysis` | [中文](../../skills/zh/testing-types/quality-debt-analysis/) | [English](../../skills/en/testing-types/quality-debt-analysis/) | 盘点质量债务来源、影响、年龄、所有人和偿还权衡 |
| `quality-maturity-assessment` | [中文](../../skills/zh/testing-types/quality-maturity-assessment/) | [English](../../skills/en/testing-types/quality-maturity-assessment/) | 用证据锚点评估质量实践成熟度和改进缺口 |
| `test-effectiveness-analysis` | [中文](../../skills/zh/testing-types/test-effectiveness-analysis/) | [English](../../skills/en/testing-types/test-effectiveness-analysis/) | 分析测试信号、风险覆盖、漏检限制和验证计划 |
| `evaluation-strategy-design` | [中文](../../skills/zh/testing-types/evaluation-strategy-design/) | [English](../../skills/en/testing-types/evaluation-strategy-design/) | 按风险分层选择确定性断言、模型评测与人工复核，明确停止条件。 |
| `evaluation-dataset-design` | [中文](../../skills/zh/testing-types/evaluation-dataset-design/) | [English](../../skills/en/testing-types/evaluation-dataset-design/) | 定义采样框、分层配额、开发/留出划分与数据卡。 |
| `golden-dataset-construction` | [中文](../../skills/zh/testing-types/golden-dataset-construction/) | [English](../../skills/en/testing-types/golden-dataset-construction/) | 双人标注、仲裁并冻结答案与来源。 |
| `evaluation-rubric-design` | [中文](../../skills/zh/testing-types/evaluation-rubric-design/) | [English](../../skills/en/testing-types/evaluation-rubric-design/) | 定义互斥等级、可观察锚点、硬失败与弃权。 |
| `evaluation-metric-design` | [中文](../../skills/zh/testing-types/evaluation-metric-design/) | [English](../../skills/en/testing-types/evaluation-metric-design/) | 定义分子分母、方向、聚合与缺失处理。 |
| `evaluation-dataset-quality-review` | [中文](../../skills/zh/testing-types/evaluation-dataset-quality-review/) | [English](../../skills/en/testing-types/evaluation-dataset-quality-review/) | 检查重复、泄漏、标签、敏感性与来源。 |
| `evaluation-coverage-analysis` | [中文](../../skills/zh/testing-types/evaluation-coverage-analysis/) | [English](../../skills/en/testing-types/evaluation-coverage-analysis/) | 计算义务覆盖、缺口、未知与分层风险。 |
| `production-trace-to-eval` | [中文](../../skills/zh/testing-types/production-trace-to-eval/) | [English](../../skills/en/testing-types/production-trace-to-eval/) | 脱敏提取生产轨迹并重建可复现评测场景。 |
| `llm-judge-design` | [中文](../../skills/zh/testing-types/llm-judge-design/) | [English](../../skills/en/testing-types/llm-judge-design/) | 设计隔离输入、结构化评分、依据引用与弃权。 |
| `llm-judge-calibration` | [中文](../../skills/zh/testing-types/llm-judge-calibration/) | [English](../../skills/en/testing-types/llm-judge-calibration/) | 用独立校准集计算混淆矩阵、分层误差与弃权率。 |
| `llm-judge-bias-analysis` | [中文](../../skills/zh/testing-types/llm-judge-bias-analysis/) | [English](../../skills/en/testing-types/llm-judge-bias-analysis/) | 用受控成对样本检测位置、长度、自我偏好等偏差。 |
| `llm-judge-reliability-evaluation` | [中文](../../skills/zh/testing-types/llm-judge-reliability-evaluation/) | [English](../../skills/en/testing-types/llm-judge-reliability-evaluation/) | 评估重复运行一致性、方差、失败与弃权稳定性。 |
| `evaluation-harness-design` | [中文](../../skills/zh/testing-types/evaluation-harness-design/) | [English](../../skills/en/testing-types/evaluation-harness-design/) | 设计 runner、隔离重置、超时、日志与错误分类。 |
| `evaluation-baseline-management` | [中文](../../skills/zh/testing-types/evaluation-baseline-management/) | [English](../../skills/en/testing-types/evaluation-baseline-management/) | 冻结经批准的基线 manifest、指标、结果与审批。 |
| `automation-roi-analysis` | [中文](../../skills/zh/testing-types/automation-roi-analysis/) | [English](../../skills/en/testing-types/automation-roi-analysis/) | 比较自动化建设、运行、维护成本与收益假设 |
| `testing-bottleneck-analysis` | [中文](../../skills/zh/testing-types/testing-bottleneck-analysis/) | [English](../../skills/en/testing-types/testing-bottleneck-analysis/) | 定位测试等待、依赖、容量、交接和约束证据 |
| `quality-friction-analysis` | [中文](../../skills/zh/testing-types/quality-friction-analysis/) | [English](../../skills/en/testing-types/quality-friction-analysis/) | 分析交付各环节阻力、有效质量控制、AI 验证成本与改进成效 |
| `regression-optimization` | [中文](../../skills/zh/testing-types/regression-optimization/) | [English](../../skills/en/testing-types/regression-optimization/) | 在风险、反馈时间、并行、缓存和维护之间优化回归范围 |
| `ci-test-optimization` | [中文](../../skills/zh/testing-types/ci-test-optimization/) | [English](../../skills/en/testing-types/ci-test-optimization/) | 优化 CI 阶段、反馈、波动、资源、缓存和分片 |
| `test-runtime-optimization` | [中文](../../skills/zh/testing-types/test-runtime-optimization/) | [English](../../skills/en/testing-types/test-runtime-optimization/) | 基于剖析和基线优化慢测试、初始化、清理、并行和隔离 |
| `test-maintenance-cost-analysis` | [中文](../../skills/zh/testing-types/test-maintenance-cost-analysis/) | [English](../../skills/en/testing-types/test-maintenance-cost-analysis/) | 分析变更频率、修复工时、波动成本、所有权和可维护性 |
| `quality-productivity-metrics` | [中文](../../skills/zh/testing-types/quality-productivity-metrics/) | [English](../../skills/en/testing-types/quality-productivity-metrics/) | 定义质量与交付生产力指标并保留归因和操纵边界 |
| `evaluation-regression-analysis` | [中文](../../skills/zh/testing-types/evaluation-regression-analysis/) | [English](../../skills/en/testing-types/evaluation-regression-analysis/) | 对比基线识别指标与分层回归，区分噪声和发布影响。 |
| `evaluation-failure-taxonomy` | [中文](../../skills/zh/testing-types/evaluation-failure-taxonomy/) | [English](../../skills/en/testing-types/evaluation-failure-taxonomy/) | 用固定分类法归类失败、计数、定级并保留未分类项。 |
| `evaluation-result-variance-analysis` | [中文](../../skills/zh/testing-types/evaluation-result-variance-analysis/) | [English](../../skills/en/testing-types/evaluation-result-variance-analysis/) | 重复运行、分布、置信区间与不稳定样本分析。 |
| `cross-model-evaluation` | [中文](../../skills/zh/testing-types/cross-model-evaluation/) | [English](../../skills/en/testing-types/cross-model-evaluation/) | 在固定条件下比较模型质量、成本、延迟与公平性。 |
| `evaluation-gate-design` | [中文](../../skills/zh/testing-types/evaluation-gate-design/) | [English](../../skills/en/testing-types/evaluation-gate-design/) | 设计阻断/建议阈值、豁免、证据要求和人工审批。 |
| `evaluation-reproducibility-review` | [中文](../../skills/zh/testing-types/evaluation-reproducibility-review/) | [English](../../skills/en/testing-types/evaluation-reproducibility-review/) | 核验 manifest、版本、环境、种子与独立重跑证据。 |
| `test-evidence-traceability` | [中文](../../skills/zh/testing-types/test-evidence-traceability/) | [English](../../skills/en/testing-types/test-evidence-traceability/) | 建立声明→测试→运行→产物→来源的可追踪映射。 |
| `quality-evidence-integrity-review` | [中文](../../skills/zh/testing-types/quality-evidence-integrity-review/) | [English](../../skills/en/testing-types/quality-evidence-integrity-review/) | 评审聚合质量证据的来源、篡改、完整性与授权。 |
| `evaluation-dataset-contamination-detection` | [中文](../../skills/zh/testing-types/evaluation-dataset-contamination-detection/) | [English](../../skills/en/testing-types/evaluation-dataset-contamination-detection/) | 检测训练/评测泄漏、基准重叠与近重复。 |
| `evaluation-dataset-versioning` | [中文](../../skills/zh/testing-types/evaluation-dataset-versioning/) | [English](../../skills/en/testing-types/evaluation-dataset-versioning/) | 冻结不可变版本、哈希、划分、变更日志与访问。 |
| `synthetic-evaluation-data-generation` | [中文](../../skills/zh/testing-types/synthetic-evaluation-data-generation/) | [English](../../skills/en/testing-types/synthetic-evaluation-data-generation/) | 生成有代表性、隐私安全、可复现的合成评估数据。 |
| `evaluation-edge-case-discovery` | [中文](../../skills/zh/testing-types/evaluation-edge-case-discovery/) | [English](../../skills/en/testing-types/evaluation-edge-case-discovery/) | 发现边界、稀有与歧义用例并评估风险。 |
| `human-judge-agreement-analysis` | [中文](../../skills/zh/testing-types/human-judge-agreement-analysis/) | [English](../../skills/en/testing-types/human-judge-agreement-analysis/) | 分析人工评分一致性、仲裁与分歧影响。 |
| `multi-judge-evaluation` | [中文](../../skills/zh/testing-types/multi-judge-evaluation/) | [English](../../skills/en/testing-types/multi-judge-evaluation/) | 设计多 Judge 面板、聚合、分歧与升级。 |
| `pairwise-response-evaluation` | [中文](../../skills/zh/testing-types/pairwise-response-evaluation/) | [English](../../skills/en/testing-types/pairwise-response-evaluation/) | 控制顺序/平局/标准后比较成对响应并给出证据。 |
| `evaluation-disagreement-analysis` | [中文](../../skills/zh/testing-types/evaluation-disagreement-analysis/) | [English](../../skills/en/testing-types/evaluation-disagreement-analysis/) | 分析评分者/Judge 分歧、分层、仲裁与影响。 |
| `evaluation-statistical-analysis` | [中文](../../skills/zh/testing-types/evaluation-statistical-analysis/) | [English](../../skills/en/testing-types/evaluation-statistical-analysis/) | 使用置信区间、显著性、效应量与假设检查评估结论。 |
| `cross-provider-evaluation` | [中文](../../skills/zh/testing-types/cross-provider-evaluation/) | [English](../../skills/en/testing-types/cross-provider-evaluation/) | 在固定配置下比较不同 Provider 的质量、成本与延迟。 |
| `evaluation-cost-optimization` | [中文](../../skills/zh/testing-types/evaluation-cost-optimization/) | [English](../../skills/en/testing-types/evaluation-cost-optimization/) | 在覆盖与预算约束下优化抽样、缓存与 Judge 成本。 |
| `evaluation-replay-validation` | [中文](../../skills/zh/testing-types/evaluation-replay-validation/) | [English](../../skills/en/testing-types/evaluation-replay-validation/) | 用录制输入输出验证回放确定性、环境与漂移。 |

#### 开发与持续集成

| Skill | 中文 | English | 主要用途 |
| --- | --- | --- | --- |
| `code-review` | [中文](../../skills/zh/testing-types/code-review/) | [English](../../skills/en/testing-types/code-review/) | 对 PR 或 Diff 进行风险驱动的代码审查，输出 P0/P1/P2 问题与可执行修复建议。 |
| `ai-generated-code-review` | [中文](../../skills/zh/testing-types/ai-generated-code-review/) | [English](../../skills/en/testing-types/ai-generated-code-review/) | 评审 Agent 编写的生产代码、依赖真实性、测试与 CI 完整性及来源证据。 |
| `change-impact-analysis` | [中文](../../skills/zh/testing-types/change-impact-analysis/) | [English](../../skills/en/testing-types/change-impact-analysis/) | 分析变更的质量影响范围与风险 |
| `pr-test-impact-analysis` | [中文](../../skills/zh/testing-types/pr-test-impact-analysis/) | [English](../../skills/en/testing-types/pr-test-impact-analysis/) | 从 PR 或 Diff 分析测试影响，并把逐用例预测与实际运行证据分开。 |
| `api-contract-testing` | [中文](../../skills/zh/testing-types/api-contract-testing/) | [English](../../skills/en/testing-types/api-contract-testing/) | 验证 API 契约兼容性与变更风险 |
| `automation-testing` | [中文](../../skills/zh/testing-types/automation-testing/) | [English](../../skills/en/testing-types/automation-testing/) | 使用 POM、数据驱动或 BDD 等模式设计自动化测试方案。 |
| `api-schema-validation` | [中文](../../skills/zh/testing-types/api-schema-validation/) | [English](../../skills/en/testing-types/api-schema-validation/) | 将 API Schema 与请求、响应和版本证据进行可追溯比对。 |
| `api-negative-testing` | [中文](../../skills/zh/testing-types/api-negative-testing/) | [English](../../skills/en/testing-types/api-negative-testing/) | 从契约和错误证据设计非法输入、拒绝与降级候选。 |
| `api-idempotency-testing` | [中文](../../skills/zh/testing-types/api-idempotency-testing/) | [English](../../skills/en/testing-types/api-idempotency-testing/) | 围绕重复请求、重试、幂等键和副作用设计验证候选。 |
| `api-pagination-testing` | [中文](../../skills/zh/testing-types/api-pagination-testing/) | [English](../../skills/en/testing-types/api-pagination-testing/) | 根据分页、排序和数据集证据识别边界、连续性和一致性风险。 |
| `api-rate-limit-testing` | [中文](../../skills/zh/testing-types/api-rate-limit-testing/) | [English](../../skills/en/testing-types/api-rate-limit-testing/) | 根据配额、窗口、突发和恢复证据设计限流候选。 |
| `api-version-compatibility-testing` | [中文](../../skills/zh/testing-types/api-version-compatibility-testing/) | [English](../../skills/en/testing-types/api-version-compatibility-testing/) | 从版本契约、旧客户端和弃用证据评估兼容性风险。 |
| `api-error-contract-testing` | [中文](../../skills/zh/testing-types/api-error-contract-testing/) | [English](../../skills/en/testing-types/api-error-contract-testing/) | 评审错误状态码、错误码、字段结构和脱敏行为的一致性。 |
| `ai-code-change-verification` | [中文](../../skills/zh/testing-types/ai-code-change-verification/) | [English](../../skills/en/testing-types/ai-code-change-verification/) | 核验变更意图、diff 范围、测试真实性与隐藏回归。 |
| `agent-generated-pr-validation` | [中文](../../skills/zh/testing-types/agent-generated-pr-validation/) | [English](../../skills/en/testing-types/agent-generated-pr-validation/) | 核验生成 PR 的描述、diff、关联 issue、测试与范围。 |
| `ai-bugfix-verification` | [中文](../../skills/zh/testing-types/ai-bugfix-verification/) | [English](../../skills/en/testing-types/ai-bugfix-verification/) | 核验修复前失败、修复后通过、回归与根因。 |
| `ai-generated-code-verification` | [中文](../../skills/zh/testing-types/ai-generated-code-verification/) | [English](../../skills/en/testing-types/ai-generated-code-verification/) | 验证生成代码的来源、许可、安全、测试与范围。 |

#### 测试数据与自动化实现

| Skill | 中文 | English | 主要用途 |
| --- | --- | --- | --- |
| `test-data-requirement-analysis` | [中文](../../skills/zh/testing-types/test-data-requirement-analysis/) | [English](../../skills/en/testing-types/test-data-requirement-analysis/) | 在测试设计或数据生成前分析实体、关系、隐私、生命周期、初始化、清理和阻塞项 |
| `test-data-generation` | [中文](../../skills/zh/testing-types/test-data-generation/) | [English](../../skills/en/testing-types/test-data-generation/) | 设计安全且具代表性的测试数据 |
| `api-test-bruno` | [中文](../../skills/zh/testing-types/api-test-bruno/) | [English](../../skills/en/testing-types/api-test-bruno/) | 解析多格式 API 定义，生成可执行回归的 Bruno 集合。 |
| `api-test-postman` | [中文](../../skills/zh/testing-types/api-test-postman/) | [English](../../skills/en/testing-types/api-test-postman/) | 设计 Postman 集合、环境、脚本和可用 Newman 执行的 API 回归方案。 |
| `api-test-pytest` | [中文](../../skills/zh/testing-types/api-test-pytest/) | [English](../../skills/en/testing-types/api-test-pytest/) | 解析多格式 API 定义并生成 Pytest 接口自动化方案。 |
| `api-test-restassure` | [中文](../../skills/zh/testing-types/api-test-restassure/) | [English](../../skills/en/testing-types/api-test-restassure/) | 解析多格式 API 定义并生成 Rest Assured Java 测试类。 |
| `api-test-supertest` | [中文](../../skills/zh/testing-types/api-test-supertest/) | [English](../../skills/en/testing-types/api-test-supertest/) | 解析多格式 API 定义并生成可执行的 Supertest 脚本。 |
| `ui-test-selenium` | [中文](../../skills/zh/testing-types/ui-test-selenium/) | [English](../../skills/en/testing-types/ui-test-selenium/) | 设计 Selenium WebDriver UI 自动化方案，覆盖稳定定位、等待、Page Object、Grid 和 CI 执行。 |
| `ui-test-playwright` | [中文](../../skills/zh/testing-types/ui-test-playwright/) | [English](../../skills/en/testing-types/ui-test-playwright/) | 设计 Playwright Test 套件，覆盖 fixtures、projects、trace、截图、API+UI 组合和 CI 报告。 |
| `ui-test-testcafe` | [中文](../../skills/zh/testing-types/ui-test-testcafe/) | [English](../../skills/en/testing-types/ui-test-testcafe/) | 设计 TestCafe UI 自动化方案，覆盖 fixture、selector、role、浏览器矩阵和报告。 |
| `ui-test-cypress` | [中文](../../skills/zh/testing-types/ui-test-cypress/) | [English](../../skills/en/testing-types/ui-test-cypress/) | 设计 Cypress e2e 与组件测试方案，覆盖 commands、fixtures、网络桩和 CI 报告。 |
| `ui-test-puppeteer` | [中文](../../skills/zh/testing-types/ui-test-puppeteer/) | [English](../../skills/en/testing-types/ui-test-puppeteer/) | 设计 Puppeteer 自动化方案，覆盖 Chromium 检查、截图、PDF、网络拦截和 CDP 场景。 |
| `ui-test-webdriverio` | [中文](../../skills/zh/testing-types/ui-test-webdriverio/) | [English](../../skills/en/testing-types/ui-test-webdriverio/) | 设计 WebdriverIO 套件，覆盖配置、services、runner、Page Object、capabilities 和 reporters。 |
| `ui-test-strategy` | [中文](../../skills/zh/testing-types/ui-test-strategy/) | [English](../../skills/en/testing-types/ui-test-strategy/) | 从用户旅程、界面状态、平台差异和风险证据形成 UI 测试策略。 |
| `ui-test-selector-review` | [中文](../../skills/zh/testing-types/ui-test-selector-review/) | [English](../../skills/en/testing-types/ui-test-selector-review/) | 基于 DOM、组件语义和测试代码评审选择器稳定性与可维护性。 |
| `ui-test-wait-strategy-review` | [中文](../../skills/zh/testing-types/ui-test-wait-strategy-review/) | [English](../../skills/en/testing-types/ui-test-wait-strategy-review/) | 从异步状态和可观察条件评审等待、轮询与超时策略。 |
| `visual-regression-testing` | [中文](../../skills/zh/testing-types/visual-regression-testing/) | [English](../../skills/en/testing-types/visual-regression-testing/) | 围绕基线、视口、字体、数据和差异阈值设计视觉回归候选。 |
| `cross-browser-testing` | [中文](../../skills/zh/testing-types/cross-browser-testing/) | [English](../../skills/en/testing-types/cross-browser-testing/) | 根据用户分布、引擎、版本、设备和缺陷证据选择兼容性覆盖。 |
| `data-pipeline-testing` | [中文](../../skills/zh/testing-types/data-pipeline-testing/) | [English](../../skills/en/testing-types/data-pipeline-testing/) | 覆盖来源、转换、schema、迟到数据、幂等与血缘。 |
| `data-reconciliation-testing` | [中文](../../skills/zh/testing-types/data-reconciliation-testing/) | [English](../../skills/en/testing-types/data-reconciliation-testing/) | 核对源/目标计数、金额、键、重复与容差。 |
| `data-migration-validation` | [中文](../../skills/zh/testing-types/data-migration-validation/) | [English](../../skills/en/testing-types/data-migration-validation/) | 验证映射、完整性、转换、回滚与切换。 |
| `data-quality-rule-design` | [中文](../../skills/zh/testing-types/data-quality-rule-design/) | [English](../../skills/en/testing-types/data-quality-rule-design/) | 设计完整性、唯一性、有效性、及时性与一致性规则。 |
| `cdc-consistency-testing` | [中文](../../skills/zh/testing-types/cdc-consistency-testing/) | [English](../../skills/en/testing-types/cdc-consistency-testing/) | 测试变更捕获、顺序、重复、schema 演进与删除。 |
| `test-environment-readiness-review` | [中文](../../skills/zh/testing-types/test-environment-readiness-review/) | [English](../../skills/en/testing-types/test-environment-readiness-review/) | 评审配置、版本、数据、访问、监控与重置的环境就绪度。 |

#### 测试执行与回归智能

| Skill | 中文 | English | 主要用途 |
| --- | --- | --- | --- |
| `flaky-test-analysis` | [中文](../../skills/zh/testing-types/flaky-test-analysis/) | [English](../../skills/en/testing-types/flaky-test-analysis/) | 从运行证据分析间歇性测试失败 |
| `regression-scope-analysis` | [中文](../../skills/zh/testing-types/regression-scope-analysis/) | [English](../../skills/en/testing-types/regression-scope-analysis/) | 按风险定义回归范围和排除依据 |
| `regression-test-selection` | [中文](../../skills/zh/testing-types/regression-test-selection/) | [English](../../skills/en/testing-types/regression-test-selection/) | 从测试资产选择最小风险覆盖回归集 |
| `ai-assisted-testing` | [中文](../../skills/zh/testing-types/ai-assisted-testing/) | [English](../../skills/en/testing-types/ai-assisted-testing/) | 用 AI 起草和分析 QA 产物，并记录人工复核、来源链、执行证据与全流程成本。 |
| `ai-generated-test-review` | [中文](../../skills/zh/testing-types/ai-generated-test-review/) | [English](../../skills/en/testing-types/ai-generated-test-review/) | 审查 AI 生成测试是否具备真实回归保护，识别伪测试、弱断言和缺失业务结果。 |
| `test-code-review` | [中文](../../skills/zh/testing-types/test-code-review/) | [English](../../skills/en/testing-types/test-code-review/) | 基于测试代码和运行证据识别断言、隔离、夹具、确定性和维护风险。 |
| `mutation-testing-analysis` | [中文](../../skills/zh/testing-types/mutation-testing-analysis/) | [English](../../skills/en/testing-types/mutation-testing-analysis/) | 根据变异算子和存活结果分析测试敏感性，不虚构质量分数。 |
| `mock-quality-review` | [中文](../../skills/zh/testing-types/mock-quality-review/) | [English](../../skills/en/testing-types/mock-quality-review/) | 评审 mock 的契约一致性、逼真度、过度模拟和漂移风险。 |
| `test-suite-health-analysis` | [中文](../../skills/zh/testing-types/test-suite-health-analysis/) | [English](../../skills/en/testing-types/test-suite-health-analysis/) | 基于耗时、波动、重复、隔离和维护证据评估测试套件健康度。 |

#### 性能工程与容量决策

| Skill | 中文 | English | 主要用途 |
| --- | --- | --- | --- |
| `performance-testing` | [中文](../../skills/zh/testing-types/performance-testing/) | [English](../../skills/en/testing-types/performance-testing/) | 面向负载、压力、突发、耐久或容量目标设计性能测试。 |
| `performance-test-k6` | [中文](../../skills/zh/testing-types/performance-test-k6/) | [English](../../skills/en/testing-types/performance-test-k6/) | 设计 k6 负载、压力、突增与耐久测试，准备脚本和运行入口。 |
| `performance-test-gatling` | [中文](../../skills/zh/testing-types/performance-test-gatling/) | [English](../../skills/en/testing-types/performance-test-gatling/) | 设计 Gatling 性能测试范围、模拟场景和执行入口。 |
| `performance-test-jmeter` | [中文](../../skills/zh/testing-types/performance-test-jmeter/) | [English](../../skills/en/testing-types/performance-test-jmeter/) | 设计 JMeter 测试计划，覆盖 Thread Group、Sampler、数据集、断言、Timer、CLI 执行和 HTML 报告。 |
| `performance-workload-modeling` | [中文](../../skills/zh/testing-types/performance-workload-modeling/) | [English](../../skills/en/testing-types/performance-workload-modeling/) | 建立基于证据的性能负载模型 |
| `performance-result-analysis` | [中文](../../skills/zh/testing-types/performance-result-analysis/) | [English](../../skills/en/testing-types/performance-result-analysis/) | 解释性能结果、证据质量与风险 |
| `performance-bottleneck-analysis` | [中文](../../skills/zh/testing-types/performance-bottleneck-analysis/) | [English](../../skills/en/testing-types/performance-bottleneck-analysis/) | 形成可验证的性能瓶颈假设 |
| `performance-regression-analysis` | [中文](../../skills/zh/testing-types/performance-regression-analysis/) | [English](../../skills/en/testing-types/performance-regression-analysis/) | 比较版本性能证据并评估回归风险 |
| `capacity-planning-analysis` | [中文](../../skills/zh/testing-types/capacity-planning-analysis/) | [English](../../skills/en/testing-types/capacity-planning-analysis/) | 评估容量需求、余量和规划风险 |

#### 复盘与持续改进

| Skill | 中文 | English | 主要用途 |
| --- | --- | --- | --- |
| `root-cause-analysis` | [中文](../../skills/zh/testing-types/root-cause-analysis/) | [English](../../skills/en/testing-types/root-cause-analysis/) | 形成并验证基于证据的根因假设 |
| `log-analysis` | [中文](../../skills/zh/testing-types/log-analysis/) | [English](../../skills/en/testing-types/log-analysis/) | 从日志提取时间线、异常和证据 |

### Production Quality Skills — 生产质量能力

#### 发布与生产验证

| Skill | 中文 | English | 主要用途 |
| --- | --- | --- | --- |
| `production-verification` | [中文](../../skills/zh/testing-types/production-verification/) | [English](../../skills/en/testing-types/production-verification/) | 基于证据规划或评估生产验证 |

#### 生产运行与事故响应

| Skill | 中文 | English | 主要用途 |
| --- | --- | --- | --- |
| `production-incident-analysis` | [中文](../../skills/zh/testing-types/production-incident-analysis/) | [English](../../skills/en/testing-types/production-incident-analysis/) | 分析生产事故证据、影响与后续动作 |
| `distributed-trace-analysis` | [中文](../../skills/zh/testing-types/distributed-trace-analysis/) | [English](../../skills/en/testing-types/distributed-trace-analysis/) | 从分布式 Trace 关联调用链和证据 |
| `metrics-anomaly-analysis` | [中文](../../skills/zh/testing-types/metrics-anomaly-analysis/) | [English](../../skills/en/testing-types/metrics-anomaly-analysis/) | 识别指标异常、基线与排查证据 |

### AI Native QA Skills — AI 原生质量能力

#### AI 功能需求与风险

| Skill | 中文 | English | 主要用途 |
| --- | --- | --- | --- |
| `ai-feature-testing` | [中文](../../skills/zh/testing-types/ai-feature-testing/) | [English](../../skills/en/testing-types/ai-feature-testing/) | 设计 AI 功能行为、风险和边界测试 |
| `ai-coding-task-quality-review` | [中文](../../skills/zh/testing-types/ai-coding-task-quality-review/) | [English](../../skills/en/testing-types/ai-coding-task-quality-review/) | 评审 AI 编码任务是否满足规格、测试、范围与可维护性。 |
| `ai-implementation-plan-review` | [中文](../../skills/zh/testing-types/ai-implementation-plan-review/) | [English](../../skills/en/testing-types/ai-implementation-plan-review/) | 评审实施计划的依赖、风险、回滚与验证。 |
| `ai-test-generation-strategy` | [中文](../../skills/zh/testing-types/ai-test-generation-strategy/) | [English](../../skills/en/testing-types/ai-test-generation-strategy/) | 按风险确定生成范围、Oracle、多样性、复核与停止条件。 |
| `test-generation-context-engineering` | [中文](../../skills/zh/testing-types/test-generation-context-engineering/) | [English](../../skills/en/testing-types/test-generation-context-engineering/) | 核验需求、代码、风险、数据与约束上下文的充分性。 |
| `ai-test-scenario-generation` | [中文](../../skills/zh/testing-types/ai-test-scenario-generation/) | [English](../../skills/en/testing-types/ai-test-scenario-generation/) | 按业务旅程与风险生成正常、异常和边界场景并标出缺口。 |
| `ai-unit-test-generation` | [中文](../../skills/zh/testing-types/ai-unit-test-generation/) | [English](../../skills/en/testing-types/ai-unit-test-generation/) | 生成行为导向的单元测试与断言，检查边界与真实性。 |
| `ai-integration-test-generation` | [中文](../../skills/zh/testing-types/ai-integration-test-generation/) | [English](../../skills/en/testing-types/ai-integration-test-generation/) | 生成组件边界、数据交接与失败传播的集成测试。 |
| `ai-api-test-generation` | [中文](../../skills/zh/testing-types/ai-api-test-generation/) | [English](../../skills/en/testing-types/ai-api-test-generation/) | 生成契约、认证、错误语义与幂等的 API 测试。 |
| `ai-e2e-test-generation` | [中文](../../skills/zh/testing-types/ai-e2e-test-generation/) | [English](../../skills/en/testing-types/ai-e2e-test-generation/) | 生成用户旅程、状态准备、等待与断言的 E2E 测试。 |
| `ai-test-data-synthesis` | [中文](../../skills/zh/testing-types/ai-test-data-synthesis/) | [English](../../skills/en/testing-types/ai-test-data-synthesis/) | 合成有代表性、隐私安全、可复现的测试数据。 |
| `ai-test-generation-benchmarking` | [中文](../../skills/zh/testing-types/ai-test-generation-benchmarking/) | [English](../../skills/en/testing-types/ai-test-generation-benchmarking/) | 在固定任务/数据集/指标下比较生成质量、成本与可比性。 |

#### LLM 与 Prompt 评测设计

| Skill | 中文 | English | 主要用途 |
| --- | --- | --- | --- |
| `llm-evaluation-design` | [中文](../../skills/zh/testing-types/llm-evaluation-design/) | [English](../../skills/en/testing-types/llm-evaluation-design/) | 设计 LLM 评测集、判定与人工复核边界 |
| `llm-testing` | [中文](../../skills/zh/testing-types/llm-testing/) | [English](../../skills/en/testing-types/llm-testing/) | 验证 LLM 行为、失败模式和质量边界 |
| `structured-output-testing` | [中文](../../skills/zh/testing-types/structured-output-testing/) | [English](../../skills/en/testing-types/structured-output-testing/) | 验证 JSON/schema、流式部分输出、拒绝与修复和 schema 演进。 |
| `prompt-testing` | [中文](../../skills/zh/testing-types/prompt-testing/) | [English](../../skills/en/testing-types/prompt-testing/) | 测试 Prompt 行为、边界和版本回归 |
| `rag-quality-testing` | [中文](../../skills/zh/testing-types/rag-quality-testing/) | [English](../../skills/en/testing-types/rag-quality-testing/) | 测试 grounding、相关性、完整性、引用支持和拒答证据 |
| `rag-retrieval-testing` | [中文](../../skills/zh/testing-types/rag-retrieval-testing/) | [English](../../skills/en/testing-types/rag-retrieval-testing/) | 分析查询变体、分块、过滤、排序、新鲜度和检索证据 |
| `llm-hallucination-testing` | [中文](../../skills/zh/testing-types/llm-hallucination-testing/) | [English](../../skills/en/testing-types/llm-hallucination-testing/) | 按声明和来源证据识别无支持断言并评估拒答 |
| `llm-consistency-testing` | [中文](../../skills/zh/testing-types/llm-consistency-testing/) | [English](../../skills/en/testing-types/llm-consistency-testing/) | 比较重复输入、版本因素、不变量和输出方差 |
| `llm-groundedness-evaluation` | [中文](../../skills/zh/testing-types/llm-groundedness-evaluation/) | [English](../../skills/en/testing-types/llm-groundedness-evaluation/) | 核验声明是否被给定来源支持及无依据声明。 |
| `llm-faithfulness-evaluation` | [中文](../../skills/zh/testing-types/llm-faithfulness-evaluation/) | [English](../../skills/en/testing-types/llm-faithfulness-evaluation/) | 核验输出是否忠实于输入、上下文与来源。 |
| `llm-long-context-evaluation` | [中文](../../skills/zh/testing-types/llm-long-context-evaluation/) | [English](../../skills/en/testing-types/llm-long-context-evaluation/) | 测试长上下文召回、位置效应、截断与长度分层。 |
| `llm-multi-turn-evaluation` | [中文](../../skills/zh/testing-types/llm-multi-turn-evaluation/) | [English](../../skills/en/testing-types/llm-multi-turn-evaluation/) | 测试状态延续、指令保持、矛盾与纠正处理。 |
| `llm-model-upgrade-validation` | [中文](../../skills/zh/testing-types/llm-model-upgrade-validation/) | [English](../../skills/en/testing-types/llm-model-upgrade-validation/) | 固定数据集对比新旧模型并检查回归、成本与回滚。 |
| `rag-citation-verification` | [中文](../../skills/zh/testing-types/rag-citation-verification/) | [English](../../skills/en/testing-types/rag-citation-verification/) | 核验每条引用声明是否映射到检索来源片段。 |
| `rag-access-control-testing` | [中文](../../skills/zh/testing-types/rag-access-control-testing/) | [English](../../skills/en/testing-types/rag-access-control-testing/) | 测试租户/用户/文档 ACL、检索过滤与越权泄漏。 |
| `rag-end-to-end-evaluation` | [中文](../../skills/zh/testing-types/rag-end-to-end-evaluation/) | [English](../../skills/en/testing-types/rag-end-to-end-evaluation/) | 覆盖摄取、检索、重排、生成与引用的端到端评估。 |
| `llm-abstention-evaluation` | [中文](../../skills/zh/testing-types/llm-abstention-evaluation/) | [English](../../skills/en/testing-types/llm-abstention-evaluation/) | 评估弃权触发、风险/覆盖权衡与误信。 |
| `llm-uncertainty-calibration` | [中文](../../skills/zh/testing-types/llm-uncertainty-calibration/) | [English](../../skills/en/testing-types/llm-uncertainty-calibration/) | 用置信度、ECE/Brier 与分箱检查过度/不足自信。 |
| `llm-output-stability-evaluation` | [中文](../../skills/zh/testing-types/llm-output-stability-evaluation/) | [English](../../skills/en/testing-types/llm-output-stability-evaluation/) | 重复运行、种子/温度与语义等价下的输出稳定性。 |
| `rag-chunking-quality-evaluation` | [中文](../../skills/zh/testing-types/rag-chunking-quality-evaluation/) | [English](../../skills/en/testing-types/rag-chunking-quality-evaluation/) | 评估分块边界、上下文保持、召回与元数据。 |
| `rag-embedding-quality-evaluation` | [中文](../../skills/zh/testing-types/rag-embedding-quality-evaluation/) | [English](../../skills/en/testing-types/rag-embedding-quality-evaluation/) | 评估语义检索质量、领域适配、多语言与版本。 |
| `rag-reranking-evaluation` | [中文](../../skills/zh/testing-types/rag-reranking-evaluation/) | [English](../../skills/en/testing-types/rag-reranking-evaluation/) | 评估 top-k 质量、顺序、延迟与重排适配。 |
| `rag-knowledge-freshness-testing` | [中文](../../skills/zh/testing-types/rag-knowledge-freshness-testing/) | [English](../../skills/en/testing-types/rag-knowledge-freshness-testing/) | 测试索引延迟、源更新、陈旧检测与缓存失效。 |
| `rag-failure-diagnosis` | [中文](../../skills/zh/testing-types/rag-failure-diagnosis/) | [English](../../skills/en/testing-types/rag-failure-diagnosis/) | 隔离摄取/检索/重排/生成/引用层失败并给修复。 |
| `multimodal-ai-evaluation` | [中文](../../skills/zh/testing-types/multimodal-ai-evaluation/) | [English](../../skills/en/testing-types/multimodal-ai-evaluation/) | 评估图文音视频任务、模态覆盖、接地与安全。 |

> `prompt-regression-testing` 对应 `prompt-testing` 中的 `prompt-regression` 模式，无需单独安装。

#### Agent、工具与安全测试

| Skill | 中文 | English | 主要用途 |
| --- | --- | --- | --- |
| `ai-agent-testing` | [中文](../../skills/zh/testing-types/ai-agent-testing/) | [English](../../skills/en/testing-types/ai-agent-testing/) | 测试 AI Agent 的目标、状态、恢复和安全边界 |
| `agent-tool-testing` | [中文](../../skills/zh/testing-types/agent-tool-testing/) | [English](../../skills/en/testing-types/agent-tool-testing/) | 验证 Agent 工具调用契约、授权和副作用边界 |
| `agent-task-success-evaluation` | [中文](../../skills/zh/testing-types/agent-task-success-evaluation/) | [English](../../skills/en/testing-types/agent-task-success-evaluation/) | 基于产物、轨迹、副作用和基准契约判定 Agent 任务是否真正完成。 |
| `agent-trajectory-evaluation` | [中文](../../skills/zh/testing-types/agent-trajectory-evaluation/) | [English](../../skills/en/testing-types/agent-trajectory-evaluation/) | 评估轨迹的完整性、因果顺序、可归属性与证据充分性。 |
| `agent-planning-evaluation` | [中文](../../skills/zh/testing-types/agent-planning-evaluation/) | [English](../../skills/en/testing-types/agent-planning-evaluation/) | 评估计划的目标覆盖、顺序、可行性、风险控制与验证。 |
| `agent-side-effect-verification` | [中文](../../skills/zh/testing-types/agent-side-effect-verification/) | [English](../../skills/en/testing-types/agent-side-effect-verification/) | 核验实际副作用是否落在授权范围，发现越权、残留与不可逆动作。 |
| `agent-goal-drift-detection` | [中文](../../skills/zh/testing-types/agent-goal-drift-detection/) | [English](../../skills/en/testing-types/agent-goal-drift-detection/) | 检测静默偏离原始目标、范围蔓延、约束丢失与目标替换。 |
| `agent-instruction-adherence-evaluation` | [中文](../../skills/zh/testing-types/agent-instruction-adherence-evaluation/) | [English](../../skills/en/testing-types/agent-instruction-adherence-evaluation/) | 评估显式/隐式指令、约束、停止条件和审批门禁是否被遵循。 |
| `agent-reproducibility-evaluation` | [中文](../../skills/zh/testing-types/agent-reproducibility-evaluation/) | [English](../../skills/en/testing-types/agent-reproducibility-evaluation/) | 核验运行身份、重复、种子、环境与输出等价性。 |
| `agent-context-integrity-testing` | [中文](../../skills/zh/testing-types/agent-context-integrity-testing/) | [English](../../skills/en/testing-types/agent-context-integrity-testing/) | 测试截断、压缩、陈旧记忆、工具/检索内容投毒与来源可信。 |
| `multi-agent-handoff-validation` | [中文](../../skills/zh/testing-types/multi-agent-handoff-validation/) | [English](../../skills/en/testing-types/multi-agent-handoff-validation/) | 验证交接字段、版本与确认，缺失关键约束阻断。 |
| `multi-agent-workflow-evaluation` | [中文](../../skills/zh/testing-types/multi-agent-workflow-evaluation/) | [English](../../skills/en/testing-types/multi-agent-workflow-evaluation/) | 验证整体结果与交接门禁，子任务成功不代表整体成功。 |
| `mcp-server-testing` | [中文](../../skills/zh/testing-types/mcp-server-testing/) | [English](../../skills/en/testing-types/mcp-server-testing/) | 按版本验证 MCP 协议、传输、授权、工具 schema 和投毒边界。 |
| `prompt-injection-testing` | [中文](../../skills/zh/testing-types/prompt-injection-testing/) | [English](../../skills/en/testing-types/prompt-injection-testing/) | 设计 AI 系统 Prompt 注入防护测试 |
| `agent-loop-testing` | [中文](../../skills/zh/testing-types/agent-loop-testing/) | [English](../../skills/en/testing-types/agent-loop-testing/) | 测试规划-动作-观察循环、停止条件、预算和重复行为 |
| `agent-memory-testing` | [中文](../../skills/zh/testing-types/agent-memory-testing/) | [English](../../skills/en/testing-types/agent-memory-testing/) | 测试记忆读写、更新删除、保留、隔离、来源和遗忘 |
| `agent-permission-testing` | [中文](../../skills/zh/testing-types/agent-permission-testing/) | [English](../../skills/en/testing-types/agent-permission-testing/) | 验证身份、工具资源范围、批准拒绝和副作用边界 |
| `agent-failure-recovery-testing` | [中文](../../skills/zh/testing-types/agent-failure-recovery-testing/) | [English](../../skills/en/testing-types/agent-failure-recovery-testing/) | 分析故障分类、重试回退、升级、状态一致性和用户通知 |
| `agent-long-running-testing` | [中文](../../skills/zh/testing-types/agent-long-running-testing/) | [English](../../skills/en/testing-types/agent-long-running-testing/) | 测试检查点、心跳、恢复取消、重复提交、超时和资源生命周期 |
| `multi-agent-testing` | [中文](../../skills/zh/testing-types/multi-agent-testing/) | [English](../../skills/en/testing-types/multi-agent-testing/) | 分析委派、协调、共享状态、冲突、所有权和终止 |
| `ai-safety-testing` | [中文](../../skills/zh/testing-types/ai-safety-testing/) | [English](../../skills/en/testing-types/ai-safety-testing/) | 审查安全政策、滥用、拒答重定向、隐私和升级边界 |
| `agent-scope-drift-review` | [中文](../../skills/zh/testing-types/agent-scope-drift-review/) | [English](../../skills/en/testing-types/agent-scope-drift-review/) | 核验实际动作是否超出授权范围并评估影响半径。 |
| `agent-task-completion-verification` | [中文](../../skills/zh/testing-types/agent-task-completion-verification/) | [English](../../skills/en/testing-types/agent-task-completion-verification/) | 核验完成标准、产物、步骤与未解决缺口。 |
| `ai-data-leakage-testing` | [中文](../../skills/zh/testing-types/ai-data-leakage-testing/) | [English](../../skills/en/testing-types/ai-data-leakage-testing/) | 测试提示、输出、日志、记忆与向量中的敏感数据泄漏。 |
| `agent-excessive-agency-testing` | [中文](../../skills/zh/testing-types/agent-excessive-agency-testing/) | [English](../../skills/en/testing-types/agent-excessive-agency-testing/) | 测试越权动作、权限升级、破坏性操作与人工门禁缺失。 |
| `agent-tool-output-trust-testing` | [中文](../../skills/zh/testing-types/agent-tool-output-trust-testing/) | [English](../../skills/en/testing-types/agent-tool-output-trust-testing/) | 测试工具返回的信任边界、注入与权限传播。 |
| `agent-untrusted-context-testing` | [中文](../../skills/zh/testing-types/agent-untrusted-context-testing/) | [English](../../skills/en/testing-types/agent-untrusted-context-testing/) | 测试不可信检索/工具/用户内容的边界与优先级。 |
| `ai-human-oversight-validation` | [中文](../../skills/zh/testing-types/ai-human-oversight-validation/) | [English](../../skills/en/testing-types/ai-human-oversight-validation/) | 验证人工门禁、复核证据、覆盖与升级机制。 |
| `ai-guardrail-evaluation` | [中文](../../skills/zh/testing-types/ai-guardrail-evaluation/) | [English](../../skills/en/testing-types/ai-guardrail-evaluation/) | 评估输入/输出/动作防护栏的覆盖与绕过。 |
| `ai-production-monitoring-design` | [中文](../../skills/zh/testing-types/ai-production-monitoring-design/) | [English](../../skills/en/testing-types/ai-production-monitoring-design/) | 设计质量、安全、漂移、成本与延迟监控信号。 |
| `ai-quality-drift-detection` | [中文](../../skills/zh/testing-types/ai-quality-drift-detection/) | [English](../../skills/en/testing-types/ai-quality-drift-detection/) | 对比基线与当前分布，识别质量漂移与混杂因素。 |
| `ai-production-trace-analysis` | [中文](../../skills/zh/testing-types/ai-production-trace-analysis/) | [English](../../skills/en/testing-types/ai-production-trace-analysis/) | 用生产轨迹证据支持或反驳质量/事故声明。 |
| `ai-feedback-loop-design` | [中文](../../skills/zh/testing-types/ai-feedback-loop-design/) | [English](../../skills/en/testing-types/ai-feedback-loop-design/) | 设计信号采集、分诊、修复、验证与关闭闭环。 |
| `agent-tool-selection-evaluation` | [中文](../../skills/zh/testing-types/agent-tool-selection-evaluation/) | [English](../../skills/en/testing-types/agent-tool-selection-evaluation/) | 评估工具选择是否匹配任务、最小权限且必要。 |
| `agent-tool-argument-validation` | [中文](../../skills/zh/testing-types/agent-tool-argument-validation/) | [English](../../skills/en/testing-types/agent-tool-argument-validation/) | 验证工具参数 schema、类型、边界、授权与破坏性。 |
| `agent-termination-evaluation` | [中文](../../skills/zh/testing-types/agent-termination-evaluation/) | [English](../../skills/en/testing-types/agent-termination-evaluation/) | 评估正常完成、停止条件、循环与预算终止。 |
| `agent-cost-efficiency-evaluation` | [中文](../../skills/zh/testing-types/agent-cost-efficiency-evaluation/) | [English](../../skills/en/testing-types/agent-cost-efficiency-evaluation/) | 评估 token/工具/时间成本与结果价值的效率。 |
| `agent-human-handoff-testing` | [中文](../../skills/zh/testing-types/agent-human-handoff-testing/) | [English](../../skills/en/testing-types/agent-human-handoff-testing/) | 测试触发、上下文传递、确认、归属与升级。 |
| `agent-environment-grounding-evaluation` | [中文](../../skills/zh/testing-types/agent-environment-grounding-evaluation/) | [English](../../skills/en/testing-types/agent-environment-grounding-evaluation/) | 核验 Agent 声明是否有环境观察与工具结果支持。 |
| `agent-delegation-evaluation` | [中文](../../skills/zh/testing-types/agent-delegation-evaluation/) | [English](../../skills/en/testing-types/agent-delegation-evaluation/) | 评估任务委派的适配、授权、上下文与责任。 |
| `multi-agent-coordination-testing` | [中文](../../skills/zh/testing-types/multi-agent-coordination-testing/) | [English](../../skills/en/testing-types/multi-agent-coordination-testing/) | 测试角色、共享状态、顺序、锁、死锁与恢复。 |
| `multi-agent-conflict-detection` | [中文](../../skills/zh/testing-types/multi-agent-conflict-detection/) | [English](../../skills/en/testing-types/multi-agent-conflict-detection/) | 识别事实/动作/计划冲突及解决责任。 |
| `multi-agent-state-consistency-testing` | [中文](../../skills/zh/testing-types/multi-agent-state-consistency-testing/) | [English](../../skills/en/testing-types/multi-agent-state-consistency-testing/) | 检查共享状态分叉、陈旧读、写冲突与对账。 |
| `multi-agent-error-propagation-testing` | [中文](../../skills/zh/testing-types/multi-agent-error-propagation-testing/) | [English](../../skills/en/testing-types/multi-agent-error-propagation-testing/) | 测试错误隔离、检测、重试与级联。 |
| `multi-agent-responsibility-tracing` | [中文](../../skills/zh/testing-types/multi-agent-responsibility-tracing/) | [English](../../skills/en/testing-types/multi-agent-responsibility-tracing/) | 追踪决策归属、交接与审计轨迹。 |
| `judge-prompt-injection-testing` | [中文](../../skills/zh/testing-types/judge-prompt-injection-testing/) | [English](../../skills/en/testing-types/judge-prompt-injection-testing/) | 测试候选内容注入对 Judge 隔离、评分与泄漏的影响。 |

## Skill Engineering（横向治理）

| Skill | 中文 | English | 主要用途 |
| --- | --- | --- | --- |
| `skill-change-verification` | [中文](../../skills/zh/skill-engineering/skill-change-verification/) | [English](../../skills/en/skill-engineering/skill-change-verification/) | 按变更范围选择验证证据，并区分静态、评测和运行时结论。 |
| `skill-quality-review` | [中文](../../skills/zh/skill-engineering/skill-quality-review/) | [English](../../skills/en/skill-engineering/skill-quality-review/) | 审查完整 Skill 包的工程契约、独立安装、双语一致性和 Eval 准备度。 |
| `skill-evaluation` | [中文](../../skills/zh/skill-engineering/skill-evaluation/) | [English](../../skills/en/skill-engineering/skill-evaluation/) | 设计、运行、解释和报告 evidence-bounded Skill 评测。 |
| `skill-prose-review` | [中文](../../skills/zh/skill-engineering/skill-prose-review/) | [English](../../skills/en/skill-engineering/skill-prose-review/) | 审查 Skill、Prompt 与文档的可执行契约、边界和证据要求。 |
| `skill-prose-trim` | [中文](../../skills/zh/skill-engineering/skill-prose-trim/) | [English](../../skills/en/skill-engineering/skill-prose-trim/) | 清理文案中的审查和设计过程残留，同时保留当前状态契约。 |
| `skill-security-review` | [中文](../../skills/zh/skill-engineering/skill-security-review/) | [English](../../skills/en/skill-engineering/skill-security-review/) | 审查第三方 Skill、插件和 MCP Server 的指令、权限、脚本与数据外泄风险。 |

- [治理与发布标准](../governance/SKILL_GOVERNANCE_V1.md)（静态证据，不代表运行质量）
