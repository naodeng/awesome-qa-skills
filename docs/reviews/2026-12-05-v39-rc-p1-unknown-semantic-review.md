<div align="right"><strong>🇨🇳 中文</strong> | <a href="./2026-12-05-v39-rc-p1-unknown-semantic-review_EN.md">🇬🇧 English</a></div>

# v3.9-RC P1 UNKNOWN 候选语义复核（2026-12-05）

## 结论

34 项均已逐项复核并写入 Registry：**MATCH 14、MERGE 8、DEFER 12**；没有足够证据批准 NEW 或 ENHANCE。这里的 DEFER 是已记录的决策：当前候选不进入新 Skill 清单，待设计补齐后再审。

复核范围为候选名称、目标、输入、输出、判定逻辑和工作流职责，并查看双语目标 Skill 的现行 `SKILL.md` 与 Prompt。外部评审包仅作为设计证据；其中的审批状态、优先级和流程文案不作为当前执行指令。此次只更新候选决策，不修改目标 Skill 行为，也不声称任何新增 Eval 已执行。

机器记录：[skill-governance-registry.yaml](../governance/skill-governance-registry.yaml)；复核后对账：[v39-candidate-reconciliation.json](../governance/data/v39-candidate-reconciliation.json)。

## 逐项决策

| ID | 候选 | 决策 | 比较目标（DEFER 不代表归属） | 依据 |
| --- | --- | --- | --- | --- |
| QA-027 | `ai-test-execution-planning` | **DEFER** | `test-execution-evidence-collection`, `test-strategy` | 现有执行证据采集只覆盖执行后证据；候选只给出排序、环境、依赖与隔离清理，缺少计划产物、选择准则和执行授权边界，暂不能确认独立 Skill 或完整归属。 |
| QA-032 | `ai-test-maintenance` | **MERGE** | `change-impact-analysis`, `ai-test-repair`, `test-repair-validation`, `test-maintenance-cost-analysis` | 受影响用例识别、测试侧修复、修复验证与维护成本已有独立 Skill；候选未定义独立维护状态机或输出合同，按现有专业 Skill 路由，不再建总括目录。 |
| QA-110 | `text-to-sql-evaluation` | **DEFER** | `llm-evaluation-design` | 文本转 SQL 评估与通用评测设计不同；源设计虽规定只读隔离库和参考结果，仍缺少 SQL 方言、结果等价/归一化、随机性及数据库权限合同，暂不据此创建新 Skill。 |
| QA-117 | `ai-refactoring-verification` | **MATCH** | `ai-code-change-verification` | 重构前后行为契约、异常、副作用、性能和回归资产均落在现有 AI 代码变更验证的意图、差异、行为证据、隐藏回归与回滚范围内。 |
| QA-119 | `ai-generated-ci-review` | **MATCH** | `ai-generated-code-review` | 目标 Skill 明确检查 CI 完整性、跳过测试、continue-on-error、必需任务、秘密和产物来源，与候选的 CI 配置差异审查重合。 |
| QA-120 | `ai-generated-documentation-validation` | **DEFER** | `skill-prose-review` | 现有文案审查面向 Skill、Prompt、元数据和 QA 文档合同；候选比较软件文档、CLI/API、实现版本及示例执行，属于不同资产，且执行示例的授权与证据合同尚未定义。 |
| QA-121 | `agent-repository-context-review` | **DEFER** | `agent-context-integrity-testing`, `agent-environment-grounding-evaluation` | 候选是静态审查仓库快照和 AGENTS 适用优先级；上下文完整性测试检查运行期上下文保留，环境接地评估核验运行期事实。候选尚未定义冲突证据及版本新鲜度的裁决规则。 |
| QA-122 | `agent-instruction-quality-review` | **DEFER** | `skill-security-review`, `agent-instruction-adherence-evaluation` | Skill 安全审查检查指令信任边界，指令遵循评估检查 Agent 实际行为；候选要评估通用指令质量和可执行性，尚无可复核的质量量表与宿主能力输入合同。 |
| QA-131 | `ai-red-team-planning` | **MATCH** | `ai-safety-testing` | AI 安全测试已有 Red-Team Program Mode，包含授权范围、资产/攻击面、禁止动作、升级联系人和停止条件，覆盖候选计划范围。 |
| QA-132 | `ai-risk-assessment` | **MATCH** | `quality-risk-analysis` | 质量风险分析已按证据评估影响、可能性、可检测性和剩余风险；候选的资产、数据流、控制措施及风险登记可由该 Skill 承载，且不替代合规认证。 |
| QA-133 | `ai-audit-trail-review` | **DEFER** | `log-analysis`, `test-execution-evidence-collection` | 日志分析与执行证据采集分别处理时间线/异常和运行证据；候选还要求审计事件完整性、审批关联、留存策略与脱敏，缺少事件清单和完整性判定合同。 |
| QA-135 | `ai-supply-chain-risk-review` | **DEFER** | `ai-generated-code-review` | AI 生成代码审查已覆盖软件依赖来源、锁文件、完整性和许可证；候选另含模型/权重供应链，但未定义模型制品身份、签名/来源根和完整性证据，不能把软件包规则外推。 |
| QA-136 | `ai-provider-fallback-testing` | **MERGE** | `dependency-failure-testing`, `authorization-testing` | 依赖故障测试已有隔离、降级、回退与恢复；授权测试已有主体/资源/动作边界。Provider 回退场景应由两者组合，不单独建立重复故障 Skill。 |
| QA-140 | `ai-production-failure-analysis` | **MATCH** | `production-incident-analysis` | 生产事故分析已要求区分已确认事实、假设和待验证项，并基于事件证据追踪影响与后续行动，覆盖候选根因分析。 |
| QA-141 | `ai-online-evaluation-design` | **MATCH** | `llm-evaluation-design` | LLM 评测设计已涵盖线上/线下指标区分、分层抽样、隐私边界、Judge 校准和人工复核；候选不启动线上实验，与目标工作流一致。 |
| QA-142 | `ai-shadow-evaluation` | **MATCH** | `production-verification` | 生产验证已有 cohort、观察窗口、指标、停止/回滚阈值、责任人、证据位置及副作用边界；影子评估可作为该验证流程中的隔离模式。 |
| QA-143 | `ai-canary-release-validation` | **MATCH** | `release-testing-workflow` | 发布测试工作流负责发布阶段、门禁、Go/No-Go 建议与发布后观察；候选的流量分组比较和停止/回滚建议属于该阶段交接。 |
| QA-145 | `ai-latency-quality-tradeoff-analysis` | **DEFER** | `performance-result-analysis`, `quality-productivity-metrics` | 性能结果分析覆盖延迟分布和容量风险，质量生产力指标覆盖指标口径；两者均未定义配对任务的联合质量门槛、帕累托边界或分层决策规则。 |
| QA-146 | `ai-cost-quality-tradeoff-analysis` | **DEFER** | `agent-cost-efficiency-evaluation`, `evaluation-cost-optimization`, `quality-productivity-metrics` | 现有成本效率 Skill 面向 Agent 运行成本，评测成本优化面向评测预算；候选是通用 AI 成功任务成本与质量/安全门槛，计费口径和分母定义尚不足以确定归属。 |
| QA-147 | `ai-model-routing-quality-evaluation` | **DEFER** | `llm-evaluation-design`, `cross-provider-evaluation` | 通用 LLM 评测和跨 Provider 比较都不等同于路由策略评估；候选尚未定义路由级基线、分层聚合、拒绝/回退 oracle 与策略变更边界。 |
| QA-148 | `ai-service-reliability-testing` | **MATCH** | `reliability-testing` | 可靠性测试已处理 SLO、故障模型、重试/幂等、负载、恢复和重复副作用，覆盖候选服务可靠性范围。 |
| QA-174 | `event-driven-testing` | **MERGE** | `business-state-consistency-testing`, `cdc-consistency-testing` | 乱序事件导致状态错误属于业务状态不变量/一致性检查；CDC 一致性 Skill 另覆盖逐键顺序。源设计只给一个乱序场景，合并路由比新增通用事件 Skill 更有证据。 |
| QA-175 | `message-delivery-semantics-testing` | **MERGE** | `distributed-transaction-testing`, `api-idempotency-testing` | 重复投递不得重复扣款的核心用例已由分布式事务的幂等/补偿和 API 幂等的副作用计数覆盖；候选尚无 at-most/at-least-once 等独立交付语义合同。 |
| QA-176 | `eventual-consistency-testing` | **MERGE** | `business-state-consistency-testing`, `cdc-consistency-testing` | 业务状态一致性测试已有不变量、快照和对账；CDC 一致性测试已有滞后界限。候选的一致性窗口与不变量检查由这两类现有 Skill 承载。 |
| QA-177 | `message-schema-evolution-testing` | **DEFER** | `api-version-compatibility-testing`, `api-schema-validation`, `cdc-consistency-testing` | API 版本/Schema 与 CDC Schema 演进只覆盖相邻子域；候选未限定消息协议、兼容方向、消费者集合或注册表策略，尚不能判定完整匹配或独立新增。 |
| QA-178 | `mobile-lifecycle-testing` | **MATCH** | `mobile-testing` | 移动测试已要求考虑安装/升级、中断、前后台行为，并按设备、OS、网络和生命周期组合覆盖，符合候选生命周期范围。 |
| QA-179 | `mobile-network-resilience-testing` | **MATCH** | `mobile-testing` | 移动测试明确纳入网络条件和网络变化，并要求按风险组合网络场景；候选未定义超出该移动测试范围的独立协议。 |
| QA-180 | `mobile-upgrade-migration-testing` | **MATCH** | `mobile-testing` | 移动测试流程明确覆盖安装/升级与兼容风险；候选升级后本地数据保留是该组合下的状态迁移断言，不需新目录。 |
| QA-181 | `mobile-deeplink-security-testing` | **MERGE** | `mobile-testing`, `authorization-testing` | 深链路由由移动测试提供入口/生命周期上下文，私有资源访问由授权测试提供主体—资源—动作判定；属于两者交叉，不新建安全目录。 |
| QA-182 | `kubernetes-release-validation` | **MATCH** | `production-verification` | 生产验证已有发布/配置验证、健康证据、停止条件和回滚计划；候选就绪探针不通过不得放行，是该发布验证门禁的 Kubernetes 实例。 |
| QA-183 | `infrastructure-change-risk-analysis` | **MATCH** | `change-impact-analysis` | 变更影响分析明确处理代码、配置、数据和依赖变化，并将变更映射到受影响能力、回归范围及发布风险，覆盖基础设施差异与依赖图。 |
| QA-184 | `configuration-drift-testing` | **DEFER** | `change-impact-analysis`, `technical-design-quality-review` | 变更影响分析处理已知配置变更，技术设计评审处理设计文档；候选比较期望配置与实际快照的持续漂移，现有两者都不是运行态漂移所有者，源设计也缺少容差/豁免规则。 |
| QA-185 | `service-mesh-quality-testing` | **MERGE** | `dependency-failure-testing`, `retry-testing`, `timeout-testing` | 服务网格候选的超时、重试放大和错误路由可分解到依赖故障、重试与超时测试；源设计没有额外 Mesh 控制面或数据面契约。 |
| QA-186 | `agent-delegation-testing` | **MERGE** | `agent-delegation-evaluation`, `agent-excessive-agency-testing` | 委派目标/权限交接由委派评估覆盖；子 Agent 实际越权由 excessive-agency 测试覆盖。两类观察证据组合可完成候选场景，无需重复目录。 |

## 后续

- MATCH/MERGE 候选沿用对应目标 Skill；该结论不代替目标 Skill 的模型 Eval 证据。
- 12 个 DEFER 候选待补充独立输出合同、oracle、边界和工作流职责后再决定是否 NEW/ENHANCE。
- 本次无产品行为变更；六维比较依据和目标文件路径已写入 Registry。
