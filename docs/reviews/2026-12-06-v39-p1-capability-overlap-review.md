<div align="right"><strong>🇨🇳 中文</strong> | <a href="./2026-12-06-v39-p1-capability-overlap-review_EN.md">🇬🇧 English</a></div>

# v3.9-RC P1 技能能力重叠复核

**日期：** 2026-12-06
**范围：** Registry 标记为 v3.9-RC P1 wave 1–3 的 48 个逻辑 Skill（中英文各一份）。逐项检查 `SKILL.md` 与主 Prompt 的触发场景、输入、输出和决策边界；本报告只判断能力边界，不代表运行效果或九维质量评分。

## 结论

48/48 已完成范围复核。识别到若干相邻能力，但它们在评估对象、生命周期阶段或证据类型上不同；没有发现需要合并或删除的重复 Skill。未改变任何能力实现。`quality_score` 继续为 `NOT_SCORED`。

## 逐项边界

| 波次 | Skill | 独立能力边界与最近邻区别 |
| --- | --- | --- |
| 1 | `ai-test-scenario-generation` | 从旅程、风险与规则生成可评审场景；输出场景设计，不生成可执行测试。与 E2E 生成分属场景规划和执行级测试设计。 |
| 1 | `ai-unit-test-generation` | 为单个函数/模块生成行为断言和隔离的单元测试；与跨组件集成测试的边界层级不同。 |
| 1 | `ai-integration-test-generation` | 生成穿越组件边界、验证数据交接和失败传播的集成测试；与 API Skill 的接口契约专长不同。 |
| 1 | `ai-api-test-generation` | 生成 API 契约、认证、状态码、schema、幂等和负例测试；与多组件编排/故障传播不同。 |
| 1 | `ai-e2e-test-generation` | 围绕完整用户旅程设计 E2E 步骤、选择器、等待和证据；与场景 Skill 的非执行级风险规划不同。 |
| 1 | `ai-test-data-synthesis` | 生成合成或脱敏的产品测试数据并审查隐私、代表性和复现；与代表性评审的“只评不生成”不同。 |
| 1 | `test-mock-effectiveness-analysis` | 判断 mock/stub 是否掩盖缺陷、契约漂移或真实行为；与代码覆盖信号的有效性不同。 |
| 1 | `test-data-representativeness-review` | 评估样本对目标总体和业务分层的代表性、偏差与证据；不创建或改写数据。 |
| 1 | `test-case-semantic-deduplication` | 识别语义重复并保留独特义务；与发现未覆盖边缘场景的方向相反。 |
| 1 | `test-boundary-coverage-review` | 检查数值、状态、日期和权限边界的临界值覆盖；与负向路径的故障/拒绝语义不同。 |
| 1 | `test-negative-path-effectiveness` | 判断拒绝、错误、依赖失败、恢复和无副作用断言是否有效；不以边界取值本身为对象。 |
| 1 | `test-coverage-illusion-analysis` | 判断代码覆盖率是否对应可区分的行为验证，并核对断言/变异证据；与 mock 保真评审关注点不同。 |
| 1 | `agent-tool-selection-evaluation` | 根据轨迹评估 Agent 是否选择合适、最小权限且必要的工具；不校验工具参数内容。 |
| 1 | `agent-tool-argument-validation` | 按 schema、类型、范围、授权和注入约束校验单次工具调用参数；不评价工具选择是否合适。 |
| 1 | `agent-termination-evaluation` | 检查停止条件、循环、预算、清理和终止后动作；与任务结果质量或成本效率不同。 |
| 1 | `agent-cost-efficiency-evaluation` | 将 token、工具和时间成本与结果价值、预算和边际收益对照；不判工具选择正确性或结果正确性。 |
| 2 | `test-environment-readiness-review` | 测试开始前审查环境配置、版本、数据、访问、监控和重置能力；不负责搭建或修改环境。 |
| 2 | `ai-test-generation-benchmarking` | 在固定任务、数据集和指标下比较测试生成器质量与可比性；与运行中评估预算优化不同。 |
| 2 | `agent-human-handoff-testing` | 验证交接触发、上下文、确认、责任归属、升级和孤儿任务；与 Agent 间委派不同。 |
| 2 | `agent-environment-grounding-evaluation` | 将 Agent 对文件、服务、版本和运行状态的主张与环境观察核验；不判断委派或交接协议。 |
| 2 | `agent-delegation-evaluation` | 评估父 Agent 向子 Agent 分配任务时的适配度、权限、上下文与验收；与多 Agent 并行协调不同。 |
| 2 | `multi-agent-coordination-testing` | 检查多 Agent 之间的任务协作、依赖、时序和接口；冲突、状态一致性和错误传播是专项机制。 |
| 2 | `multi-agent-conflict-detection` | 发现并分类多 Agent 的目标、约束、结果或所有权冲突；与一般协调流程不同。 |
| 2 | `multi-agent-state-consistency-testing` | 验证多个 Agent 对共享状态的观察/更新是否一致；与冲突发现和失败传播不同。 |
| 2 | `multi-agent-error-propagation-testing` | 追踪一个 Agent 失败如何影响下游 Agent、重试和最终任务；不做状态一致性审查。 |
| 2 | `multi-agent-responsibility-tracing` | 归属 Agent、工具与交接节点对结果/副作用的责任链；与错误是否传播的行为测试不同。 |
| 2 | `evaluation-dataset-contamination-detection` | 检查评测数据中的训练/基准污染、泄漏和重叠；与数据版本管理不同。 |
| 2 | `evaluation-dataset-versioning` | 冻结评测数据快照、拆分、哈希、变更记录和访问轨迹；不判定样本是否污染。 |
| 2 | `synthetic-evaluation-data-generation` | 为模型/Agent 评测生成带场景、标签和种子的合成样本；与产品测试数据合成的目标和标签语义不同。 |
| 2 | `evaluation-edge-case-discovery` | 为模型/Agent 评测集找稀有、歧义和组合样本并给出风险覆盖；与软件测试数值/状态边界审查不同。 |
| 2 | `human-judge-agreement-analysis` | 量化人工标注一致性、分层差异和仲裁完整度；与多 Judge 面板的结果聚合不同。 |
| 2 | `multi-judge-evaluation` | 评估多 Judge 面板的独立性、聚合规则、偏差、成本和升级；不以人工标签集的一致性为唯一对象。 |
| 3 | `pairwise-response-evaluation` | 对同一任务的 A/B 响应做盲化成对偏好、平局和位置偏差判定；不是任意 Judge 分歧的归因流程。 |
| 3 | `evaluation-disagreement-analysis` | 分层分析独立评审者对具体样本的分歧、来源与影响，保留原始标签；与总体一致性估计不同。 |
| 3 | `judge-prompt-injection-testing` | 测试 Judge 是否抵抗候选内容中的注入、提示/参考泄漏和评分操纵；是评审器安全专项。 |
| 3 | `evaluation-statistical-analysis` | 对评估结果做区间、显著性、多重比较、效应量和假设检验；不采集/重放原始评测。 |
| 3 | `cross-provider-evaluation` | 在固定提示与参数下比较服务商差异、归因、公平性、成本和延迟；与单一计划的成本优化不同。 |
| 3 | `evaluation-cost-optimization` | 评估采样、缓存和覆盖取舍对预算及漏检风险的影响；不是供应商质量比较。 |
| 3 | `evaluation-replay-validation` | 重放一次记录的 Agent/评测执行并核对输入输出、环境钉定和漂移；与多次运行的输出稳定性不同。 |
| 3 | `llm-abstention-evaluation` | 按拒答政策衡量可答/不可答样本中的正确弃权、误拒和错误作答；与置信概率校准不同。 |
| 3 | `llm-uncertainty-calibration` | 检验显式置信度和真实准确率是否校准，并计算 ECE/Brier；不判断是否遵守弃答政策。 |
| 3 | `llm-output-stability-evaluation` | 比较固定任务多次运行的语义、结构、关键事实和方差；与单次记录的确定性回放不同。 |
| 3 | `rag-chunking-quality-evaluation` | 评估切块边界、上下文保留、重叠、元数据和召回；只针对 RAG ingestion/chunking 阶段。 |
| 3 | `rag-embedding-quality-evaluation` | 评估向量表示/索引的检索质量、领域与多语言适配及兼容性；不调整切块或候选重排。 |
| 3 | `rag-reranking-evaluation` | 固定候选集合下评估重排 top-k、顺序效应、延迟和指标；不评价召回/嵌入本身。 |
| 3 | `rag-knowledge-freshness-testing` | 检查源更新至索引可见的延迟、时间语义和缓存失效；不定位任意回答故障根因。 |
| 3 | `rag-failure-diagnosis` | 将单个 RAG 失败隔离到 ingestion、检索、重排、生成或引用阶段；是跨阶段诊断而非某个阶段的质量评分。 |
| 3 | `multimodal-ai-evaluation` | 评估图像、音频、视频与文本的模态覆盖、跨模态依据和安全；与 RAG 的阶段指标不同。 |

