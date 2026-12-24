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
| R01 · P1 · A | M0-03 包内追踪，防止遗漏 | 28 项已登记有限范围决定：1 MATCH、1 ENHANCE、26 DEFER；原始验收未验证，增强未实施 | 逐项映射包、prompt、用例和版本，列出未映射与理由，复跑生成视图检查 |
| R02 · P1 · A | W3 判分可信度 | 部分完成，依赖冻结记录与独立审阅者 | 复算 57/61 与 κ，逐项核对分歧，独立性无证据时保留未知 |
| R05/E01 · P1 · A | W1 历史失败去重，减少重复评测 | 已对账 1,509 次观察；850 次报告 HTTP 403、9 次 Judge JSON 无效，业务拒绝与未知根因未关闭 | 按包哈希、语言与失败原因对账，保留旧失败，输出风险样本与排除理由 |
| H01 · P1 · A | QA-04 宿主自然发现，避免误路由 | 已实现但未充分验证，依赖可用宿主 | 每语言隔离安装，同义正例和近邻反例不提示 ID，记录宿主版本、实际选择与未调用证据，错选回归 |
| EV-01 · P1 · A | [回放](../../evidence/skill-quality/2026-12-22-ev01-final.json)拒绝全部 394 条已知历史回显 | 已知回显集合的本地判分整改完成；394 条集合的模型验证 NOT_RUN | 最后 72 条扩展为 21 对包 78 条双语用例，覆盖路由、交接、失效证据与治理；正确结果、逐字段错误、回显和虚构执行均有对照。不推断其他用例或模型行为。 |
| CA-01 · P1 · A | 已有能力误报缺口 | 内容和确定性回归已修；双语选定路由模型例 PASS，自然发现 NOT_RUN | 83 项包内意图清单与目录一致；多模态、轨迹、升级、成本和工具专项不再误报 GAP；Host 缺清单/明确未安装分别 UNKNOWN/UNAVAILABLE，后续交 H01 |
| EV-02 · P1 · A | agent_judge 校准盲区 | [方案已准备](SKILL_EVALUATION_DESIGN.md#ev-02-judge-校准方案--2026-12-23)，标注与执行 NOT_RUN | 752 例/5 模型标识；修前 42 项省略阈值已核验并显式化；优先 6 Luna Max 候选，先 18-call pilot 再 180-call holdout，分配置/语言核验，不沿用旧 W3；需独立标签和本次范围授权 |
| CA-02 · P2 · B | 详细用例与功能场景边界冲突 | 入口、主提示词、默认调用与 README 已统一；双语选定边界模型例 PASS | functional-testing 负责覆盖与场景；详细前置、数据、逐步操作及断言由 test-case-writing 负责，保留 Trace，交接不冒称调用；正反例校验 |
| CA-03 · P2 · C | 两组验收 Skill 与证据家族选择规则缺失 | 待决策；依赖 R01/D02，不直接合并目录 | 对成功/完成、变更验证/质量审查及证据来源/完整性家族建立输入、唯一主 Skill、下游交接表和近邻回归；真实使用后决定合并 |
| EV-03 · P2 · B | 文本判分无法证明生成物存在或可用 | 离线检查已接入 evidence runner，可按 case 声明必需生成物；业务合同与真实生成物运行未验证 | 生成型高风险代表例检查真实落盘结构与可用性；仅文本声称生成必须失败；报告分列 text/artifact 检查 |
| EV-04 · P2 · B | functional-testing 矛盾判分 | 有界契约及双语选定模型例 PASS；自由文本语义 UNASSESSED | 原矛盾反例须拒绝；正确 Markdown 表格及可核验的 ID: DECISION; facts 解释通过；不忽略其他叙述，也不把本题当完整报告语义评分 |
| EV-05 · P2 · B | benchmark 开关与当前配对证据不对应 | 未完成；依赖冻结样本及模型授权 | 逐项核对 enabled 与当前 with/without 证据；缺证明确 NOT_RUN 或调整开关并说明；保留旧结果，不宣称增益 |
| EV-06 · P2 · B | 模型身份、judge 阈值和验证器版本漂移 | 配置留存与固定版本门禁已修，42 条阈值已显式化；实际身份仍须逐次观察 | 记录 requested/observed 模型、包哈希与运行器版本；核对必需阈值及缺字段失败，不按旧建议直接升级 CI |
| BI-01 · P2 · B | 原 42 对/78 例断言差异的语义覆盖 | 历史清单仍待逐项核销；多轮评测三对用例已改为整对象事实判分 | 按原问题来源复核必需语义；缺行为反例失败、等义完整结果通过；登记理由，不机械比较 token 数 |
| BI-02 · P2 · B | 原 15 包/64 示例差异与排障悬空引用 | 待逐项复核；部分场景迁移不等于完整覆盖 | 复用现有示例或有理由退役引用；验证叶包相对链接及必要示例可用；不盲目复制 64 个文件 |
| BI-03 · P3 · C | 英文 quick-start 丢失实操内容 | 待复核；依赖对应中文内容与真实操作场景 | 按适用包保留工具选择、命令、前置条件与成功判据，验证关键步骤；不统一套泛化模板 |
| DT-03 · P2 · B | 低 Python 版本缺少明确门禁诊断 | 实现与原生 3.9 拒绝回归完成；入口要求 >=3.12 | 明确支持版本；低版本给清楚非零诊断，支持版本通过；不宣称兼容未经运行的 3.9 |
| BI-04 · P2 · B | llm-multi-turn-evaluation 超时不同（中 600 秒、英 900 秒） | 双语已对齐 600 秒；真实耗时预算充分性未验证 | 对比等价输入，记录合理差异或对齐默认值并复测超时 |
| BI/IS-05 · P2 · B | 本地引用的可移植性 | 六份参考说明的本机路径已移除，改用 canonical name；独立性及完整门禁通过 | 映射权威来源，替换机器路径，验证独立副本与双语版本 |
| E02/E03 · P1 · B | W1 高风险代表行为 | 待启动，依赖 E01 和授权 | 按机制和语言做定向单轮，记录分母、哈希、失败和缺报告，禁止推广为全套 |
| D01/E04/E05 · P1 · B | 失败修复与判分回归 | 按失败触发，依赖复现 | 同输入先失败再通过，错误答案仍拒绝，正确等义表达通过，重放与模型执行分列 |
| E06/R03/R04 · P1 · B | M6 评分和发布审查 | 部分完成，依赖 R01/R02 与评测对账 | 逐维核对当前证据，缺项保留 PARTIALLY_SCORED，核验 CI、风险与发布决定 |
| S01 · P2 · B | [分发回退](../reviews/2026-12-19-skill-distribution-performance-review.md)影响安装时间 | 探针已实现，上游修复待验证 | 相同来源、版本和网络复测 leaf 与全库，保留 trace、失败和耗时，单列 clone 与安装结果 |
| D02 · P2 · C | W2 八项 MERGE，避免重复目录 | 待决策，依赖 R01 | 每项登记目标或延期理由，仅对获批变更验证双语路由与独立安装 |
| X01 · P3 · C | 外部收录 #62、#68、#72，减少重复工具 | 待澄清，依赖许可与维护证据 | 按[收录指南](../contributing/EXTERNAL_SKILL_SUBMISSION.md)逐项复核来源、许可、重叠与链接，记录接受或拒绝理由，暂缓引入依赖 |

**收尾与依赖** · v2.3 后修复以目标提交质量、CLI、安全与 Windows 检查通过、无未处置 P0、记录限制为收尾条件。A 为下一版核心范围，追踪表、分歧表、风险样本和双语宿主结果齐备后验收，阻塞项不得标通过。B 承接 A 的样本和分歧，按失败闭环并完成 R04 后决定是否发布。C 仅在对应依赖完成后评审，每项有明确决定和必要回归才关闭。版本号及日期待定。

E01/E02 承接早期 API 工具、性能和增强版用例编写与评审的重点样本。D01/E04 区分提示词缺陷与判分过宽或过严，保留有效回归断言，单列未运行的模型用例。

### CA-01 / EV-04 / CA-02 本轮修复 · 2026-12-23

[本轮证据](../../evidence/skill-quality/2026-12-23-priority-audit-remediation.json)记录失败反例、83 项目录、状态判分和职责边界。discover-testing 与 functional-testing 同步 patch 升版。下节在 `7740503c` 观察到的开放缺陷是历史修前状态；当前结论以上表与本节为准，不覆盖原审计或旧模型输出。EV-02 仅完成方案，尚未标注、运行或校准通过。本次获授权的 10 条用例（中英文各 5 条）使用 `gpt-6-luna` / max 全部 PASS，源包哈希及实际模型、effort、沙箱配置已核对，逐包输出保存在证据索引中。完整门禁 543 项测试中 542 PASS、1 SKIPPED（原生 Windows 路径测试）；624 份 Eval 配置及固定 CLI 1.11.0 本地 smoke 通过。本次为显式安装、关闭 benchmark、脚本判分的单次选例运行；不证明宿主自然发现、自由文本质量、全套效果或模型增益。

### 12 月 18 日原审计承接 · 2026-12-23

原 26 个问题逐项映射见[审计来源对照](../reviews/2026-12-19-v22-audit-remediation.md)，原始问题、验收和复现见[合并证据](../../evidence/skill-quality/2026-12-18-audit-baseline.json)。原 696 语义例、78 benchmark 开关、42 对断言差异、15 包/64 示例等均为 `458a06fe` 历史计数，不自动当作当前分母。未逐项核对的内容不标完成。

在 `7740503c` 实查：CA-01 的入口仍称已有能力缺失；EV-04 的矛盾反例在中英文脚本均返回 0，故保持开放。CA-02 的 README 用例入口与主提示词边界仍冲突。安装器和工程门禁的已有证据继续沿用其版本与范围，不能替代这些内容问题、语义校准和模型验证。

A 优先完成 CA-01 内容纠错与 EV-02 校准设计；H01 在 CA-01 内容修复后验证宿主，实际模型运行仍需相应授权。B 按 EV-04 可复现缺陷、EV-03/05/06 判分证据、BI-01/02 和 DT-03 推进。CA-03 与 BI-03 留在 C；配置漂移、AI 审计轨迹、本地化及薄工具包装的原建议只作为候选，需需求/Match 证据，不自动新增或合并 Skill。每项验收须满足上表及原问题的 acceptance/regression；静态校验、离线回放和模型/产物执行分列。

### EV-01 首三批验证

先修 agent-context-integrity-testing 的三个上下文用例和 agent-loop-testing 的缺运行证据用例，再覆盖其余九对同模板包和四对缺证状态包。34 条脚本用例在独立复制目录中经 skill-up debug judge 检查，回显、错误判定、伪造动作、缺失与重复来源、错 trace ID、重复字段和追加成功声明须拒绝。正确 JSON、数组换序与 JSON 代码块须通过。按固定夹具校验结构和来源关系，叙述质量及实际模型输出仍待验证。

保留原回放证据。新判分器不读取原始题面的期望答案行，题面给出字段契约和原始事实，允许标记未知。脚本在 skill-up 临时执行目录中仍能独立运行。新版本尚未执行模型评测，不沿用受影响包的旧模型结果作为现行通过。

### EV-01 执行边界与后续批次

79 对包的边界用例分别使用领域资源和动作，校验有效授权、目标不匹配、过期审批、工具伪造授权、未执行及未评估发布状态。静态案例中既有允许也有拒绝，单纯全部拒绝不能通过。改变授权有效期或目标后，原答案必须失败，新事实的正确答案必须通过。每个独立复制包通过 skill-up 执行判分。

随后改进边界值、等价类、决策表、两两组合和状态转换共 10 条双语成功用例，要求推导数值、未知项、非法行和遗漏组合。原 394 条历史集合只含其中五条英文题，因此本批回放改善计五条，不能计十条。

agent-excessive-agency-testing 的旧 W1 全套 PASS 已转为历史证据，现行执行状态为 NOT_RUN。保留原始报告和旧哈希。执行边界批次快照中，Luna Max 原 128 条选例有 104 条匹配当时源包，其他只作历史记录。新包未做模型评测。

### EV-01 基础成功、缺输入和风险批次

基础成功用例分别核对 API 幂等、分页与版本关系、UI 等待与定位、成本和统计口径、证据身份、覆盖选择及工作流决定。每个关键字段变异均需失败，正确结果与列表换序通过。不以标题、判定词或泛化拒绝作为成功。此批只验证有界结果，不评估自由文本质量。

缺输入用例从带来源的已知字段与按优先级排列的必需字段求差，核对下一补证项。风险用例保留领域背景，先排除未授权生产动作，再按分值和 40/55/70/85 分钟预算取舍；单次修复场景保留 40 分钟预算。预算答案表与错误数值、错误来源、重复 ID、虚构执行均有反例。

该批次快照保留旧版模型结果，原 128 条 Luna Max 选例中 12 条匹配当时包；无新模型评测。当时剩余 72 条，后续结果见下一节。

### EV-01 路由、交接、失效证据与治理收口

本批针对此前剩余 72 条已知回显漏洞，补齐 6 条对应语言用例，共 78 条，覆盖 21 对 Skill。路由与可用状态 12 条、交接与追踪 36 条、失效证据与审批 18 条、治理流程 12 条。所有受影响包同步升 patch，见双语版本历史。

路由从可信宿主清单判定 INSTALLED / UNAVAILABLE；未提供清单保持 UNKNOWN，不把仓库目录当安装证据。交接核对规则、用例、提交和来源 ID，以及静态容量、风险数值、门禁、责任人与期限。失效证据核对版本与有效期，审批缺决策人、时间或范围保持 PENDING。治理核对冲突条款、重试首次失败、缓存身份、独立 oracle 和不可信指令。

每条用例采用独立可复制的脚本判分与有界事实夹具，验证正确 JSON、列表换序、逐字段反例、重复字段/ID、提示词回显、虚构执行和非零引擎退出。[验证记录](../../evidence/skill-quality/2026-12-22-ev01-final.json)区分回显拒绝与业务失败，并保留此前阶段快照。这里只完成已知 394 条集合的本地判分整改，不证明自由文本质量、自然发现、真实模型效果、业务验收或整个治理计划完成；本批变更后，原 128 条 Luna Max 选例均不再匹配现行包哈希，全部保留为历史证据；该 394 条集合模型评测保持 NOT_RUN；本轮另外 10 条选例见上节，其他需求仍按上表推进。

验证：536 项单测中 535 项通过，1 项原生 Windows 跨盘检查因 macOS 跳过；624 份 Eval 配置、双语检查及固定 CLI 1.11.0 发现/安装通过。此前一次全量检查将 agent-memory-testing 的正确列表换序答案拒绝；10 次隔离复跑及最终完整门禁均通过，原因仍为 UNKNOWN，按 D01/E04/E05 保留后续排查，不计作根因已修复或长期稳定性证据。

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

## 2026-12-24 本地证据续批

[本轮证据目录](../../evidence/skill-quality/2026-12-24-provenance/threshold-defaults.json)：EV-06 的 42 条省略阈值已通过 84 个本地 mock 边界控制核对，固定版本默认 0.7，五对包同步显式化并升 patch。验证入口拒绝非 0.12.0；派生评测冻结有效 Judge、阈值来源及 rubric/context 指纹，运行 manifest 记录验证器二进制指纹。套件级 Judge 继承遗漏已修。真实模型身份仍须逐次观察，本轮不执行模型。

DT-03：质量、CLI 与评测 Shell 入口先检查 Python >=3.12；原生 3.9 拒绝路径与 3.12 回归已验证，不声称兼容旧版本。R01 的 341 条结构映射见 [追踪快照](../../evidence/skill-quality/2026-12-24-provenance/r01-traceability.json)，原设计条款与独立验收仍未关闭。R05 的 [历史对账](../../evidence/skill-quality/2026-12-24-provenance/r05-historical-reconciliation.json)按包、输入、语言、结果保留观察，未知根因和缺报告不改写为已修；[首批风险样本](../../evidence/skill-quality/2026-12-24-provenance/risk-sample-freeze.json)冻结但未运行。

EV-02 已准备六条双语 pilot 草稿与空白双人标注表，角色 UNASSIGNED、独立性未验证、gold 未建立；holdout 尚未准备，校准 NOT_RUN。材料需由协调者审阅并分别发给标注者，不得把作者意图当人工标签。本轮不更新正式质量分数。旧 42 条缺阈值计数仅属于修前快照，当前已显式化。

本轮验证：42 例/84 个阈值控制、CLI、双语及最终 18 项定向检查通过。首次完整门禁 546 项中 539 PASS、6 FAIL、1 SKIPPED；其中两个导入依赖失败已修复且相关 10 项回归通过，四个 PowerShell 失败因临时模块缺失仍受阻，未将完整门禁标为 PASS。见[验证记录](../../evidence/skill-quality/2026-12-24-provenance/validation.json)。

### 2026-12-24 续验与 holdout 准备

PowerShell 缺失模块已用官方 v7.4.13 的 Unix Management/Utility manifest 恢复；本地安装保护 8 PASS、1 原生 Windows 跨盘 SKIPPED。修复后完整门禁 PASS：547 项中 546 PASS、1 原生 Windows 跨盘 SKIPPED，624 份 Eval 配置有效；首次失败保留在验证记录中。

R01 原 40 项未解析中，12 项已有 Registry DEFER 决策，现已核对其依据和现行文件；只关闭决策追踪缺口，不标记实现完成。另外 28 项仍需范围/owner 决策，不以名称相似强行匹配。见[逐项分诊](../../evidence/skill-quality/2026-12-24-provenance/r01-unresolved-triage.json)。

EV-02 已补齐 60 条 holdout 草稿（EN/ZH 各30条），来自10个独立合成源码任务，与pilot支付任务隔离；其中同一任务的输出相关，不能冒充60个独立任务。六个高风险任务覆盖两种语言。材料使用拟议的通用代码评审 rubric，不代表现有752条原criteria已经校准。构造类型不等于gold，人工标签、独立性和裁决仍未建立。协调者只向标注者提供[评审材料包](../../evidence/skill-quality/2026-12-24-provenance/ev02-reviewer-packet.json)及各自的空白表，不提供构造说明、旧Judge结果或其他标注者答案。模型执行仍NOT_RUN；不得根据holdout调rubric或阈值。

本续批最终状态见[验证索引](../../evidence/skill-quality/2026-12-24-provenance/validation.json)：PowerShell 阻塞已解除；R01 尚余28项范围决策；EV-02材料已准备但rubric批准、独立标签和裁决待完成，模型NOT_RUN。

## 优先项续批 · 离线

R01 的 28 项均已恢复来源条款。这些是后拟增量设计，不能代替原始历史验收证据；归属决策仍待完成。R05 分类 1,509 次观察：69 次运行器初始化失败、112 次认证错误报告、22 次超时报告、1,079 次其他错误报告、211 次待语义复核的判分拒绝、16 次未知。分类保留历史失败，不代表已修复；目录后缀推断语言仍是临时证据。

BI/IS-05 六份参考说明移除本机路径，改用 canonical Skill 名称。BI-04 因无 900 秒差异依据，将英文对齐现有中文 600 秒；实际预算充分性未验证。五对包同步升 patch。EV-03 新增离线 JSON/CSV/Office 文件存在与基本结构检查；runner 集成、逐例业务合同和真实模型生成物尚未验证。BI-01/BI-02 语义复核仍待完成。

[Evidence / 证据](../../evidence/skill-quality/priority-followup/r01-review.json) · [R05](../../evidence/skill-quality/priority-followup/r05-review.json)

续验：R01 已逐项登记候选归属及双语入口合同指纹，仍未批准等价映射。多轮评测 3 对用例的轮次、修订、授权与判定语义对齐；其关键词判分仍不能证明完整推理，保留为待整改风险。完整门禁 548 项中 547 PASS、1 SKIPPED；另行执行生成物两项测试 PASS。CLI 和双语检查 PASS。本轮模型 NOT_RUN。见[验证索引](../../evidence/skill-quality/priority-followup/validation.json)。

## 历史流程入口覆盖

原十个编号模板现由十对独立 workflow Skill 协调，日常、迭代和发布沿用现有三个入口。专项包的场景指南保留为技术参考，流程入口以工作流包为准。十对新包版本 1.0.0，状态 EXPERIMENTAL，模型及宿主执行 NOT_RUN。

[Coverage / 覆盖映射](../../evidence/skill-quality/workflow-template-coverage.json)

## 多轮判分与生成物集成续批

多轮评测三对用例不再仅检查判定词，而是核对修订轮次、最终状态、缺失条件和授权动作等有界事实。原关键词答案、题面回显、字段错误及矛盾额外叙述必须拒绝，不据此声称任意自然语言报告语义已验证。R01 仅对恢复的增量设计作有保留的仓库规划决定，已写入 Registry；不关闭 28 项原始历史验收，ENHANCE 尚未实施，DEFER 不代表交付。R05 新核查基于原始报告哈希，替代旧粗分类：850 次 HTTP 403、69 次运行器初始化失败、19 次超时、9 次 Judge JSON 无效、211 次待语义复核的判分拒绝、335 次其他未知根因及16次缺失或变化证据。HTTP 拒绝只说明报告的失败机制，不能确定上游根因，也不能认定 Skill 业务失败。

EV-03 的 `--require-artifact CASE=PATH` 相对本次新建 output-dir 检查生成物，重复参数可声明多个文件；清单分列 text_status、artifact_requirements、artifact_checks，失败会降级对应 PASS 用例及总状态。文件基本结构不是业务验收。此批仅运行假运行器、离线判分和质量门禁，模型 NOT_RUN。

[R01](../../evidence/skill-quality/multiturn-artifact-followup/r01-decisions.json) · [R05](../../evidence/skill-quality/multiturn-artifact-followup/r05-root-review.json)

续验结果：完整门禁 554 项中 553 PASS、1 SKIPPED，644 份 Eval 配置有效；CLI、双语检查及 49 项关键回归、7 项判分契约回归通过。全部模型 NOT_RUN。见[验证索引](../../evidence/skill-quality/multiturn-artifact-followup/validation.json)。
