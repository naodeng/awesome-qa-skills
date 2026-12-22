<div align="right"><strong>🇨🇳 中文</strong> | <a href="./SKILL_GOVERNANCE_ROADMAP_EN.md">🇬🇧 English</a></div>

# Skill 治理与长期路线图

> 本文是后续治理的上下文入口。既有 `QA_SKILLS_EVOLUTION_ROADMAP.md` 保留已完成版本的历史记录；两者不互相覆盖。

## 治理原则

坚持“先匹配，后增强；先合并，后新增”。稳定物理目录负责兼容性；虚拟 Domain、Matrix、metadata、Workflow 和文档负责发现与治理。

## 执行顺序

1. Phase 0：Inventory、16 个虚拟 Domain、Matching、Lifecycle、Quality Score、最低 Eval 与矩阵。
2. Phase 1：Shift-Left Quality，候选项先通过 Match 后再决定 New/Enhance/Merge。
3. Phase 2：Test Engineering，分离测试方法论与框架/工具 Adapter。
4. Phase 3：Reliability、安全、QE 效能与 AI Native Quality，并复核 Performance 和 AI 既有能力。

## Project 与文档同步

GitHub Project `Awesome QA Skills — Governance & Roadmap` 是执行看板。每张卡必须含目标、范围、非目标、依赖、交付物、验收与关联文档；卡片状态不等同于发布或风险接受。

每次状态变化同步检查：`SKILL_MATRIX.md`、中英文入口 README、Catalog/Graph、Workflow、Eval、`agents/openai.yaml`、安装与贡献文档。未适用项显式标记 `N/A`。

## 当前决策与需求池 · 2026-12-22