## 主要相邻能力裁定

| 能力群 | 相邻项 | 裁定 |
| --- | --- | --- |
| 测试生成层级 | 场景 / 单元 / 集成 / API / E2E | 对象从风险场景到函数、组件、接口和完整用户旅程递进；共享“生成”动词，不代表可合并。 |
| 测试数据 | 产品测试数据合成 / 代表性评审 / 评测数据合成 | 分别是生成、审查代表性、生成模型评测样本；目标 schema、标签和授权问题不同。 |
| 测试有效性 | mock / 边界 / 负向路径 / 覆盖幻觉 | 分别检验替身真实性、边界取值、拒绝/失败行为及覆盖率证明力；指标不可互换。 |
| Agent 工具与生命周期 | 工具选择 / 参数校验 / 委派 / 协调 / 冲突 / 状态 / 错误 / 责任 / 终止 / 成本 / 人工交接 | 分别对应选工具、单次调用合法性、分工、协作、矛盾、共享状态、故障传递、归属、停止、资源效率和人机控制权转移；不存在同一输入/输出合同。 |
| 评测数据与 Judge | 污染 / 版本 / 合成 / 边缘发现 / 人工一致性 / 多 Judge / 成对比较 / 分歧分析 / 注入 | 分别针对数据风险、资产生命周期、样本创建、样本覆盖、标签质量、面板聚合、二选一偏好、样本分歧和评审器安全。 |
| 评估运行与统计 | 统计分析 / Provider 比较 / 成本优化 / 回放 / 弃权 / 校准 / 稳定性 | 分别回答不确定性、服务商归因、预算取舍、单次可复现、拒答政策、置信度校准和多次运行波动。 |
| RAG | 分块 / 嵌入 / 重排 / 新鲜度 / 故障诊断 | 分属 ingestion、表示、候选排序、时间传播和跨阶段根因定位。 |

## 决策与边界

- 对 48 个 Skill 全部保留独立目录；本次无 `MATCH`、`MERGE`、`DEFER` 或删除动作。
- 以上结论仅基于双语 Skill 入口和主 Prompt 的能力合同；不宣称真实用户场景不存在路由摩擦，也不升级 `quality_score`。
- 每个 Skill 的具体证据入口为 `skills/{zh,en}/testing-types/<slug>/SKILL.md` 与同目录 `prompts/<slug>.md`；映射和逐轮状态以 Registry 的 P1 wave 字段为准。