以 [v2.3](https://github.com/naodeng/awesome-qa-skills/releases/tag/v2.3) 为已发布基线。[PR #73](https://github.com/naodeng/awesome-qa-skills/pull/73) 已合入 main，`f18de24d` 与 develop `ec0ba6d8` 文件相同。以下迭代为建议顺序。v3.9-RC 是内部治理工作流，沿用[详细任务](V39_RC_FOLLOWUP_PLAN.md)及原 ID。

- **已验证** · [审计](../reviews/2026-12-19-v22-audit-remediation.md) QA-01/02/08/09。安装保护、空匹配和测试收集见 [PR 门禁](https://github.com/naodeng/awesome-qa-skills/actions/runs/51006328353)，Windows 双运行时各 9 项含真实跨盘。[develop 推送](https://github.com/naodeng/awesome-qa-skills/actions/runs/51006325400)触发成功。QA-06/07 的全局作用域和发布入口已复核，CLI 1.11.0 隔离安装后项目列表为空，全局仅 functional-testing，移除后为空。
- **限定范围完成** · QA-03/04/05 见[业务批次](../reviews/2026-12-20-v22-business-eval-batches.md)与[运行索引](../../evidence/skill-quality/2026-12-20-v22-business-batches/luna-max/index.json)。复算 108+20 条选例均 PASS，归档存在且迁移前源包哈希相符。64 次尝试中保留 3 次失败。同模型判分、显式路由只支持选例结论。Claude 路径仍受环境阻塞，当前无需重试。 场景迁移升版后，受影响包的旧记录只作历史证据，需重新执行才能证明现行版本。
- **不再适用** · 旧 CLI 1.7.0 作为当前门禁、W3 全量重跑和由单轮推断稳定率均不纳入计划。暂未发现新增 P0，若可复现丢包、源包改写或错误放行，暂停对应交付，先补失败用例和双语回归。

| ID · 优先级 · 迭代 | 需求、来源及价值 | 状态与依赖 | 范围、验收与测试 |
| --- | --- | --- | --- |
| R01 · P1 · A | M0-03 包内追踪，防止遗漏 | 部分完成，依赖 Registry 与候选核对 | 逐项映射包、prompt、用例和版本，列出未映射与理由，复跑生成视图检查 |
| R02 · P1 · A | W3 判分可信度 | 部分完成，依赖冻结记录与独立审阅者 | 复算 57/61 与 κ，逐项核对分歧，独立性无证据时保留未知 |
| R05/E01 · P1 · A | W1 历史失败去重，减少重复评测 | 部分完成，依赖原始报告 | 按包哈希、语言与失败原因对账，保留旧失败，输出风险样本与排除理由 |
| H01 · P1 · A | QA-04 宿主自然发现，避免误路由 | 已实现但未充分验证，依赖可用宿主 | 每语言隔离安装，同义正例和近邻反例不提示 ID，记录宿主版本、实际选择与未调用证据，错选回归 |
| EV-01 · P1 · A | [题面回放](../../evidence/skill-quality/2026-12-22-rule-echo.json) 1,836 条中 394 条接受回显，涉及 164 个 Skill | 已复现，依赖双语对照 | 排除受影响用例的能力背书。先修 agent-loop-testing 与 agent-context-integrity-testing，拒绝回显与矛盾，接受有据等义输出，同步升版并复测授权用例。其余按机制跟踪 |
| BI-04 · P2 · B | llm-multi-turn-evaluation 超时不同（中 600 秒、英 900 秒） | 原因待澄清，依赖耗时证据 | 对比等价输入，记录合理差异或对齐默认值并复测超时 |
| BI/IS-05 · P2 · B | 本地引用的可移植性 | 六份中文引用副本含本机路径，待核原始来源 | 映射权威来源，替换机器路径，验证独立副本与双语版本 |
| E02/E03 · P1 · B | W1 高风险代表行为 | 待启动，依赖 E01 和授权 | 按机制和语言做定向单轮，记录分母、哈希、失败和缺报告，禁止推广为全套 |
| D01/E04/E05 · P1 · B | 失败修复与判分回归 | 按失败触发，依赖复现 | 同输入先失败再通过，错误答案仍拒绝，正确等义表达通过，重放与模型执行分列 |
| E06/R03/R04 · P1 · B | M6 评分和发布审查 | 部分完成，依赖 R01/R02 与评测对账 | 逐维核对当前证据，缺项保留 PARTIALLY_SCORED，核验 CI、风险与发布决定 |
| S01 · P2 · B | [分发回退](../reviews/2026-12-19-skill-distribution-performance-review.md)影响安装时间 | 探针已实现，上游修复待验证 | 相同来源、版本和网络复测 leaf 与全库，保留 trace、失败和耗时，单列 clone 与安装结果 |
| D02 · P2 · C | W2 八项 MERGE，避免重复目录 | 待决策，依赖 R01 | 每项登记目标或延期理由，仅对获批变更验证双语路由与独立安装 |
| X01 · P3 · C | 外部收录 #62、#68、#72，减少重复工具 | 待澄清，依赖许可与维护证据 | 按[收录指南](../contributing/EXTERNAL_SKILL_SUBMISSION.md)逐项复核来源、许可、重叠与链接，记录接受或拒绝理由，暂缓引入依赖 |

**收尾与依赖** · v2.3 后修复以目标提交质量、CLI、安全与 Windows 检查通过、无未处置 P0、记录限制为收尾条件。A 为下一版核心范围，追踪表、分歧表、风险样本和双语宿主结果齐备后验收，阻塞项不得标通过。B 承接 A 的样本和分歧，按失败闭环并完成 R04 后决定是否发布。C 仅在对应依赖完成后评审，每项有明确决定和必要回归才关闭。版本号及日期待定。

E01/E02 承接早期 API 工具、性能和增强版用例编写与评审的重点样本。D01/E04 区分提示词缺陷与判分过宽或过严，保留有效回归断言，单列未运行的模型用例。

## 历史阶段记录

以下“当前”均指各节所列日期。保留卡片、原计数和当时限制。

## v1.5 已收口（2026-09-20）

`Done`：`v1.5｜迭代｜Skills CLI / Agent Skills Ecosystem Integration` Project 卡已完成，覆盖附件 `awesome-qa-skills-skills-cli-integration-pack (1)` 的 15 份文档：架构与 ADR、可移植兼容契约、仓库变更、CLI 分发、CI 质量门禁、作者体验、迁移、测试、回滚与风险、DoD、实施 Epic A–H、最终目录和 README 变更规范。附件原本提出的 Iteration 0–7、PR slicing、Later 和 Optional 仅作为来源建议；本次按用户要求合并为一个 v1.5 迭代，不再为该集成拆出多个后续迭代卡。

新增 v1.5 后，Project 中原有目标版本按一次顺延处理：原 `v1.5` → `v1.6`、原 `v1.6` → `v1.7`、原 `v1.7` → `v1.8`、原 `v1.8` → `v1.9`。原卡片的主题、优先级和当前状态保留；新卡创建时初始为 `Todo` / `P1` / `v1.5`。这一排期调整不改变 v1.4 历史收口证据，也不把 Project 状态当作发布批准或运行效果证明。

开发与收口已完成（2026-09-20）：该 v1.5 卡当前为 `Done` / `P1` / `v1.5`；顺延后的既有卡片仍保持各自原状态。

2026-09-19 插入排期时，v1.5–v1.9 各有 1/19/15/3/2 张 Todo 卡。开发开始时只有 v1.5 卡 `PVTI_lAHOAHP1as4BjBhVzg7ufKI` 进入 In Progress。该次记录覆盖 324 个包、324 份有效 Eval 文件、135 项通过测试，双语检查零发现，差异检查通过。

## v1.5.1 当前工作项（2026-09-20）

`Done`：新增并完成 `v1.5.1｜迭代｜Skill Evaluation Quality Loop` Project 卡，依据 [Skill Evaluation Design](./SKILL_EVALUATION_DESIGN.md)、[Evaluation Contract](./SKILL_EVALUATION_CONTRACT.md) 与 [Pilot Record](./SKILL_EVALUATION_PILOTS.md) 落地 Skill Engineering Quality Loop。交付包括双语 `skill-quality-review` 与 `skill-evaluation` Meta Skills、证据元数据与状态契约、失败分类、回归用例写入器、`requirements-analysis` / `ui-test-playwright` pilot 记录，以及质量门禁与治理视图同步。

本迭代保持 `skill-up` 为唯一通用 Eval Engine，不新增第二套通用 Eval、Judge、Benchmark 或 Quality Score。静态、结构、评测、运行时和人工复核证据分开记录；未授权真实模型回放、trigger selection 观察、外部目标执行和业务验收仍保持 `NOT_RUN` / `INSUFFICIENT_EVIDENCE`，不由 Project `Done` 状态推断。

## v1.5.2 当前工作项（2026-09-20）

`Done with deferred evidence`：`v1.5.2｜迭代｜Skill Router 与 Evaluation Pilot Hardening` 已将已有 `discover-testing`、Composition 图和 v1.5.1 评测基础连接为一个最小的可发现、可验证、可回归闭环。当前实现包含受验证的 `skill-composition.yaml`、双语生成 Catalog、可独立复制的 Router `reference.md`、五条结构化路线（新功能质量准备、API 交付、变更与回归、性能决策、AI 功能验证）以及 Router Pilot 的双语 Eval/trace 合同。

本工作项不新增物理 Skill，不把 Composition 变成安装依赖，不实现服务端语义路由、自动目标执行、多 Agent 编排，也不新增通用 Eval Engine、Judge、Benchmark runner 或 Quality Score。质量门禁能够验证 Manifest、生成视图、双语结构、`skill.selection` 离线证据和缺失选择时的 `BLOCKED` 边界；真实模型选择、跨模型一致性、目标运行、真实项目 Benchmark、Usage Analytics 和业务路由效果继续保持 `NOT_RUN` / `BLOCKED` / `INSUFFICIENT_EVIDENCE`。`xxx-plus` 到 mode 的迁移留待后续版本。

## v1.6 当前工作项（2026-09-22）

`ACCEPTED_WITH_LIMITATIONS`：v1.6 的四张 Project #4 Match Review 卡（`capacity-planning`、`workload-modeling`、`requirement-change-impact-analysis`、`quality-risk-identification`）已完成项目上下文复核、双语目标 Eval、Registry/Matrix/Matching Register 同步和质量门禁。四条记录继续复用既有目标 Skill，不创建重复目录；固定项目证据为 `naodeng/dsh-qa@6d650cae72be8fc582bc4f47d6ba48e3fc28157d`，详见 [v1.6 Phase 1 项目上下文复核](./PHASE_1_MATCH_REVIEW.md)。

本版本新增 8 个项目上下文 Eval 用例（4 个目标 Skill × 中英文），并保持 `skill-up` 为唯一通用 Eval Engine。静态项目输入、Eval 输出和 Project `Done` 不能证明 Prompt 语义等价、生产运行效果、真实模型一致性、外部目标执行或业务验收；这些状态继续分别保持 `UNASSESSED` / `NOT_RUN` / `NOT_SCORED` / `INCOMPLETE`，除非有对应证据。后续若出现能力差异，应在现有目标 Skill 上开 enhancement/implementation card，不因 Match Review 创建平行目录。

## Phase 0 当前状态（2026-09-16）

`COMPLETED_WITH_LIMITATIONS`：registry 当前逐条覆盖 169 个逻辑双语 Skill 对；每条保留中英文 `SKILL.md`、主 prompt、Eval 结构和 `agents/openai.yaml` 的证据路径，D01–D16 分类源以及 Matrix/Register 均由生成器复现并受质量门禁检查。当前登记 100 个候选条目，每条保留六项证据字段；其中 Phase 0 Prompt Baseline 继续固定在 `554178fe9b93d851ec01388597ceb7996d22bd1c` 的 `awesome-qa-prompt` 提交（详见 [Phase 0 来源登记](./PHASE_0_PROMPT_BASELINE_SOURCES.md)）。候选结论保留 `MATCH` / `MERGE` / `ENHANCE` / `NEW`，`decision_state` 按阶段保留 `REVIEWED_WITH_LIMITATION` / `REVIEWED` / `PROPOSED`；业务语义等价仍需项目需求、Issue/PR 或测试资产复核，不得据此直接创建或修改 Skill。Phase 0 未执行模型、外部测试目标或真实质量评估，因此 Quality Score / Eval 执行仍为 `NOT_SCORED` / `NOT_RUN`；Prompt 语义等价、运行行为与有效性继续为 `UNASSESSED`。

典型映射复核（2026-09-16）已将 20 条路线图关系写入 Registry 的 `match_reviews`，包括 13 条候选映射和 7 条 Existing 自映射；[双语复核视图](./PHASE_0_MATCH_MERGE_REVIEW.md)与 Matrix/Matching Register 均由生成器产生。该复核只固化关系、目标 Skill、证据路径和后续动作，不授权创建重复目录，也不把静态关系记录升级为语义等价、运行效果、模型评测或发布批准。

v1.4 的 35 张 Project 卡由 [Phase 0 收口视图](./PHASE_0_V1_4_CLOSEOUT.md)统一登记；[Deprecation 契约](./DEPRECATION_DECISION_CONTRACT.md)、[双语一致性契约](./BILINGUAL_CONSISTENCY_CONTRACT.md)、[Quality Score/Eval 契约](./QUALITY_SCORE_EVAL_CONTRACT.md)、[Workflow/Eval/安装同步清单](./WORKFLOW_EVAL_INSTALL_SYNC.md)、[Enhancement Sprint](./ENHANCEMENT_SPRINT.md)、[15 步模板](./CANDIDATE_SKILL_15_STEP_TEMPLATE.md)和 [Shift Left 里程碑](./SHIFT_LEFT_MILESTONE.md)分别保留可执行规则。v1.5–v1.9 的当前排期见上方 Project 同步记录；该历史收口不提前执行后续版本。

## Phase 1 当前工作项（2026-09-14）

`ACCEPTED_WITH_DEFERRED_EVAL`：v1.1 第一批五个需求质量 Skill、后续十个质量 Skill 卡片和本批五个测试设计发现 Skill 已完成统一实现范围验收；对应 20 张 Project #4 卡片移至 `Done`。范围、卡片 ID、输入审计约束、证据边界和验收命令见 [Phase 1 需求质量记录](./PHASE_1_REQUIREMENTS_QUALITY.md)。真实模型 Eval 按用户决定延期并保持 `NOT_RUN`，因此不能据此宣称语义效果、质量评分或版本发布完成。

## Phase 3 当前工作项（2026-09-15）

`ACCEPTED_WITH_DEFERRED_EVAL`：v3-v4 Phase 3 的 Batch 1（Reliability + Security）17 张卡片和 Batch 2（Quality Engineering + AI Native）25 张卡片，其 Match、RED 契约、Skill 实现、治理同步和质量门禁交付物均已完成；Project 当前快照显示 42 张卡片为 `Done`。现有 Project 查询不能证明历史上完整经历过 `In Progress → Done`，因此 transition audit 保持 `UNASSESSED`。Batch 2 交付 24 个双语物理 Skill 包，并将 `prompt-regression-testing` 作为 `prompt-testing` 的增强模式，不创建别名目录。真实模型 Eval、外部目标执行、质量分数和业务验收继续保持 `NOT_RUN` / `NOT_SCORED` / `INCOMPLETE`。详见 [v3-v4 Phase 3 记录](./PHASE_3_V3_V4.md)。

## 阶段复盘

每期执行 Coverage、Duplicate、Match、Merge、Enhancement、Eval、Usage 与 Maintenance Review；Review 结论区分已验证、失败、未运行、阻塞和不适用，不能把静态检查写成运行效果。
