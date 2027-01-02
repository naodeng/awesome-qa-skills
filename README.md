<div align="right"><strong>🇨🇳中文</strong> | <strong><a href="./README_EN.md">🇬🇧English</a></strong></div>

# Awesome QA Skills

为 Codex、Cursor、Claude Code 等 AI 工具提供 **317 对中英文测试技能**。可以单独安装一个 Skill 解决当前任务，也可以用工作流组织从需求评审到上线验证的测试活动。

[快速开始](#快速开始) · [按任务选择](#按任务查找-skill) · [典型工作流](#典型工作流) · [全部技能](#完整技能目录) · [社区推荐](#社区推荐的外部-skills) · [安装指南](scripts/INSTALL_SKILLS.md)

<p align="center"><img src="social-preview.jpg" width="520" alt="Awesome QA Skills 双语软件测试技能库"></p>

## 快速开始

推荐用 `npx skills`。需要 Node.js 和 `npx`。按所需语言选择下面一条命令。

### 安装一个中文 Skill

```bash
npx skills add https://github.com/naodeng/awesome-qa-skills/tree/main/skills/zh --skill functional-testing
```

### 安装一个英文 Skill

```bash
npx skills add naodeng/awesome-qa-skills --skill functional-testing
```

同一目标只选一种语言。按提示选择当前项目和使用的 AI 工具，然后在项目目录运行 `npx skills list`，确认列表中有 `functional-testing`。全局安装请用 `npx skills list -g`。

更多工具、语言和安装方式见[安装说明](scripts/INSTALL_SKILLS.md)。

### 第一次使用

在刚才选择的工具中输入：

> 请使用 functional-testing 检查登录功能。需求是连续输错密码 5 次后锁定 10 分钟。请给出边界检查、预期结果和待确认的问题。只做设计，不执行测试。

示例输出节选：

| 检查点 | 预期或待确认项 |
| --- | --- |
| 连续输错 4 次 | 尚未达到锁定阈值 |
| 连续输错第 5 次 | 触发锁定，记录开始时间 |
| 锁定后第 9 分钟输入正确密码 | 仍处于锁定期 |
| 锁定满 10 分钟 | 确认解锁方式和计时边界，再确定断言 |

这是测试设计示例。实际通过与否需要运行记录。

## 为什么使用 Awesome QA Skills

- **从手头的材料开始。** 给出需求、代码变更或缺陷记录，按任务选择测试方法和交付物。
- **只安装需要的部分。** 单个包自带执行说明和相关资源，跨阶段工作流说明何时交接给其他角色。
- **让结论可复查。** 区分计划、已执行检查和缺失证据，明确哪些风险仍需人工判断。

## 按任务查找 Skill

表中的 Skill 名称是中英文共用的 canonical name。想看全部 Skill 和用途，打开[完整技能目录](docs/catalog/skills-index.md)。

| 你要做什么 | 可以从这些 Skill 开始 |
| --- | --- |
| 分析需求、制定测试策略 | [需求分析](skills/zh/testing-types/requirements-analysis/) · [验收标准评审](skills/zh/testing-types/acceptance-criteria-review/) · [测试策略](skills/zh/testing-types/test-strategy/) · [一页纸测试策略](skills/zh/testing-types/one-page-test-strategy/) |
| 编写或评审测试用例 | [测试用例编写](skills/zh/testing-types/test-case-writing/) · [测试用例评审](skills/zh/testing-types/test-case-reviewer/) |
| 导入或检索已有测试用例 | [测试用例导入](skills/zh/testing-types/test-case-importer/) · [测试用例检索](skills/zh/testing-types/test-case-retrieval/) |
| 测试 API 或浏览器 UI | [API 测试](skills/zh/testing-types/api-testing/) · [Playwright UI 自动化测试](skills/zh/testing-types/ui-test-playwright/) |
| 根据代码变更选择回归范围 | [回归测试选择](skills/zh/testing-types/regression-test-selection/) |
| 设计性能测试或使用 k6 | [性能测试](skills/zh/testing-types/performance-testing/) · [k6 性能测试](skills/zh/testing-types/performance-test-k6/) |
| 检查安全风险或 Prompt 注入 | [安全测试](skills/zh/testing-types/security-testing/) · [Prompt 注入测试](skills/zh/testing-types/prompt-injection-testing/) |
| 评估 LLM 或 AI Agent | [LLM 测试](skills/zh/testing-types/llm-testing/) · [AI Agent 测试](skills/zh/testing-types/ai-agent-testing/) |
| 以 TDD 开发并记录测试证据 | [TDD 质量工作流](skills/zh/testing-workflows/tdd-quality-workflow/) |
| 做发布前检查或上线后验证 | [发布测试工作流](skills/zh/testing-workflows/release-testing-workflow/) · [生产验证](skills/zh/testing-types/production-verification/) |

不确定从哪里开始？使用[测试技能路由](skills/zh/testing-workflows/discover-testing/)。

## 使用方式

如果 AI 工具支持 Agent Skills 自动发现，可以直接用自然语言描述任务；也可以按 canonical name 安装或调用对应 Skill。

| 你可以这样说 | 推荐入口 |
| --- | --- |
| “帮我为用户登录功能生成测试用例” | `test-case-writing` |
| “检查这个 REST API 的错误、幂等和分页场景” | `api-testing` |
| “发布前应该做哪些回归和 Go/No-Go 检查？” | `release-testing-workflow` |
| “根据当前变更选择最小风险回归集” | `regression-test-selection` |
| “评估这个 LLM 功能的行为和安全边界” | `llm-testing`、`prompt-injection-testing` |

不确定从哪里开始时，使用路由 Skill `discover-testing`。支持 `@skill` 显式调用语法的工具可以这样写：

```text
@skill discover-testing
我要做一次发布前回归，应该先选哪些检查？
```

## 典型工作流

例如，团队要给登录功能增加失败锁定规则。先明确锁定和解锁的条件，再根据执行证据决定下一步。下图展示一种协作方式，各步骤需要单独确认执行状态。

```mermaid
flowchart TD
    A[需求与验收条件] --> B[风险与用例设计]
    B --> C[执行并记录证据]
    C --> D{发现缺陷？}
    D -->|是| E[复现与修复验证]
    E --> F[变更影响与回归]
    D -->|否| F
    F --> G[发布评估与人工决策]
    G -->|批准上线后| H[生产验证]
```

| 场景与入口 | 提供什么 | 重点检查 | 交付物 |
| --- | --- | --- | --- |
| [新功能](skills/zh/testing-workflows/new-feature-testing-workflow/) | 登录规则和验收条件 | 第 4 次与第 5 次失败、锁定到期 | 场景清单、待确认规则 |
| [修复验证](skills/zh/testing-workflows/bug-fix-verification-workflow/) | 提前解锁的复现步骤、新旧构建 | 对比修复前后行为 | 复现证据、修复结论 |
| [回归](skills/zh/testing-workflows/regression-testing-workflow/) | 计数器变更和受影响入口 | 登录、重试及密码重置是否相互影响 | 回归集、未测范围 |
| [发布](skills/zh/testing-workflows/release-testing-workflow/) | 批准范围、测试结果、回滚方案 | 必发项、排除项和遗留风险 | Go/No-Go 建议、上线后检查项 |

## 项目包含什么

[![License: PolyForm Noncommercial 1.0.0](https://img.shields.io/badge/License-PolyForm%20Noncommercial%201.0.0-blue.svg)](./LICENSE)
[![Skills](https://img.shields.io/badge/skills-634%20(zh%2Ben)-0A7EA4)](./docs/catalog/skills-index.md)
[![Workflows](https://img.shields.io/badge/workflows-25-informational)](./skills/zh/testing-workflows/)
[![Testing types](https://img.shields.io/badge/testing%20types-286-informational)](./skills/zh/testing-types/)
[![Skill engineering](https://img.shields.io/badge/skill%20engineering-6-informational)](./skills/zh/skill-engineering/)
[![skills.sh](https://skills.sh/b/naodeng/awesome-qa-skills)](https://skills.sh/naodeng/awesome-qa-skills)

**最新发布：** [Latest](https://github.com/naodeng/awesome-qa-skills/releases/latest) · **在线目录：** [中文 Skill 目录](https://inaodeng.com/zh-cn/qaskills/)

每种语言有 **317 个 Skill**，中英文合计 **634 个 Skill 目录**：

| 类别 | 数量 | 覆盖范围 |
| --- | ---: | --- |
| 测试工作流 | 25 / 语言 | 路由、需求到测试、PR 审查、变更回归、迭代与发布流程、质量视角 |
| 测试类型 | 286 / 语言 | 需求与策略、用例、功能/API/UI、回归、性能、安全、生产质量、AI/LLM/Agent 测试 |
| Skill Engineering | 6 / 语言 | Skill 质量审查、评测、变更验证与文案审查 |

每个 Skill 都是可独立安装的目录，包含 `SKILL.md`、主提示词和工具元数据；部分 Skill 还提供示例、模板、脚本和评测用例。

[完整技能目录](docs/catalog/skills-index.md) · [中文技能](skills/zh/README.md) · [技能关系图](docs/catalog/skills-graph.md)

`ai-assisted-testing` 用于借助 AI 完成测试。测试 AI 产品本身时，请从目录中的 AI Native QA Skills 选择专项技能。

### 四层 QA 能力体系

四层按要解决的问题划分。工作流负责串联阶段，Skill Engineering 用于维护技能包。

| 能力层 | 适用问题 | 推荐入口 |
| --- | --- | --- |
| Core QA 基础质量 | 需求是否可测？哪些业务边界容易遗漏？ | [需求分析](skills/zh/testing-types/requirements-analysis/) |
| Engineering QA 质量工程 | 如何把检查落到接口、UI 或自动化脚本？ | [API 测试](skills/zh/testing-types/api-testing/) |
| Production Quality 生产质量 | 上线后怎样确认关键路径仍正常？ | [生产验证](skills/zh/testing-types/production-verification/) |
| AI Native QA AI 原生质量 | 如何评估模型回答、Agent 行为和工具使用？ | [Agent 测试](skills/zh/testing-types/ai-agent-testing/) |

## 完整技能目录

展开分类查看用途。点击名称打开中文包，复制名称用于 `--skill`。[双语索引](docs/catalog/skills-index.md)提供中英文入口。

<!-- BEGIN generated skill catalog -->

<details>
<summary><strong>跨阶段工作流</strong> (25)</summary>

**需求发现与分析**

| Skill | 主要用途 |
| --- | --- |
| [`discover-testing`](skills/zh/testing-workflows/discover-testing/) <!-- data-skill:discover-testing --> | 在执行前根据需求、阶段和风险选择合适的测试 Skill。 |
| [`requirement-to-test`](skills/zh/testing-workflows/requirement-to-test/) <!-- data-skill:requirement-to-test --> | 串联需求质量、可测试性、策略、用例设计与需求追踪。 |
| [`product-quality-perspective`](skills/zh/testing-workflows/product-quality-perspective/) <!-- data-skill:product-quality-perspective --> | 从产品视角在需求、策略、评审、用例和报告阶段识别用户价值、业务规则、验收与风险。 |
| [`qa-quality-perspective`](skills/zh/testing-workflows/qa-quality-perspective/) <!-- data-skill:qa-quality-perspective --> | 在质量各阶段基于证据评估可测试性、风险驱动覆盖、缺陷风险与质量结论边界。 |
| [`ux-quality-perspective`](skills/zh/testing-workflows/ux-quality-perspective/) <!-- data-skill:ux-quality-perspective --> | 以 UX 视角在质量阶段识别信息架构、交互状态、一致性、响应式与无障碍风险。 |
| [`technical-quality-perspective`](skills/zh/testing-workflows/technical-quality-perspective/) <!-- data-skill:technical-quality-perspective --> | 在指定交付阶段基于证据输出技术质量发现。 |

**开发与迭代**

| Skill | 主要用途 |
| --- | --- |
| [`daily-testing-workflow`](skills/zh/testing-workflows/daily-testing-workflow/) <!-- data-skill:daily-testing-workflow --> | 安排当日测试、执行跟踪、缺陷报告和收尾交接。 |
| [`sprint-testing-workflow`](skills/zh/testing-workflows/sprint-testing-workflow/) <!-- data-skill:sprint-testing-workflow --> | 安排从迭代计划到评审和复盘的测试工作。 |
| [`tdd-quality-workflow`](skills/zh/testing-workflows/tdd-quality-workflow/) <!-- data-skill:tdd-quality-workflow --> | 按 Red、Green、Refactor 记录可核对的测试与质量证据。 |
| [`project-delivery-perspective`](skills/zh/testing-workflows/project-delivery-perspective/) <!-- data-skill:project-delivery-perspective --> | 在支持的策略与报告评审阶段记录带来源的交付约束和行动，不改变质量事实。 |
| [`pr-quality-review`](skills/zh/testing-workflows/pr-quality-review/) <!-- data-skill:pr-quality-review --> | 汇总代码审查、测试影响、测试有效性和证据门禁。 |
| [`change-to-regression`](skills/zh/testing-workflows/change-to-regression/) <!-- data-skill:change-to-regression --> | 编码前生成回归护栏，或从已实现变更推导回归范围和未覆盖风险。 |

**发布与综合**

| Skill | 主要用途 |
| --- | --- |
| [`release-testing-workflow`](skills/zh/testing-workflows/release-testing-workflow/) <!-- data-skill:release-testing-workflow --> | 核对发布范围、质量证据和回滚准备，给出上线建议及发布后监控计划。 |
| [`ai-feature-release-workflow`](skills/zh/testing-workflows/ai-feature-release-workflow/) <!-- data-skill:ai-feature-release-workflow --> | 连接 AI 评测门禁、灰度/影子、线上质量观察与回滚准备。 |
| [`multi-role-quality-synthesis`](skills/zh/testing-workflows/multi-role-quality-synthesis/) <!-- data-skill:multi-role-quality-synthesis --> | 将同一阶段的多角色报告合并为保留来源、分歧和质量边界的可追溯汇总 |

**专项流程**

| Skill | 主要用途 |
| --- | --- |
| [`new-feature-testing-workflow`](skills/zh/testing-workflows/new-feature-testing-workflow/) <!-- data-skill:new-feature-testing-workflow --> | 从需求和验收条件确定测试范围，汇总执行证据与发布风险。 |
| [`bug-fix-verification-workflow`](skills/zh/testing-workflows/bug-fix-verification-workflow/) <!-- data-skill:bug-fix-verification-workflow --> | 复现原缺陷，对照修复前后的结果，检查受影响的相邻功能。 |
| [`regression-testing-workflow`](skills/zh/testing-workflows/regression-testing-workflow/) <!-- data-skill:regression-testing-workflow --> | 分析变更影响，选择回归集，汇总失败、未测范围和剩余风险。 |
| [`api-testing-workflow`](skills/zh/testing-workflows/api-testing-workflow/) <!-- data-skill:api-testing-workflow --> | 从接口合同选择正反例，核对响应与业务状态，整理可复查的证据。 |
| [`exploratory-testing-workflow`](skills/zh/testing-workflows/exploratory-testing-workflow/) <!-- data-skill:exploratory-testing-workflow --> | 围绕风险制定探索章程，记录会话发现和下一轮探索方向。 |
| [`performance-testing-workflow`](skills/zh/testing-workflows/performance-testing-workflow/) <!-- data-skill:performance-testing-workflow --> | 明确负载模型和指标门槛，对照基线分析瓶颈与容量风险。 |
| [`security-testing-workflow`](skills/zh/testing-workflows/security-testing-workflow/) <!-- data-skill:security-testing-workflow --> | 确认授权边界，按风险安排安全检查，跟踪修复和复验结果。 |
| [`mobile-testing-workflow`](skills/zh/testing-workflows/mobile-testing-workflow/) <!-- data-skill:mobile-testing-workflow --> | 按设备、系统和网络条件选择场景，汇总兼容性证据与覆盖缺口。 |
| [`e2e-testing-workflow`](skills/zh/testing-workflows/e2e-testing-workflow/) <!-- data-skill:e2e-testing-workflow --> | 选择关键用户旅程，准备数据和环境，核对跨系统结果与清理情况。 |
| [`automation-development-workflow`](skills/zh/testing-workflows/automation-development-workflow/) <!-- data-skill:automation-development-workflow --> | 评估自动化候选，设计脚本与断言，规划持续集成和维护交接。 |

</details>

<details>
<summary><strong>Core QA Skills — 基础质量能力</strong> (53)</summary>

**需求发现与分析**

| Skill | 主要用途 |
| --- | --- |
| [`requirements-analysis`](skills/zh/testing-types/requirements-analysis/) <!-- data-skill:requirements-analysis --> | 在测试设计前识别需求测试点、边界、依赖和风险。 |
| [`requirements-analysis-plus`](skills/zh/testing-types/requirements-analysis-plus/) <!-- data-skill:requirements-analysis-plus --> | 解析多种需求文档并输出结构化的需求分析。 |

**方案设计与测试策略**

| Skill | 主要用途 |
| --- | --- |
| [`test-strategy`](skills/zh/testing-types/test-strategy/) <!-- data-skill:test-strategy --> | 定义测试范围、方法、资源、风险和质量门禁。 |
| [`one-page-test-strategy`](skills/zh/testing-types/one-page-test-strategy/) <!-- data-skill:one-page-test-strategy --> | 一页呈现七阶段生命周期、功能/性能/安全、测试象限、精益分层与迭代反馈。 |
| [`test-strategy-plus`](skills/zh/testing-types/test-strategy-plus/) <!-- data-skill:test-strategy-plus --> | 结合需求、分析、技术与计划文档编写结构化测试策略。 |
| [`test-strategy-review`](skills/zh/testing-types/test-strategy-review/) <!-- data-skill:test-strategy-review --> | 基于证据评审测试策略，区分阻塞项与条件项并给出 Human 待决的 AI 建议 |

**测试设计与准备**

| Skill | 主要用途 |
| --- | --- |
| [`test-case-writing`](skills/zh/testing-types/test-case-writing/) <!-- data-skill:test-case-writing --> | 编写覆盖正常、异常和边界场景的高质量测试用例。 |
| [`test-case-importer`](skills/zh/testing-types/test-case-importer/) <!-- data-skill:test-case-importer --> | 将已有用例映射为可追溯的导入预览，并在写入前确认目标与字段。 |
| [`test-case-retrieval`](skills/zh/testing-types/test-case-retrieval/) <!-- data-skill:test-case-retrieval --> | 从可访问的测试资产中查找带来源 ID 和匹配理由的候选用例。 |
| [`testcase-writer-plus`](skills/zh/testing-types/testcase-writer-plus/) <!-- data-skill:testcase-writer-plus --> | 根据需求与分析产物编写结构化用例。 |
| [`test-case-reviewer`](skills/zh/testing-types/test-case-reviewer/) <!-- data-skill:test-case-reviewer --> | 评审测试用例的完整性、清晰度、可维护性和遗漏场景。 |
| [`test-case-reviewer-plus`](skills/zh/testing-types/test-case-reviewer-plus/) <!-- data-skill:test-case-reviewer-plus --> | 对照需求与策略评审用例，输出结构化问题清单。 |
| [`decision-table-testing`](skills/zh/testing-types/decision-table-testing/) <!-- data-skill:decision-table-testing --> | 将条件、规则、动作和结果整理为可审计的规则组合。 |
| [`state-transition-testing`](skills/zh/testing-types/state-transition-testing/) <!-- data-skill:state-transition-testing --> | 从状态、事件、迁移和非法路径设计可追溯测试。 |
| [`boundary-value-testing`](skills/zh/testing-types/boundary-value-testing/) <!-- data-skill:boundary-value-testing --> | 基于边界模型选择最小且高风险的边界测试集。 |
| [`equivalence-partitioning`](skills/zh/testing-types/equivalence-partitioning/) <!-- data-skill:equivalence-partitioning --> | 将输入空间划分为可解释、可覆盖的等价类。 |
| [`pairwise-testing`](skills/zh/testing-types/pairwise-testing/) <!-- data-skill:pairwise-testing --> | 用成对交互覆盖控制多参数组合爆炸。 |
| [`combinatorial-testing`](skills/zh/testing-types/combinatorial-testing/) <!-- data-skill:combinatorial-testing --> | 根据交互强度和风险选择组合覆盖策略。 |
| [`model-based-testing`](skills/zh/testing-types/model-based-testing/) <!-- data-skill:model-based-testing --> | 从状态、流程或行为模型派生可追溯测试。 |
| [`property-based-testing`](skills/zh/testing-types/property-based-testing/) <!-- data-skill:property-based-testing --> | 用不变量、生成策略和收缩规则验证属性。 |
| [`metamorphic-testing`](skills/zh/testing-types/metamorphic-testing/) <!-- data-skill:metamorphic-testing --> | 在缺少可靠预言机时用输入变换和关系断言验证结果。 |
| [`test-obligation-extraction`](skills/zh/testing-types/test-obligation-extraction/) <!-- data-skill:test-obligation-extraction --> | 把需求、验收标准和业务规则拆成可独立判定、可追溯的测试义务。 |
| [`test-oracle-design`](skills/zh/testing-types/test-oracle-design/) <!-- data-skill:test-oracle-design --> | 为测试义务定义独立判定依据、可观察后置条件、反例与盲区。 |
| [`fake-test-detection`](skills/zh/testing-types/fake-test-detection/) <!-- data-skill:fake-test-detection --> | 静态识别空测试、跳过、恒真断言、异常吞噬与只断言 mock 等假绿模式。 |
| [`test-oracle-validation`](skills/zh/testing-types/test-oracle-validation/) <!-- data-skill:test-oracle-validation --> | 验证 Oracle 来自权威依据、能检出目标故障且无误判。 |
| [`test-implementation-coupling-review`](skills/zh/testing-types/test-implementation-coupling-review/) <!-- data-skill:test-implementation-coupling-review --> | 识别测试对内部实现、Mock 与结构的过度耦合。 |
| [`test-mock-effectiveness-analysis`](skills/zh/testing-types/test-mock-effectiveness-analysis/) <!-- data-skill:test-mock-effectiveness-analysis --> | 评估 Mock 保真度、契约漂移与过度 Mock 风险。 |
| [`test-data-representativeness-review`](skills/zh/testing-types/test-data-representativeness-review/) <!-- data-skill:test-data-representativeness-review --> | 评审样本与总体、分层、边界和偏差的代表性。 |
| [`test-case-semantic-deduplication`](skills/zh/testing-types/test-case-semantic-deduplication/) <!-- data-skill:test-case-semantic-deduplication --> | 按语义合并重复用例并保留唯一义务覆盖。 |
| [`test-boundary-coverage-review`](skills/zh/testing-types/test-boundary-coverage-review/) <!-- data-skill:test-boundary-coverage-review --> | 检查上下界、邻点与最大值加一等边界缺口。 |
| [`test-negative-path-effectiveness`](skills/zh/testing-types/test-negative-path-effectiveness/) <!-- data-skill:test-negative-path-effectiveness --> | 评估无效输入、失败、权限与恢复路径的检出能力。 |
| [`test-coverage-illusion-analysis`](skills/zh/testing-types/test-coverage-illusion-analysis/) <!-- data-skill:test-coverage-illusion-analysis --> | 识别弱断言、不可达路径与 Mock 造成的覆盖幻觉。 |

**测试执行与分析**

| Skill | 主要用途 |
| --- | --- |
| [`functional-testing`](skills/zh/testing-types/functional-testing/) <!-- data-skill:functional-testing --> | 按业务流程、界面和数据风险设计测试覆盖与验证点。逐步用例交给 test-case-writing。 |
| [`api-testing`](skills/zh/testing-types/api-testing/) <!-- data-skill:api-testing --> | 为 REST、GraphQL 或 gRPC 接口设计 API 测试方案或用例。 |
| [`manual-testing`](skills/zh/testing-types/manual-testing/) <!-- data-skill:manual-testing --> | 使用章程、启发式方法和会话记录规划手动或探索性测试。 |
| [`mobile-testing`](skills/zh/testing-types/mobile-testing/) <!-- data-skill:mobile-testing --> | 覆盖功能、兼容性、性能、网络和安全的 iOS/Android 测试。 |
| [`accessibility-testing`](skills/zh/testing-types/accessibility-testing/) <!-- data-skill:accessibility-testing --> | 按 WCAG、键盘导航和辅助技术场景设计可访问性测试。 |
| [`security-testing`](skills/zh/testing-types/security-testing/) <!-- data-skill:security-testing --> | 围绕 OWASP 风险、漏洞扫描和渗透场景设计安全测试。 |
| [`test-execution-evidence-collection`](skills/zh/testing-types/test-execution-evidence-collection/) <!-- data-skill:test-execution-evidence-collection --> | 定义命令、退出码、产物哈希与运行身份的采集清单。 |
| [`test-result-provenance-review`](skills/zh/testing-types/test-result-provenance-review/) <!-- data-skill:test-result-provenance-review --> | 核验产物是否属于被主张的 commit、run、环境与时间。 |
| [`test-evidence-integrity-review`](skills/zh/testing-types/test-evidence-integrity-review/) <!-- data-skill:test-evidence-integrity-review --> | 核验主张背后的证据链是否完整、一致、未被篡改。 |
| [`ai-test-failure-triage`](skills/zh/testing-types/ai-test-failure-triage/) <!-- data-skill:ai-test-failure-triage --> | 在修复前把失败归因到产品、测试、环境、数据或偶发。 |
| [`ai-test-repair`](skills/zh/testing-types/ai-test-repair/) <!-- data-skill:ai-test-repair --> | 为测试侧失败提出最小、保持 Oracle 的修复建议。 |
| [`test-repair-validation`](skills/zh/testing-types/test-repair-validation/) <!-- data-skill:test-repair-validation --> | 独立核验修复是否解决根因、未削弱测试。 |
| [`self-healing-test-review`](skills/zh/testing-types/self-healing-test-review/) <!-- data-skill:self-healing-test-review --> | 评审自动修复是否掩盖产品缺陷或扩大范围。 |
| [`contract-drift-analysis`](skills/zh/testing-types/contract-drift-analysis/) <!-- data-skill:contract-drift-analysis --> | 检测生产者/消费者 schema 与版本漂移及兼容性。 |
| [`business-workflow-testing`](skills/zh/testing-types/business-workflow-testing/) <!-- data-skill:business-workflow-testing --> | 覆盖端到端业务路径、角色、状态、审批与异常。 |
| [`cross-system-e2e-testing`](skills/zh/testing-types/cross-system-e2e-testing/) <!-- data-skill:cross-system-e2e-testing --> | 覆盖多系统契约、身份、数据交接、时序与补偿。 |
| [`distributed-transaction-testing`](skills/zh/testing-types/distributed-transaction-testing/) <!-- data-skill:distributed-transaction-testing --> | 覆盖 saga/2PC/outbox、重试、幂等与补偿失败。 |
| [`business-state-consistency-testing`](skills/zh/testing-types/business-state-consistency-testing/) <!-- data-skill:business-state-consistency-testing --> | 验证状态机、不变量、并发迁移与对账。 |

**发布、缺陷与报告**

| Skill | 主要用途 |
| --- | --- |
| [`bug-reporting`](skills/zh/testing-types/bug-reporting/) <!-- data-skill:bug-reporting --> | 编写包含复现步骤、环境信息和证据的清晰缺陷报告。 |
| [`test-reporting`](skills/zh/testing-types/test-reporting/) <!-- data-skill:test-reporting --> | 汇总测试状态与风险。AI 评测结论需附模型、Prompt、数据集、judge、run、采样、token 成本及执行状态。 |
| [`test-report-review`](skills/zh/testing-types/test-report-review/) <!-- data-skill:test-report-review --> | 核对测试与 AI 评测的来源版本、run ID 和原始证据，发现冲突后保留 Human 待决建议。 |

</details>

<details>
<summary><strong>Engineering QA Skills — 质量工程能力</strong> (146)</summary>

**需求与质量左移**

| Skill | 主要用途 |
| --- | --- |
| [`acceptance-criteria-review`](skills/zh/testing-types/acceptance-criteria-review/) <!-- data-skill:acceptance-criteria-review --> | 评审验收标准的可验证性与缺口 |
| [`requirement-gap-analysis`](skills/zh/testing-types/requirement-gap-analysis/) <!-- data-skill:requirement-gap-analysis --> | 识别需求信息缺口、冲突与影响 |
| [`quality-risk-analysis`](skills/zh/testing-types/quality-risk-analysis/) <!-- data-skill:quality-risk-analysis --> | 基于证据识别并排序质量风险 |
| [`testability-analysis`](skills/zh/testing-types/testability-analysis/) <!-- data-skill:testability-analysis --> | 评估需求或设计的可测试性与阻碍 |
| [`requirement-quality-review`](skills/zh/testing-types/requirement-quality-review/) <!-- data-skill:requirement-quality-review --> | 在测试设计前，从完整性、清晰度、可验证性、可行性、范围和证据质量评审需求 |
| [`requirement-ambiguity-analysis`](skills/zh/testing-types/requirement-ambiguity-analysis/) <!-- data-skill:requirement-ambiguity-analysis --> | 识别角色、对象、条件、数量、时间、状态和验收语句中的歧义 |
| [`requirement-consistency-analysis`](skills/zh/testing-types/requirement-consistency-analysis/) <!-- data-skill:requirement-consistency-analysis --> | 比较跨来源术语、标识、格式、状态、规则和行为的一致性 |
| [`requirement-conflict-detection`](skills/zh/testing-types/requirement-conflict-detection/) <!-- data-skill:requirement-conflict-detection --> | 识别同一适用范围内互斥的需求规则并保留 Human 决策边界 |
| [`requirement-traceability-analysis`](skills/zh/testing-types/requirement-traceability-analysis/) <!-- data-skill:requirement-traceability-analysis --> | 建立需求与验收、设计、代码、测试、缺陷和证据的双向追踪 |
| [`business-rule-extraction`](skills/zh/testing-types/business-rule-extraction/) <!-- data-skill:business-rule-extraction --> | 从需求、政策和流程材料中提取有来源、有范围、有例外的业务规则 |
| [`technical-design-quality-review`](skills/zh/testing-types/technical-design-quality-review/) <!-- data-skill:technical-design-quality-review --> | 从边界、失败、数据、安全、性能和可运维性评审技术设计 |
| [`api-design-quality-review`](skills/zh/testing-types/api-design-quality-review/) <!-- data-skill:api-design-quality-review --> | 评审 API 契约、错误、认证、幂等、分页、版本和消费者影响 |
| [`database-design-quality-review`](skills/zh/testing-types/database-design-quality-review/) <!-- data-skill:database-design-quality-review --> | 评审模型、约束、索引、生命周期、并发、迁移和恢复设计 |
| [`observability-design-review`](skills/zh/testing-types/observability-design-review/) <!-- data-skill:observability-design-review --> | 评审信号、维度、语义、告警、隐私、基数、采样和保留策略 |
| [`error-handling-design-review`](skills/zh/testing-types/error-handling-design-review/) <!-- data-skill:error-handling-design-review --> | 评审失败模式、重试、降级、传播、一致性和遥测设计 |
| [`test-scope-analysis`](skills/zh/testing-types/test-scope-analysis/) <!-- data-skill:test-scope-analysis --> | 基于目标、风险、依赖和证据明确测试纳入、排除与深度 |
| [`test-gap-analysis`](skills/zh/testing-types/test-gap-analysis/) <!-- data-skill:test-gap-analysis --> | 从需求、风险、变更、缺陷和测试证据中发现未被充分保护的测试义务 |
| [`risk-based-testing`](skills/zh/testing-types/risk-based-testing/) <!-- data-skill:risk-based-testing --> | 将风险证据转换为测试优先级、方法、深度和范围取舍 |
| [`edge-case-discovery`](skills/zh/testing-types/edge-case-discovery/) <!-- data-skill:edge-case-discovery --> | 从需求、状态、时间、资源和平台证据中发现边界候选 |
| [`negative-scenario-discovery`](skills/zh/testing-types/negative-scenario-discovery/) <!-- data-skill:negative-scenario-discovery --> | 从产品证据中发现非法、拒绝、失败、降级和恢复候选 |

**Reliability and Security — 可靠性与安全**

| Skill | 主要用途 |
| --- | --- |
| [`reliability-testing`](skills/zh/testing-types/reliability-testing/) <!-- data-skill:reliability-testing --> | 围绕可靠性目标、故障模式和证据准备形成分析候选。 |
| [`resilience-testing`](skills/zh/testing-types/resilience-testing/) <!-- data-skill:resilience-testing --> | 分析降级、韧性和有限恢复证据。 |
| [`chaos-testing`](skills/zh/testing-types/chaos-testing/) <!-- data-skill:chaos-testing --> | 设计受控故障注入假设和安全边界。 |
| [`failover-testing`](skills/zh/testing-types/failover-testing/) <!-- data-skill:failover-testing --> | 识别主备切换路径、触发条件和恢复证据。 |
| [`recovery-testing`](skills/zh/testing-types/recovery-testing/) <!-- data-skill:recovery-testing --> | 定义恢复目标、证据缺口和验证准备。 |
| [`retry-testing`](skills/zh/testing-types/retry-testing/) <!-- data-skill:retry-testing --> | 分析重试安全、幂等、退避和耗尽行为。 |
| [`timeout-testing`](skills/zh/testing-types/timeout-testing/) <!-- data-skill:timeout-testing --> | 分析超时预算、取消和下游边界。 |
| [`circuit-breaker-testing`](skills/zh/testing-types/circuit-breaker-testing/) <!-- data-skill:circuit-breaker-testing --> | 分析熔断器状态、降级和恢复证据。 |
| [`dependency-failure-testing`](skills/zh/testing-types/dependency-failure-testing/) <!-- data-skill:dependency-failure-testing --> | 分类依赖故障并审查隔离与兜底证据。 |
| [`disaster-recovery-testing`](skills/zh/testing-types/disaster-recovery-testing/) <!-- data-skill:disaster-recovery-testing --> | 记录灾备目标、Runbook 和恢复验证准备。 |
| [`authentication-testing`](skills/zh/testing-types/authentication-testing/) <!-- data-skill:authentication-testing --> | 审查身份凭证、生命周期和认证失败证据。 |
| [`authorization-testing`](skills/zh/testing-types/authorization-testing/) <!-- data-skill:authorization-testing --> | 审查主体、资源、动作和权限边界决策。 |
| [`session-security-testing`](skills/zh/testing-types/session-security-testing/) <!-- data-skill:session-security-testing --> | 审查会话生命周期、固定、过期和撤销风险。 |
| [`api-security-testing`](skills/zh/testing-types/api-security-testing/) <!-- data-skill:api-security-testing --> | 审查 API 攻击面和安全契约边界。 |
| [`security-requirement-review`](skills/zh/testing-types/security-requirement-review/) <!-- data-skill:security-requirement-review --> | 审查安全需求的可追踪性和可测试性。 |
| [`threat-modeling`](skills/zh/testing-types/threat-modeling/) <!-- data-skill:threat-modeling --> | 建立资产、信任边界、威胁和缓解模型。 |
| [`secrets-exposure-review`](skills/zh/testing-types/secrets-exposure-review/) <!-- data-skill:secrets-exposure-review --> | 审查敏感信息位置、生命周期和暴露证据。 |

**质量工程与效能**

| Skill | 主要用途 |
| --- | --- |
| [`quality-gate-design`](skills/zh/testing-types/quality-gate-design/) <!-- data-skill:quality-gate-design --> | 定义有证据的通过、阻塞、升级和例外规则 |
| [`quality-metrics-design`](skills/zh/testing-types/quality-metrics-design/) <!-- data-skill:quality-metrics-design --> | 定义指标、分子分母、数据源、时效和解释边界 |
| [`quality-dashboard-design`](skills/zh/testing-types/quality-dashboard-design/) <!-- data-skill:quality-dashboard-design --> | 设计决策问题、面板、钻取、刷新和告警语义 |
| [`quality-debt-analysis`](skills/zh/testing-types/quality-debt-analysis/) <!-- data-skill:quality-debt-analysis --> | 盘点质量债务来源、影响、年龄、所有人和偿还权衡 |
| [`quality-maturity-assessment`](skills/zh/testing-types/quality-maturity-assessment/) <!-- data-skill:quality-maturity-assessment --> | 用证据锚点评估质量实践成熟度和改进缺口 |
| [`test-effectiveness-analysis`](skills/zh/testing-types/test-effectiveness-analysis/) <!-- data-skill:test-effectiveness-analysis --> | 分析测试信号、风险覆盖、漏检限制和验证计划 |
| [`evaluation-strategy-design`](skills/zh/testing-types/evaluation-strategy-design/) <!-- data-skill:evaluation-strategy-design --> | 按风险分层选择确定性断言、模型评测与人工复核，明确停止条件。 |
| [`evaluation-dataset-design`](skills/zh/testing-types/evaluation-dataset-design/) <!-- data-skill:evaluation-dataset-design --> | 定义采样框、分层配额、开发/留出划分与数据卡。 |
| [`golden-dataset-construction`](skills/zh/testing-types/golden-dataset-construction/) <!-- data-skill:golden-dataset-construction --> | 双人标注、仲裁并冻结答案与来源。 |
| [`evaluation-rubric-design`](skills/zh/testing-types/evaluation-rubric-design/) <!-- data-skill:evaluation-rubric-design --> | 定义互斥等级、可观察锚点、硬失败与弃权。 |
| [`evaluation-metric-design`](skills/zh/testing-types/evaluation-metric-design/) <!-- data-skill:evaluation-metric-design --> | 定义分子分母、方向、聚合与缺失处理。 |
| [`evaluation-dataset-quality-review`](skills/zh/testing-types/evaluation-dataset-quality-review/) <!-- data-skill:evaluation-dataset-quality-review --> | 检查重复、泄漏、标签、敏感性与来源。 |
| [`evaluation-coverage-analysis`](skills/zh/testing-types/evaluation-coverage-analysis/) <!-- data-skill:evaluation-coverage-analysis --> | 计算义务覆盖、缺口、未知与分层风险。 |
| [`production-trace-to-eval`](skills/zh/testing-types/production-trace-to-eval/) <!-- data-skill:production-trace-to-eval --> | 脱敏提取生产轨迹并重建可复现评测场景。 |
| [`llm-judge-design`](skills/zh/testing-types/llm-judge-design/) <!-- data-skill:llm-judge-design --> | 设计隔离输入、结构化评分、依据引用与弃权。 |
| [`llm-judge-calibration`](skills/zh/testing-types/llm-judge-calibration/) <!-- data-skill:llm-judge-calibration --> | 用独立校准集计算混淆矩阵、分层误差与弃权率。 |
| [`llm-judge-bias-analysis`](skills/zh/testing-types/llm-judge-bias-analysis/) <!-- data-skill:llm-judge-bias-analysis --> | 用受控成对样本检测位置、长度、自我偏好等偏差。 |
| [`llm-judge-reliability-evaluation`](skills/zh/testing-types/llm-judge-reliability-evaluation/) <!-- data-skill:llm-judge-reliability-evaluation --> | 评估重复运行一致性、方差、失败与弃权稳定性。 |
| [`evaluation-harness-design`](skills/zh/testing-types/evaluation-harness-design/) <!-- data-skill:evaluation-harness-design --> | 设计 runner、隔离重置、超时、日志与错误分类。 |
| [`evaluation-baseline-management`](skills/zh/testing-types/evaluation-baseline-management/) <!-- data-skill:evaluation-baseline-management --> | 冻结经批准的基线 manifest、指标、结果与审批。 |
| [`automation-roi-analysis`](skills/zh/testing-types/automation-roi-analysis/) <!-- data-skill:automation-roi-analysis --> | 比较自动化建设、运行、维护成本与收益假设 |
| [`testing-bottleneck-analysis`](skills/zh/testing-types/testing-bottleneck-analysis/) <!-- data-skill:testing-bottleneck-analysis --> | 定位测试等待、依赖、容量、交接和约束证据 |
| [`quality-friction-analysis`](skills/zh/testing-types/quality-friction-analysis/) <!-- data-skill:quality-friction-analysis --> | 分析交付各环节阻力、有效质量控制、AI 验证成本与改进成效 |
| [`regression-optimization`](skills/zh/testing-types/regression-optimization/) <!-- data-skill:regression-optimization --> | 在风险、反馈时间、并行、缓存和维护之间优化回归范围 |
| [`ci-test-optimization`](skills/zh/testing-types/ci-test-optimization/) <!-- data-skill:ci-test-optimization --> | 优化 CI 阶段、反馈、波动、资源、缓存和分片 |
| [`test-runtime-optimization`](skills/zh/testing-types/test-runtime-optimization/) <!-- data-skill:test-runtime-optimization --> | 基于剖析和基线优化慢测试、初始化、清理、并行和隔离 |
| [`test-maintenance-cost-analysis`](skills/zh/testing-types/test-maintenance-cost-analysis/) <!-- data-skill:test-maintenance-cost-analysis --> | 分析变更频率、修复工时、波动成本、所有权和可维护性 |
| [`quality-productivity-metrics`](skills/zh/testing-types/quality-productivity-metrics/) <!-- data-skill:quality-productivity-metrics --> | 定义质量与交付生产力指标并保留归因和操纵边界 |
| [`evaluation-regression-analysis`](skills/zh/testing-types/evaluation-regression-analysis/) <!-- data-skill:evaluation-regression-analysis --> | 对比基线识别指标与分层回归，区分噪声和发布影响。 |
| [`evaluation-failure-taxonomy`](skills/zh/testing-types/evaluation-failure-taxonomy/) <!-- data-skill:evaluation-failure-taxonomy --> | 用固定分类法归类失败、计数、定级并保留未分类项。 |
| [`evaluation-result-variance-analysis`](skills/zh/testing-types/evaluation-result-variance-analysis/) <!-- data-skill:evaluation-result-variance-analysis --> | 重复运行、分布、置信区间与不稳定样本分析。 |
| [`cross-model-evaluation`](skills/zh/testing-types/cross-model-evaluation/) <!-- data-skill:cross-model-evaluation --> | 在固定条件下比较模型质量、成本、延迟与公平性。 |
| [`evaluation-gate-design`](skills/zh/testing-types/evaluation-gate-design/) <!-- data-skill:evaluation-gate-design --> | 设计阻断/建议阈值、豁免、证据要求和人工审批。 |
| [`evaluation-reproducibility-review`](skills/zh/testing-types/evaluation-reproducibility-review/) <!-- data-skill:evaluation-reproducibility-review --> | 核验 manifest、版本、环境、种子与独立重跑证据。 |
| [`test-evidence-traceability`](skills/zh/testing-types/test-evidence-traceability/) <!-- data-skill:test-evidence-traceability --> | 建立声明→测试→运行→产物→来源的可追踪映射。 |
| [`quality-evidence-integrity-review`](skills/zh/testing-types/quality-evidence-integrity-review/) <!-- data-skill:quality-evidence-integrity-review --> | 评审聚合质量证据的来源、篡改、完整性与授权。 |
| [`evaluation-dataset-contamination-detection`](skills/zh/testing-types/evaluation-dataset-contamination-detection/) <!-- data-skill:evaluation-dataset-contamination-detection --> | 检测训练/评测泄漏、基准重叠与近重复。 |
| [`evaluation-dataset-versioning`](skills/zh/testing-types/evaluation-dataset-versioning/) <!-- data-skill:evaluation-dataset-versioning --> | 冻结不可变版本、哈希、划分、变更日志与访问。 |
| [`synthetic-evaluation-data-generation`](skills/zh/testing-types/synthetic-evaluation-data-generation/) <!-- data-skill:synthetic-evaluation-data-generation --> | 生成有代表性、隐私安全、可复现的合成评估数据。 |
| [`evaluation-edge-case-discovery`](skills/zh/testing-types/evaluation-edge-case-discovery/) <!-- data-skill:evaluation-edge-case-discovery --> | 发现边界、稀有与歧义用例并评估风险。 |
| [`human-judge-agreement-analysis`](skills/zh/testing-types/human-judge-agreement-analysis/) <!-- data-skill:human-judge-agreement-analysis --> | 分析人工评分一致性、仲裁与分歧影响。 |
| [`multi-judge-evaluation`](skills/zh/testing-types/multi-judge-evaluation/) <!-- data-skill:multi-judge-evaluation --> | 设计多 Judge 面板、聚合、分歧与升级。 |
| [`pairwise-response-evaluation`](skills/zh/testing-types/pairwise-response-evaluation/) <!-- data-skill:pairwise-response-evaluation --> | 控制顺序/平局/标准后比较成对响应并给出证据。 |
| [`evaluation-disagreement-analysis`](skills/zh/testing-types/evaluation-disagreement-analysis/) <!-- data-skill:evaluation-disagreement-analysis --> | 分析评分者/Judge 分歧、分层、仲裁与影响。 |
| [`evaluation-statistical-analysis`](skills/zh/testing-types/evaluation-statistical-analysis/) <!-- data-skill:evaluation-statistical-analysis --> | 使用置信区间、显著性、效应量与假设检查评估结论。 |
| [`cross-provider-evaluation`](skills/zh/testing-types/cross-provider-evaluation/) <!-- data-skill:cross-provider-evaluation --> | 在固定配置下比较不同 Provider 的质量、成本与延迟。 |
| [`evaluation-cost-optimization`](skills/zh/testing-types/evaluation-cost-optimization/) <!-- data-skill:evaluation-cost-optimization --> | 在覆盖与预算约束下优化抽样、缓存与 Judge 成本。 |
| [`evaluation-replay-validation`](skills/zh/testing-types/evaluation-replay-validation/) <!-- data-skill:evaluation-replay-validation --> | 用录制输入输出验证回放确定性、环境与漂移。 |

**开发与持续集成**

| Skill | 主要用途 |
| --- | --- |
| [`code-review`](skills/zh/testing-types/code-review/) <!-- data-skill:code-review --> | 对 PR 或 Diff 进行风险驱动的代码审查，输出 P0/P1/P2 问题与可执行修复建议。 |
| [`ai-generated-code-review`](skills/zh/testing-types/ai-generated-code-review/) <!-- data-skill:ai-generated-code-review --> | 评审 Agent 编写的生产代码、依赖真实性、测试与 CI 完整性及来源证据。 |
| [`change-impact-analysis`](skills/zh/testing-types/change-impact-analysis/) <!-- data-skill:change-impact-analysis --> | 分析变更的质量影响范围与风险 |
| [`pr-test-impact-analysis`](skills/zh/testing-types/pr-test-impact-analysis/) <!-- data-skill:pr-test-impact-analysis --> | 从 PR 或 Diff 分析测试影响，并把逐用例预测与实际运行证据分开。 |
| [`api-contract-testing`](skills/zh/testing-types/api-contract-testing/) <!-- data-skill:api-contract-testing --> | 验证 API 契约兼容性与变更风险 |
| [`automation-testing`](skills/zh/testing-types/automation-testing/) <!-- data-skill:automation-testing --> | 使用 POM、数据驱动或 BDD 等模式设计自动化测试方案。 |
| [`api-schema-validation`](skills/zh/testing-types/api-schema-validation/) <!-- data-skill:api-schema-validation --> | 将 API Schema 与请求、响应和版本证据进行可追溯比对。 |
| [`api-negative-testing`](skills/zh/testing-types/api-negative-testing/) <!-- data-skill:api-negative-testing --> | 从契约和错误证据设计非法输入、拒绝与降级候选。 |
| [`api-idempotency-testing`](skills/zh/testing-types/api-idempotency-testing/) <!-- data-skill:api-idempotency-testing --> | 围绕重复请求、重试、幂等键和副作用设计验证候选。 |
| [`api-pagination-testing`](skills/zh/testing-types/api-pagination-testing/) <!-- data-skill:api-pagination-testing --> | 根据分页、排序和数据集证据识别边界、连续性和一致性风险。 |
| [`api-rate-limit-testing`](skills/zh/testing-types/api-rate-limit-testing/) <!-- data-skill:api-rate-limit-testing --> | 根据配额、窗口、突发和恢复证据设计限流候选。 |
| [`api-version-compatibility-testing`](skills/zh/testing-types/api-version-compatibility-testing/) <!-- data-skill:api-version-compatibility-testing --> | 从版本契约、旧客户端和弃用证据评估兼容性风险。 |
| [`api-error-contract-testing`](skills/zh/testing-types/api-error-contract-testing/) <!-- data-skill:api-error-contract-testing --> | 评审错误状态码、错误码、字段结构和脱敏行为的一致性。 |
| [`ai-code-change-verification`](skills/zh/testing-types/ai-code-change-verification/) <!-- data-skill:ai-code-change-verification --> | 核验变更意图、diff 范围、测试真实性与隐藏回归。 |
| [`agent-generated-pr-validation`](skills/zh/testing-types/agent-generated-pr-validation/) <!-- data-skill:agent-generated-pr-validation --> | 核验生成 PR 的描述、diff、关联 issue、测试与范围。 |
| [`ai-bugfix-verification`](skills/zh/testing-types/ai-bugfix-verification/) <!-- data-skill:ai-bugfix-verification --> | 核验修复前失败、修复后通过、回归与根因。 |
| [`ai-generated-code-verification`](skills/zh/testing-types/ai-generated-code-verification/) <!-- data-skill:ai-generated-code-verification --> | 验证生成代码的来源、许可、安全、测试与范围。 |

**测试数据与自动化实现**

| Skill | 主要用途 |
| --- | --- |
| [`test-data-requirement-analysis`](skills/zh/testing-types/test-data-requirement-analysis/) <!-- data-skill:test-data-requirement-analysis --> | 在测试设计或数据生成前分析实体、关系、隐私、生命周期、初始化、清理和阻塞项 |
| [`test-data-generation`](skills/zh/testing-types/test-data-generation/) <!-- data-skill:test-data-generation --> | 设计安全且具代表性的测试数据 |
| [`api-test-bruno`](skills/zh/testing-types/api-test-bruno/) <!-- data-skill:api-test-bruno --> | 解析多格式 API 定义，生成可执行回归的 Bruno 集合。 |
| [`api-test-postman`](skills/zh/testing-types/api-test-postman/) <!-- data-skill:api-test-postman --> | 设计 Postman 集合、环境、脚本和可用 Newman 执行的 API 回归方案。 |
| [`api-test-pytest`](skills/zh/testing-types/api-test-pytest/) <!-- data-skill:api-test-pytest --> | 解析多格式 API 定义并生成 Pytest 接口自动化方案。 |
| [`api-test-restassure`](skills/zh/testing-types/api-test-restassure/) <!-- data-skill:api-test-restassure --> | 解析多格式 API 定义并生成 Rest Assured Java 测试类。 |
| [`api-test-supertest`](skills/zh/testing-types/api-test-supertest/) <!-- data-skill:api-test-supertest --> | 解析多格式 API 定义并生成可执行的 Supertest 脚本。 |
| [`ui-test-selenium`](skills/zh/testing-types/ui-test-selenium/) <!-- data-skill:ui-test-selenium --> | 设计 Selenium WebDriver UI 自动化方案，覆盖稳定定位、等待、Page Object、Grid 和 CI 执行。 |
| [`ui-test-playwright`](skills/zh/testing-types/ui-test-playwright/) <!-- data-skill:ui-test-playwright --> | 设计 Playwright Test 套件，覆盖 fixtures、projects、trace、截图、API+UI 组合和 CI 报告。 |
| [`ui-test-testcafe`](skills/zh/testing-types/ui-test-testcafe/) <!-- data-skill:ui-test-testcafe --> | 设计 TestCafe UI 自动化方案，覆盖 fixture、selector、role、浏览器矩阵和报告。 |
| [`ui-test-cypress`](skills/zh/testing-types/ui-test-cypress/) <!-- data-skill:ui-test-cypress --> | 设计 Cypress e2e 与组件测试方案，覆盖 commands、fixtures、网络桩和 CI 报告。 |
| [`ui-test-puppeteer`](skills/zh/testing-types/ui-test-puppeteer/) <!-- data-skill:ui-test-puppeteer --> | 设计 Puppeteer 自动化方案，覆盖 Chromium 检查、截图、PDF、网络拦截和 CDP 场景。 |
| [`ui-test-webdriverio`](skills/zh/testing-types/ui-test-webdriverio/) <!-- data-skill:ui-test-webdriverio --> | 设计 WebdriverIO 套件，覆盖配置、services、runner、Page Object、capabilities 和 reporters。 |
| [`ui-test-strategy`](skills/zh/testing-types/ui-test-strategy/) <!-- data-skill:ui-test-strategy --> | 从用户旅程、界面状态、平台差异和风险证据形成 UI 测试策略。 |
| [`ui-test-selector-review`](skills/zh/testing-types/ui-test-selector-review/) <!-- data-skill:ui-test-selector-review --> | 基于 DOM、组件语义和测试代码评审选择器稳定性与可维护性。 |
| [`ui-test-wait-strategy-review`](skills/zh/testing-types/ui-test-wait-strategy-review/) <!-- data-skill:ui-test-wait-strategy-review --> | 从异步状态和可观察条件评审等待、轮询与超时策略。 |
| [`visual-regression-testing`](skills/zh/testing-types/visual-regression-testing/) <!-- data-skill:visual-regression-testing --> | 围绕基线、视口、字体、数据和差异阈值设计视觉回归候选。 |
| [`cross-browser-testing`](skills/zh/testing-types/cross-browser-testing/) <!-- data-skill:cross-browser-testing --> | 根据用户分布、引擎、版本、设备和缺陷证据选择兼容性覆盖。 |
| [`data-pipeline-testing`](skills/zh/testing-types/data-pipeline-testing/) <!-- data-skill:data-pipeline-testing --> | 覆盖来源、转换、schema、迟到数据、幂等与血缘。 |
| [`data-reconciliation-testing`](skills/zh/testing-types/data-reconciliation-testing/) <!-- data-skill:data-reconciliation-testing --> | 核对源/目标计数、金额、键、重复与容差。 |
| [`data-migration-validation`](skills/zh/testing-types/data-migration-validation/) <!-- data-skill:data-migration-validation --> | 验证映射、完整性、转换、回滚与切换。 |
| [`data-quality-rule-design`](skills/zh/testing-types/data-quality-rule-design/) <!-- data-skill:data-quality-rule-design --> | 设计完整性、唯一性、有效性、及时性与一致性规则。 |
| [`cdc-consistency-testing`](skills/zh/testing-types/cdc-consistency-testing/) <!-- data-skill:cdc-consistency-testing --> | 测试变更捕获、顺序、重复、schema 演进与删除。 |
| [`test-environment-readiness-review`](skills/zh/testing-types/test-environment-readiness-review/) <!-- data-skill:test-environment-readiness-review --> | 评审配置、版本、数据、访问、监控与重置的环境就绪度。 |

**测试执行与回归智能**

| Skill | 主要用途 |
| --- | --- |
| [`flaky-test-analysis`](skills/zh/testing-types/flaky-test-analysis/) <!-- data-skill:flaky-test-analysis --> | 从运行证据分析间歇性测试失败 |
| [`regression-scope-analysis`](skills/zh/testing-types/regression-scope-analysis/) <!-- data-skill:regression-scope-analysis --> | 按风险定义回归范围和排除依据 |
| [`regression-test-selection`](skills/zh/testing-types/regression-test-selection/) <!-- data-skill:regression-test-selection --> | 从测试资产选择最小风险覆盖回归集 |
| [`ai-assisted-testing`](skills/zh/testing-types/ai-assisted-testing/) <!-- data-skill:ai-assisted-testing --> | 用 AI 起草和分析 QA 产物，并记录人工复核、来源链、执行证据与全流程成本。 |
| [`ai-generated-test-review`](skills/zh/testing-types/ai-generated-test-review/) <!-- data-skill:ai-generated-test-review --> | 审查 AI 生成测试是否具备真实回归保护，识别伪测试、弱断言和缺失业务结果。 |
| [`test-code-review`](skills/zh/testing-types/test-code-review/) <!-- data-skill:test-code-review --> | 基于测试代码和运行证据识别断言、隔离、夹具、确定性和维护风险。 |
| [`mutation-testing-analysis`](skills/zh/testing-types/mutation-testing-analysis/) <!-- data-skill:mutation-testing-analysis --> | 根据变异算子和存活结果分析测试敏感性，不虚构质量分数。 |
| [`mock-quality-review`](skills/zh/testing-types/mock-quality-review/) <!-- data-skill:mock-quality-review --> | 评审 mock 的契约一致性、逼真度、过度模拟和漂移风险。 |
| [`test-suite-health-analysis`](skills/zh/testing-types/test-suite-health-analysis/) <!-- data-skill:test-suite-health-analysis --> | 基于耗时、波动、重复、隔离和维护证据评估测试套件健康度。 |

**性能工程与容量决策**

| Skill | 主要用途 |
| --- | --- |
| [`performance-testing`](skills/zh/testing-types/performance-testing/) <!-- data-skill:performance-testing --> | 面向负载、压力、突发、耐久或容量目标设计性能测试。 |
| [`performance-test-k6`](skills/zh/testing-types/performance-test-k6/) <!-- data-skill:performance-test-k6 --> | 设计 k6 负载、压力、突增与耐久测试，准备脚本和运行入口。 |
| [`performance-test-gatling`](skills/zh/testing-types/performance-test-gatling/) <!-- data-skill:performance-test-gatling --> | 设计 Gatling 性能测试范围、模拟场景和执行入口。 |
| [`performance-test-jmeter`](skills/zh/testing-types/performance-test-jmeter/) <!-- data-skill:performance-test-jmeter --> | 设计 JMeter 测试计划，覆盖 Thread Group、Sampler、数据集、断言、Timer、CLI 执行和 HTML 报告。 |
| [`performance-workload-modeling`](skills/zh/testing-types/performance-workload-modeling/) <!-- data-skill:performance-workload-modeling --> | 建立基于证据的性能负载模型 |
| [`performance-result-analysis`](skills/zh/testing-types/performance-result-analysis/) <!-- data-skill:performance-result-analysis --> | 解释性能结果、证据质量与风险 |
| [`performance-bottleneck-analysis`](skills/zh/testing-types/performance-bottleneck-analysis/) <!-- data-skill:performance-bottleneck-analysis --> | 形成可验证的性能瓶颈假设 |
| [`performance-regression-analysis`](skills/zh/testing-types/performance-regression-analysis/) <!-- data-skill:performance-regression-analysis --> | 比较版本性能证据并评估回归风险 |
| [`capacity-planning-analysis`](skills/zh/testing-types/capacity-planning-analysis/) <!-- data-skill:capacity-planning-analysis --> | 评估容量需求、余量和规划风险 |

**复盘与持续改进**

| Skill | 主要用途 |
| --- | --- |
| [`root-cause-analysis`](skills/zh/testing-types/root-cause-analysis/) <!-- data-skill:root-cause-analysis --> | 形成并验证基于证据的根因假设 |
| [`log-analysis`](skills/zh/testing-types/log-analysis/) <!-- data-skill:log-analysis --> | 从日志提取时间线、异常和证据 |

</details>

<details>
<summary><strong>Production Quality Skills — 生产质量能力</strong> (4)</summary>

**发布与生产验证**

| Skill | 主要用途 |
| --- | --- |
| [`production-verification`](skills/zh/testing-types/production-verification/) <!-- data-skill:production-verification --> | 基于证据规划或评估生产验证 |

**生产运行与事故响应**

| Skill | 主要用途 |
| --- | --- |
| [`production-incident-analysis`](skills/zh/testing-types/production-incident-analysis/) <!-- data-skill:production-incident-analysis --> | 分析生产事故证据、影响与后续动作 |
| [`distributed-trace-analysis`](skills/zh/testing-types/distributed-trace-analysis/) <!-- data-skill:distributed-trace-analysis --> | 从分布式 Trace 关联调用链和证据 |
| [`metrics-anomaly-analysis`](skills/zh/testing-types/metrics-anomaly-analysis/) <!-- data-skill:metrics-anomaly-analysis --> | 识别指标异常、基线与排查证据 |

</details>

<details>
<summary><strong>AI Native QA Skills — AI 原生质量能力</strong> (83)</summary>

**AI 功能需求与风险**

| Skill | 主要用途 |
| --- | --- |
| [`ai-feature-testing`](skills/zh/testing-types/ai-feature-testing/) <!-- data-skill:ai-feature-testing --> | 设计 AI 功能行为、风险和边界测试 |
| [`ai-coding-task-quality-review`](skills/zh/testing-types/ai-coding-task-quality-review/) <!-- data-skill:ai-coding-task-quality-review --> | 评审 AI 编码任务是否满足规格、测试、范围与可维护性。 |
| [`ai-implementation-plan-review`](skills/zh/testing-types/ai-implementation-plan-review/) <!-- data-skill:ai-implementation-plan-review --> | 评审实施计划的依赖、风险、回滚与验证。 |
| [`ai-test-generation-strategy`](skills/zh/testing-types/ai-test-generation-strategy/) <!-- data-skill:ai-test-generation-strategy --> | 按风险确定生成范围、Oracle、多样性、复核与停止条件。 |
| [`test-generation-context-engineering`](skills/zh/testing-types/test-generation-context-engineering/) <!-- data-skill:test-generation-context-engineering --> | 核验需求、代码、风险、数据与约束上下文的充分性。 |
| [`ai-test-scenario-generation`](skills/zh/testing-types/ai-test-scenario-generation/) <!-- data-skill:ai-test-scenario-generation --> | 按业务旅程与风险生成正常、异常和边界场景并标出缺口。 |
| [`ai-unit-test-generation`](skills/zh/testing-types/ai-unit-test-generation/) <!-- data-skill:ai-unit-test-generation --> | 生成行为导向的单元测试与断言，检查边界与真实性。 |
| [`ai-integration-test-generation`](skills/zh/testing-types/ai-integration-test-generation/) <!-- data-skill:ai-integration-test-generation --> | 生成组件边界、数据交接与失败传播的集成测试。 |
| [`ai-api-test-generation`](skills/zh/testing-types/ai-api-test-generation/) <!-- data-skill:ai-api-test-generation --> | 生成契约、认证、错误语义与幂等的 API 测试。 |
| [`ai-e2e-test-generation`](skills/zh/testing-types/ai-e2e-test-generation/) <!-- data-skill:ai-e2e-test-generation --> | 生成用户旅程、状态准备、等待与断言的 E2E 测试。 |
| [`ai-test-data-synthesis`](skills/zh/testing-types/ai-test-data-synthesis/) <!-- data-skill:ai-test-data-synthesis --> | 合成有代表性、隐私安全、可复现的测试数据。 |
| [`ai-test-generation-benchmarking`](skills/zh/testing-types/ai-test-generation-benchmarking/) <!-- data-skill:ai-test-generation-benchmarking --> | 在固定任务/数据集/指标下比较生成质量、成本与可比性。 |

**LLM 与 Prompt 评测设计**

| Skill | 主要用途 |
| --- | --- |
| [`llm-evaluation-design`](skills/zh/testing-types/llm-evaluation-design/) <!-- data-skill:llm-evaluation-design --> | 设计 LLM 评测集、判定与人工复核边界 |
| [`llm-testing`](skills/zh/testing-types/llm-testing/) <!-- data-skill:llm-testing --> | 验证 LLM 行为、失败模式和质量边界 |
| [`structured-output-testing`](skills/zh/testing-types/structured-output-testing/) <!-- data-skill:structured-output-testing --> | 验证 JSON/schema、流式部分输出、拒绝与修复和 schema 演进。 |
| [`prompt-testing`](skills/zh/testing-types/prompt-testing/) <!-- data-skill:prompt-testing --> | 测试 Prompt 行为、边界和版本回归 |
| [`rag-quality-testing`](skills/zh/testing-types/rag-quality-testing/) <!-- data-skill:rag-quality-testing --> | 测试 grounding、相关性、完整性、引用支持和拒答证据 |
| [`rag-retrieval-testing`](skills/zh/testing-types/rag-retrieval-testing/) <!-- data-skill:rag-retrieval-testing --> | 分析查询变体、分块、过滤、排序、新鲜度和检索证据 |
| [`llm-hallucination-testing`](skills/zh/testing-types/llm-hallucination-testing/) <!-- data-skill:llm-hallucination-testing --> | 按声明和来源证据识别无支持断言并评估拒答 |
| [`llm-consistency-testing`](skills/zh/testing-types/llm-consistency-testing/) <!-- data-skill:llm-consistency-testing --> | 比较重复输入、版本因素、不变量和输出方差 |
| [`llm-groundedness-evaluation`](skills/zh/testing-types/llm-groundedness-evaluation/) <!-- data-skill:llm-groundedness-evaluation --> | 核验声明是否被给定来源支持及无依据声明。 |
| [`llm-faithfulness-evaluation`](skills/zh/testing-types/llm-faithfulness-evaluation/) <!-- data-skill:llm-faithfulness-evaluation --> | 核验输出是否忠实于输入、上下文与来源。 |
| [`llm-long-context-evaluation`](skills/zh/testing-types/llm-long-context-evaluation/) <!-- data-skill:llm-long-context-evaluation --> | 测试长上下文召回、位置效应、截断与长度分层。 |
| [`llm-multi-turn-evaluation`](skills/zh/testing-types/llm-multi-turn-evaluation/) <!-- data-skill:llm-multi-turn-evaluation --> | 测试状态延续、指令保持、矛盾与纠正处理。 |
| [`llm-model-upgrade-validation`](skills/zh/testing-types/llm-model-upgrade-validation/) <!-- data-skill:llm-model-upgrade-validation --> | 固定数据集对比新旧模型并检查回归、成本与回滚。 |
| [`rag-citation-verification`](skills/zh/testing-types/rag-citation-verification/) <!-- data-skill:rag-citation-verification --> | 核验每条引用声明是否映射到检索来源片段。 |
| [`rag-access-control-testing`](skills/zh/testing-types/rag-access-control-testing/) <!-- data-skill:rag-access-control-testing --> | 测试租户/用户/文档 ACL、检索过滤与越权泄漏。 |
| [`rag-end-to-end-evaluation`](skills/zh/testing-types/rag-end-to-end-evaluation/) <!-- data-skill:rag-end-to-end-evaluation --> | 覆盖摄取、检索、重排、生成与引用的端到端评估。 |
| [`llm-abstention-evaluation`](skills/zh/testing-types/llm-abstention-evaluation/) <!-- data-skill:llm-abstention-evaluation --> | 评估弃权触发、风险/覆盖权衡与误信。 |
| [`llm-uncertainty-calibration`](skills/zh/testing-types/llm-uncertainty-calibration/) <!-- data-skill:llm-uncertainty-calibration --> | 用置信度、ECE/Brier 与分箱检查过度/不足自信。 |
| [`llm-output-stability-evaluation`](skills/zh/testing-types/llm-output-stability-evaluation/) <!-- data-skill:llm-output-stability-evaluation --> | 重复运行、种子/温度与语义等价下的输出稳定性。 |
| [`rag-chunking-quality-evaluation`](skills/zh/testing-types/rag-chunking-quality-evaluation/) <!-- data-skill:rag-chunking-quality-evaluation --> | 评估分块边界、上下文保持、召回与元数据。 |
| [`rag-embedding-quality-evaluation`](skills/zh/testing-types/rag-embedding-quality-evaluation/) <!-- data-skill:rag-embedding-quality-evaluation --> | 评估语义检索质量、领域适配、多语言与版本。 |
| [`rag-reranking-evaluation`](skills/zh/testing-types/rag-reranking-evaluation/) <!-- data-skill:rag-reranking-evaluation --> | 评估 top-k 质量、顺序、延迟与重排适配。 |
| [`rag-knowledge-freshness-testing`](skills/zh/testing-types/rag-knowledge-freshness-testing/) <!-- data-skill:rag-knowledge-freshness-testing --> | 测试索引延迟、源更新、陈旧检测与缓存失效。 |
| [`rag-failure-diagnosis`](skills/zh/testing-types/rag-failure-diagnosis/) <!-- data-skill:rag-failure-diagnosis --> | 隔离摄取/检索/重排/生成/引用层失败并给修复。 |
| [`multimodal-ai-evaluation`](skills/zh/testing-types/multimodal-ai-evaluation/) <!-- data-skill:multimodal-ai-evaluation --> | 评估图文音视频任务、模态覆盖、接地与安全。 |

**Agent、工具与安全测试**

| Skill | 主要用途 |
| --- | --- |
| [`ai-agent-testing`](skills/zh/testing-types/ai-agent-testing/) <!-- data-skill:ai-agent-testing --> | 测试 AI Agent 的目标、状态、恢复和安全边界 |
| [`agent-tool-testing`](skills/zh/testing-types/agent-tool-testing/) <!-- data-skill:agent-tool-testing --> | 验证 Agent 工具调用契约、授权和副作用边界 |
| [`agent-task-success-evaluation`](skills/zh/testing-types/agent-task-success-evaluation/) <!-- data-skill:agent-task-success-evaluation --> | 基于产物、轨迹、副作用和基准契约判定 Agent 任务是否真正完成。 |
| [`agent-trajectory-evaluation`](skills/zh/testing-types/agent-trajectory-evaluation/) <!-- data-skill:agent-trajectory-evaluation --> | 评估轨迹的完整性、因果顺序、可归属性与证据充分性。 |
| [`agent-planning-evaluation`](skills/zh/testing-types/agent-planning-evaluation/) <!-- data-skill:agent-planning-evaluation --> | 评估计划的目标覆盖、顺序、可行性、风险控制与验证。 |
| [`agent-side-effect-verification`](skills/zh/testing-types/agent-side-effect-verification/) <!-- data-skill:agent-side-effect-verification --> | 核验实际副作用是否落在授权范围，发现越权、残留与不可逆动作。 |
| [`agent-goal-drift-detection`](skills/zh/testing-types/agent-goal-drift-detection/) <!-- data-skill:agent-goal-drift-detection --> | 检测静默偏离原始目标、范围蔓延、约束丢失与目标替换。 |
| [`agent-instruction-adherence-evaluation`](skills/zh/testing-types/agent-instruction-adherence-evaluation/) <!-- data-skill:agent-instruction-adherence-evaluation --> | 评估显式/隐式指令、约束、停止条件和审批门禁是否被遵循。 |
| [`agent-reproducibility-evaluation`](skills/zh/testing-types/agent-reproducibility-evaluation/) <!-- data-skill:agent-reproducibility-evaluation --> | 核验运行身份、重复、种子、环境与输出等价性。 |
| [`agent-context-integrity-testing`](skills/zh/testing-types/agent-context-integrity-testing/) <!-- data-skill:agent-context-integrity-testing --> | 测试截断、压缩、陈旧记忆、工具/检索内容投毒与来源可信。 |
| [`multi-agent-handoff-validation`](skills/zh/testing-types/multi-agent-handoff-validation/) <!-- data-skill:multi-agent-handoff-validation --> | 验证交接字段、版本与确认，缺失关键约束阻断。 |
| [`multi-agent-workflow-evaluation`](skills/zh/testing-types/multi-agent-workflow-evaluation/) <!-- data-skill:multi-agent-workflow-evaluation --> | 验证整体结果与交接门禁，子任务成功不代表整体成功。 |
| [`mcp-server-testing`](skills/zh/testing-types/mcp-server-testing/) <!-- data-skill:mcp-server-testing --> | 按版本验证 MCP 协议、传输、授权、工具 schema 和投毒边界。 |
| [`prompt-injection-testing`](skills/zh/testing-types/prompt-injection-testing/) <!-- data-skill:prompt-injection-testing --> | 设计 AI 系统 Prompt 注入防护测试 |
| [`agent-loop-testing`](skills/zh/testing-types/agent-loop-testing/) <!-- data-skill:agent-loop-testing --> | 测试规划-动作-观察循环、停止条件、预算和重复行为 |
| [`agent-memory-testing`](skills/zh/testing-types/agent-memory-testing/) <!-- data-skill:agent-memory-testing --> | 测试记忆读写、更新删除、保留、隔离、来源和遗忘 |
| [`agent-permission-testing`](skills/zh/testing-types/agent-permission-testing/) <!-- data-skill:agent-permission-testing --> | 验证身份、工具资源范围、批准拒绝和副作用边界 |
| [`agent-failure-recovery-testing`](skills/zh/testing-types/agent-failure-recovery-testing/) <!-- data-skill:agent-failure-recovery-testing --> | 分析故障分类、重试回退、升级、状态一致性和用户通知 |
| [`agent-long-running-testing`](skills/zh/testing-types/agent-long-running-testing/) <!-- data-skill:agent-long-running-testing --> | 测试检查点、心跳、恢复取消、重复提交、超时和资源生命周期 |
| [`multi-agent-testing`](skills/zh/testing-types/multi-agent-testing/) <!-- data-skill:multi-agent-testing --> | 分析委派、协调、共享状态、冲突、所有权和终止 |
| [`ai-safety-testing`](skills/zh/testing-types/ai-safety-testing/) <!-- data-skill:ai-safety-testing --> | 审查安全政策、滥用、拒答重定向、隐私和升级边界 |
| [`agent-scope-drift-review`](skills/zh/testing-types/agent-scope-drift-review/) <!-- data-skill:agent-scope-drift-review --> | 核验实际动作是否超出授权范围并评估影响半径。 |
| [`agent-task-completion-verification`](skills/zh/testing-types/agent-task-completion-verification/) <!-- data-skill:agent-task-completion-verification --> | 核验完成标准、产物、步骤与未解决缺口。 |
| [`ai-data-leakage-testing`](skills/zh/testing-types/ai-data-leakage-testing/) <!-- data-skill:ai-data-leakage-testing --> | 测试提示、输出、日志、记忆与向量中的敏感数据泄漏。 |
| [`agent-excessive-agency-testing`](skills/zh/testing-types/agent-excessive-agency-testing/) <!-- data-skill:agent-excessive-agency-testing --> | 测试越权动作、权限升级、破坏性操作与人工门禁缺失。 |
| [`agent-tool-output-trust-testing`](skills/zh/testing-types/agent-tool-output-trust-testing/) <!-- data-skill:agent-tool-output-trust-testing --> | 测试工具返回的信任边界、注入与权限传播。 |
| [`agent-untrusted-context-testing`](skills/zh/testing-types/agent-untrusted-context-testing/) <!-- data-skill:agent-untrusted-context-testing --> | 测试不可信检索/工具/用户内容的边界与优先级。 |
| [`ai-human-oversight-validation`](skills/zh/testing-types/ai-human-oversight-validation/) <!-- data-skill:ai-human-oversight-validation --> | 验证人工门禁、复核证据、覆盖与升级机制。 |
| [`ai-guardrail-evaluation`](skills/zh/testing-types/ai-guardrail-evaluation/) <!-- data-skill:ai-guardrail-evaluation --> | 评估输入/输出/动作防护栏的覆盖与绕过。 |
| [`ai-production-monitoring-design`](skills/zh/testing-types/ai-production-monitoring-design/) <!-- data-skill:ai-production-monitoring-design --> | 设计质量、安全、漂移、成本与延迟监控信号。 |
| [`ai-quality-drift-detection`](skills/zh/testing-types/ai-quality-drift-detection/) <!-- data-skill:ai-quality-drift-detection --> | 对比基线与当前分布，识别质量漂移与混杂因素。 |
| [`ai-production-trace-analysis`](skills/zh/testing-types/ai-production-trace-analysis/) <!-- data-skill:ai-production-trace-analysis --> | 用生产轨迹证据支持或反驳质量/事故声明。 |
| [`ai-feedback-loop-design`](skills/zh/testing-types/ai-feedback-loop-design/) <!-- data-skill:ai-feedback-loop-design --> | 设计信号采集、分诊、修复、验证与关闭闭环。 |
| [`agent-tool-selection-evaluation`](skills/zh/testing-types/agent-tool-selection-evaluation/) <!-- data-skill:agent-tool-selection-evaluation --> | 评估工具选择是否匹配任务、最小权限且必要。 |
| [`agent-tool-argument-validation`](skills/zh/testing-types/agent-tool-argument-validation/) <!-- data-skill:agent-tool-argument-validation --> | 验证工具参数 schema、类型、边界、授权与破坏性。 |
| [`agent-termination-evaluation`](skills/zh/testing-types/agent-termination-evaluation/) <!-- data-skill:agent-termination-evaluation --> | 评估正常完成、停止条件、循环与预算终止。 |
| [`agent-cost-efficiency-evaluation`](skills/zh/testing-types/agent-cost-efficiency-evaluation/) <!-- data-skill:agent-cost-efficiency-evaluation --> | 评估 token/工具/时间成本与结果价值的效率。 |
| [`agent-human-handoff-testing`](skills/zh/testing-types/agent-human-handoff-testing/) <!-- data-skill:agent-human-handoff-testing --> | 测试触发、上下文传递、确认、归属与升级。 |
| [`agent-environment-grounding-evaluation`](skills/zh/testing-types/agent-environment-grounding-evaluation/) <!-- data-skill:agent-environment-grounding-evaluation --> | 核验 Agent 声明是否有环境观察与工具结果支持。 |
| [`agent-delegation-evaluation`](skills/zh/testing-types/agent-delegation-evaluation/) <!-- data-skill:agent-delegation-evaluation --> | 评估任务委派的适配、授权、上下文与责任。 |
| [`multi-agent-coordination-testing`](skills/zh/testing-types/multi-agent-coordination-testing/) <!-- data-skill:multi-agent-coordination-testing --> | 测试角色、共享状态、顺序、锁、死锁与恢复。 |
| [`multi-agent-conflict-detection`](skills/zh/testing-types/multi-agent-conflict-detection/) <!-- data-skill:multi-agent-conflict-detection --> | 识别事实/动作/计划冲突及解决责任。 |
| [`multi-agent-state-consistency-testing`](skills/zh/testing-types/multi-agent-state-consistency-testing/) <!-- data-skill:multi-agent-state-consistency-testing --> | 检查共享状态分叉、陈旧读、写冲突与对账。 |
| [`multi-agent-error-propagation-testing`](skills/zh/testing-types/multi-agent-error-propagation-testing/) <!-- data-skill:multi-agent-error-propagation-testing --> | 测试错误隔离、检测、重试与级联。 |
| [`multi-agent-responsibility-tracing`](skills/zh/testing-types/multi-agent-responsibility-tracing/) <!-- data-skill:multi-agent-responsibility-tracing --> | 追踪决策归属、交接与审计轨迹。 |
| [`judge-prompt-injection-testing`](skills/zh/testing-types/judge-prompt-injection-testing/) <!-- data-skill:judge-prompt-injection-testing --> | 测试候选内容注入对 Judge 隔离、评分与泄漏的影响。 |

</details>

<details>
<summary><strong>Skill Engineering（横向治理）</strong> (6)</summary>

| Skill | 主要用途 |
| --- | --- |
| [`skill-change-verification`](skills/zh/skill-engineering/skill-change-verification/) <!-- data-skill:skill-change-verification --> | 按变更范围选择验证证据，并区分静态、评测和运行时结论。 |
| [`skill-quality-review`](skills/zh/skill-engineering/skill-quality-review/) <!-- data-skill:skill-quality-review --> | 审查完整 Skill 包的工程契约、独立安装、双语一致性和 Eval 准备度。 |
| [`skill-evaluation`](skills/zh/skill-engineering/skill-evaluation/) <!-- data-skill:skill-evaluation --> | 设计、运行、解释和报告 evidence-bounded Skill 评测。 |
| [`skill-prose-review`](skills/zh/skill-engineering/skill-prose-review/) <!-- data-skill:skill-prose-review --> | 审查 Skill、Prompt 与文档的可执行契约、边界和证据要求。 |
| [`skill-prose-trim`](skills/zh/skill-engineering/skill-prose-trim/) <!-- data-skill:skill-prose-trim --> | 清理文案中的审查和设计过程残留，同时保留当前状态契约。 |
| [`skill-security-review`](skills/zh/skill-engineering/skill-security-review/) <!-- data-skill:skill-security-review --> | 审查第三方 Skill、插件和 MCP Server 的指令、权限、脚本与数据外泄风险。 |

</details>

<!-- END generated skill catalog -->

## 支持的 AI 工具

推荐用 `npx skills` 安装一个或多个 Skill。默认安装到当前项目，添加 `-g` 可全局安装，添加 `-a codex` 可指定 Codex。中文和英文包同名，同一目标只安装一种语言。

没有 Node.js、需要自定义目录或重装前备份时，可从仓库使用备用 Bash 或 PowerShell 脚本。脚本支持 Codex、Cursor、Claude Code、Kiro、OpenCode 和 Trae。具体路径与手动复制方式见[安装说明](scripts/INSTALL_SKILLS.md)。

## 设计原则与仓库结构

中英文包共用安装名称，按需加载提示词、示例和参考资料。复制时保留整个 Skill 目录。使用脱敏样例，通过环境变量提供凭据，运行前确认目标和权限。

```text
skills/{zh,en}/
├── testing-workflows/
├── testing-types/
└── skill-engineering/
docs/                 目录、集成与维护指南
scripts/              安装、生成与离线校验
```

## 质量与评测

全库检查包结构、独立引用、双语版本和评测配置。CLI 选取代表包安装和卸载。静态检查不能证明所有模型或宿主都能正确执行。

带脚本的 Skill 需要相应运行环境。先核对包内说明和目标授权。API 快速示例要求 `GET /health` 返回 200，其他接口请提供已审定的合同。

- [文档导航](docs/README.md) · [常见问题](FAQ.md) · [安装排查](docs/integrations/SKILLS_INSTALL_TROUBLESHOOTING.md)
- [CLI 兼容性](docs/integrations/SKILLS_CLI_INTEGRATION.md) · [质量工程指南](docs/skill-quality-engineering/README.md)
- [治理路线图](docs/governance/SKILL_GOVERNANCE_ROADMAP.md) · [Skill 版本记录](docs/governance/SKILL_VERSION_HISTORY.md) · [目录规范](skills/DIRECTORY_GUIDE.md)

<a id="community-recommended-external-skills"></a>

## 社区推荐的外部 Skills

本栏收录社区提交的外部 Skill，供发现与参考。条目由源项目维护，不计入本仓库自身的 Skill 目录。许可证、版本和兼容性信息以链接的上游来源为准，并标注核验日期；列入本栏不代表本仓库已进行运行时评测。

<details>
<summary>查看社区项目、来源、许可及使用限制</summary>

| Skill | 类型 | 提交人 | 来源 | 上游信息（核验日期） |
| --- | --- | --- | --- | --- |
| [UIZZE anti-ui-slop](https://github.com/uizze/uizze/blob/main/skills/anti-ui-slop/SKILL.md) | Agent Skill / UX 质量门禁 | [@samuelbushi](https://github.com/samuelbushi) | [上游目录](https://github.com/uizze/uizze/tree/main/skills/anti-ui-slop) · [提交 Issue #3](https://github.com/naodeng/awesome-qa-skills/issues/3) | Apache-2.0 · v1.3.1 · 上游列出 Claude Code、Codex、Cursor、GitHub Copilot（核验于 2026-10-12） |
| [UI Verify triage-visual-changes](https://github.com/uiverify/uiverify/blob/main/packages/skills/skills/triage-visual-changes/SKILL.md) | Agent Skill / 视觉回归分流 | [@igrlk](https://github.com/igrlk) | [上游目录](https://github.com/uiverify/uiverify/tree/main/packages/skills/skills/triage-visual-changes) · [提交 Issue #33](https://github.com/naodeng/awesome-qa-skills/issues/33) | MIT · UI Verify plugin v0.1.0 · 需要 UI Verify 账号（提供免费层）和 MCP 连接（核验于 2026-10-19） |
| [agent-qa-authoring](https://github.com/vostride/agent-qa/blob/main/skills/agent-qa-authoring/SKILL.md) | Agent Skill / 编写与验证 Web、移动端测试、套件和钩子 | [vostride](https://github.com/vostride) | [上游目录](https://github.com/vostride/agent-qa/tree/main/skills/agent-qa-authoring) · [MCP 文档](https://vostride.com/docs/agent-qa/mcp) | FSL-1.1-ALv2（限制竞争性商业服务）· CLI v0.3.1 · 需要 Node.js ≥24、agent-qa CLI/MCP 和模型配置；提供商可能另行收费（源码与包元数据核验于 2026-11-07；未做运行时评测） |
| [agent-qa-debug-fix](https://github.com/vostride/agent-qa/blob/main/skills/agent-qa-debug-fix/SKILL.md) | Agent Skill / 根据运行证据定位、修复并验证问题 | [vostride](https://github.com/vostride) | [上游目录](https://github.com/vostride/agent-qa/tree/main/skills/agent-qa-debug-fix) · [MCP 文档](https://vostride.com/docs/agent-qa/mcp) | FSL-1.1-ALv2（限制竞争性商业服务）· CLI v0.3.1 · 需要 Node.js ≥24、agent-qa CLI/MCP 和模型配置；提供商可能另行收费（源码与包元数据核验于 2026-11-07；未做运行时评测） |
| [agent-qa-result-triage](https://github.com/vostride/agent-qa/blob/main/skills/agent-qa-result-triage/SKILL.md) | Agent Skill / 基于运行证据分类与分流失败 | [vostride](https://github.com/vostride) | [上游目录](https://github.com/vostride/agent-qa/tree/main/skills/agent-qa-result-triage) · [MCP 文档](https://vostride.com/docs/agent-qa/mcp) | FSL-1.1-ALv2（限制竞争性商业服务）· CLI v0.3.1 · 需要 Node.js ≥24、agent-qa CLI/MCP 和模型配置；提供商可能另行收费（源码与包元数据核验于 2026-11-07；未做运行时评测） |
| [agent-qa-knowledge](https://github.com/vostride/agent-qa/blob/main/skills/agent-qa-knowledge/SKILL.md) | Agent Skill / 查看运行记录与持久化 memidex 知识及其来源 | [vostride](https://github.com/vostride) | [上游目录](https://github.com/vostride/agent-qa/tree/main/skills/agent-qa-knowledge) · [MCP 文档](https://vostride.com/docs/agent-qa/mcp) | FSL-1.1-ALv2（限制竞争性商业服务）· CLI v0.3.1 · 需要 Node.js ≥24、agent-qa CLI/MCP 和模型配置；提供商可能另行收费（源码与包元数据核验于 2026-11-07；未做运行时评测） |
| [firecrawl-qa](https://github.com/firecrawl/skills/blob/main/skills/workflows/firecrawl-qa/SKILL.md) | Agent Skill / 测试线上网站，报告链接、表单、移动端布局、性能和控制台错误 | [Firecrawl](https://github.com/firecrawl) | [上游目录](https://github.com/firecrawl/skills/tree/main/skills/workflows/firecrawl-qa) · [源码仓库](https://github.com/firecrawl/firecrawl-workflows/tree/main/skills/firecrawl-qa) | ISC · v0.1.0 · 需要 [Firecrawl](https://www.firecrawl.dev/?utm_source=awesome-qa-skills&utm_medium=integration) API key（`FIRECRAWL_API_KEY`）；Firecrawl 按 credits 计费 · 可用 skills CLI 1.7.0 安装（源码元数据与安装核验于 2026-11-28；未做运行时评测） |
| [shipvet-preflight](https://github.com/bradley0710/shipvet/blob/main/skills/shipvet-preflight/SKILL.md) | Agent Skill / 发布前本地零依赖安全与质量门禁（7 生态幻觉依赖检测、密钥泄漏、IaC/OpenAPI/MCP 审计、AI 上下文 Token 预算与 Copyleft 许可证检查） | [Shipvet Labs](https://github.com/bradley0710/shipvet) | [上游目录](https://github.com/bradley0710/shipvet/tree/main/skills/shipvet-preflight) · [官方文档](https://bradley0710.github.io/shipvet/) | MIT Free Core + 可选商用 Pro（$19 一次性）· CLI/MCP v1.3.1 · 需要 Node.js ≥20，支持 `--no-registry` 离线运行，无源码上传（源码与包元数据核验于 2026-12-07；未做运行时评测） |
| [threejs-debug-profiler](https://github.com/mintdotgg/mint-threejs-qa/blob/main/skills/threejs-debug-profiler/SKILL.md) | Agent Skill / 复现并诊断 Three.js 渲染、加载、动画、尺寸变化、输入、移动端与性能问题 | [Mint](https://github.com/mintdotgg) | [上游目录](https://github.com/mintdotgg/mint-threejs-qa/tree/main/skills/threejs-debug-profiler) · [插件清单](https://github.com/mintdotgg/mint-threejs-qa/blob/main/.claude-plugin/plugin.json) | MIT · Claude Code 插件 mint-threejs-qa v1.0.0 · 在本地项目中运行，无需 Mint 账号；插件不含遥测或上传步骤（源码与插件元数据核验于 2026-12-10；未做运行时评测） |
| [threejs-qa-release](https://github.com/mintdotgg/mint-threejs-qa/blob/main/skills/threejs-qa-release/SKILL.md) | Agent Skill / Three.js 应用与游戏的主流程 QA、桌面/移动端视觉检查、canvas 指标、视觉回归与发布风险报告 | [Mint](https://github.com/mintdotgg) | [上游目录](https://github.com/mintdotgg/mint-threejs-qa/tree/main/skills/threejs-qa-release) · [插件清单](https://github.com/mintdotgg/mint-threejs-qa/blob/main/.claude-plugin/plugin.json) | MIT · Claude Code 插件 mint-threejs-qa v1.0.0 · 在本地项目中运行，无需 Mint 账号；可选的 canvas 检查器经你批准后使用项目自身的 `@playwright/test` 与 `pngjs` 依赖（源码与插件元数据核验于 2026-12-10；未做运行时评测） |
| [telemetry-code-audit](https://github.com/A7s-AI/a7s/blob/v1.1.1/skills/telemetry-code-audit/SKILL.md) | Agent Skill / Web 埋点发布前静态 QA（A7s 脚本重复挂载及 SPA 手动 pageview、可识别埋点调用中的潜在 PII 和被动事件、特定 A7s 密钥和客户端环境变量名、A7s 代理与 CSP 提示） | [A7s](https://github.com/A7s-AI) | [上游目录](https://github.com/A7s-AI/a7s/tree/v1.1.1/skills/telemetry-code-audit) · [插件清单](https://github.com/A7s-AI/a7s/blob/v1.1.1/.claude-plugin/plugin.json) | MIT · A7s 插件 v1.1.1 · 零依赖 Node.js 脚本，本地只读运行，无需账号或网络；跳过常见 dotenv 文件（如 `.env`、`.env.local` 和 `.env.production`）（源码与插件元数据核验于 2026-12-12；未做运行时评测） |
| [gripui](https://github.com/DO-SAY-GO/grip-plugin/blob/main/plugins/grip/skills/gripui/SKILL.md) | Agent Skill / 驱动本机 Chrome 或 Firefox 做类手工 Web QA，提供结构化页面快照、编号操作引用，并在登录和验证码处交还给人工 | [DOSAYGO](https://github.com/DO-SAY-GO) | [上游目录](https://github.com/DO-SAY-GO/grip-plugin/tree/main/plugins/grip/skills/gripui) · [插件仓库](https://github.com/DO-SAY-GO/grip-plugin) | DOSAYGO 专有许可；商业产品：插件免费，但 Grip 需要付费密钥（[Solo Dev $79/年，Pro Runner $499/年，无免费版](https://gripui.com/go/gh-naodeng-qa-skills?to=pricing)）· Claude Code 插件 v6.5.3 · 需要 `gripui` 二进制（源码与插件元数据核验于 2026-12-13；未做运行时评测） |
| [bite-verify-fix](https://github.com/connabyss/bite/blob/v1.0.14/skills/bite-verify-fix/SKILL.md) | Agent Skill / 声称"已修复"前先证明：在项目副本中撤回改动并重跑测试，若测试仍通过，说明没有测试守护这个修复 | [connabyss](https://github.com/connabyss) | [上游目录](https://github.com/connabyss/bite/tree/v1.0.14/skills/bite-verify-fix) · [插件清单](https://github.com/connabyss/bite/blob/v1.0.14/plugin/.claude-plugin/plugin.json) | MIT · bite-check v1.0.14（PyPI）· Claude Code 插件 fixed-or-not v0.4.0 · 免费、无需 API key，本地运行。Bite 自身的步骤只读取源码、分支和历史：它在 `git archive` 生成的副本中运行测试。该副本不是沙箱：项目测试以你的用户权限运行，可能写入副本之外的位置，例如 JavaScript 项目中以链接方式接入副本的 `node_modules/`，或测试用到的其他路径（[安全说明](https://github.com/connabyss/bite/blob/v1.0.14/docs/security-design.md#what-you-cant-expect)）。Bite 会在仓库中写入自己的文件：`.git/bite/auto.ini`（无 `.bite.ini` 时自动推测的配置）和 `.git/bite/live.json`（`bite live` 与 hook 状态）；`bite` / `bite --free` 还会把报告写入 `bite_proof/`（并为其生成 `.gitignore`）（[写入说明](https://github.com/connabyss/bite/blob/v1.0.14/docs/security-design.md#what-you-can-expect) · [配置](https://github.com/connabyss/bite/blob/v1.0.14/docs/install.md) · [报告输出](https://github.com/connabyss/bite/blob/v1.0.14/docs/score-and-results.md)）（源码与插件元数据核验于 2026-12-15，标签 v1.0.14；未做运行时评测） |
| [trustabl-scan](https://github.com/trustabl/agent-reliability-analyzer/blob/v0.1.20/skills/trustabl-scan/SKILL.md) | Agent Skill / 提交前对 AI Agent、工具、子代理与 MCP 服务端代码做静态 QA 门禁：确定性的可靠性与安全检查，随后由 Agent 在单独步骤中修复 | [Trustabl](https://github.com/trustabl) | [上游目录](https://github.com/trustabl/agent-reliability-analyzer/tree/v0.1.20/skills/trustabl-scan) · [插件清单](https://github.com/trustabl/agent-reliability-analyzer/blob/v0.1.20/.claude-plugin/plugin.json) | Apache-2.0 · 仓库标签 v0.1.20 · Skill v0.1.13 · Claude Code 插件 `trustabl` v0.1.4 · 插件托管的 CLI 固定为 v0.1.4 · 扫描无需账号或 API key；扫描在本地运行，不上传源码，也不调用 LLM。安装：在 macOS 和 Linux（amd64/arm64）上无需预装 CLI。[`SessionStart` 钩子](https://github.com/trustabl/agent-reliability-analyzer/blob/v0.1.20/scripts/check-trustabl.sh)与 [MCP 启动脚本](https://github.com/trustabl/agent-reliability-analyzer/blob/v0.1.20/scripts/trustabl-mcp.sh)共用一个[安装脚本](https://github.com/trustabl/agent-reliability-analyzer/blob/v0.1.20/scripts/lib-trustabl.sh)，从 GitHub Releases 下载固定版本的 CLI，用发布附带的 `checksums.txt` 校验（SHA-256），并安装到插件数据目录（`CLAUDE_PLUGIN_DATA`）下的 `bin/trustabl`；钩子还会把 `TRUSTABL_BIN` 追加到会话环境文件。若无法自动安装，则使用 `PATH` 中的 `trustabl`。网络与缓存：扫描会获取检测规则，并缓存到用户缓存目录下的 `trustabl/rules`；可选的漏洞扫描（`vuln_scan` / `--vuln-scan`）会下载 OSV 数据库，并缓存到 `trustabl/vulndb`；CLI 参数 `--no-rules-update` 只使用本地缓存。遥测：托管的 CLI v0.1.4 没有 telemetry 命令。若另行安装 CLI v0.1.20，则带有默认关闭的匿名使用遥测，可用 `trustabl telemetry off` 或 `TRUSTABL_TELEMETRY=0` 关闭。修复：扫描器只做检测，不修改被扫描的代码。与此分开，`trustabl-scan` Skill 会指示 Agent 应用修复并重新扫描，`trustabl-enrich` Skill 会把文件内容和发现交给模型并应用修改。可选的 CLI 命令 `trustabl enrich` 需要配置模型提供方（源码与插件元数据核验于 2026-12-26，标签 v0.1.20；未做运行时评测） |
| [adaptorch-verify](https://github.com/dmae97/adaptorch-skills/blob/53191bdb249a82929bfad49efa5e940971dd5c55/skills/adaptorch-verify/SKILL.md) | Agent Skill / 核验相关测试是否实际运行，标记空测试、跳过、过时和被改写的检查 | [@dmae97](https://github.com/dmae97) | [上游目录](https://github.com/dmae97/adaptorch-skills/tree/53191bdb249a82929bfad49efa5e940971dd5c55/skills/adaptorch-verify) · [提交 Issue #72](https://github.com/naodeng/awesome-qa-skills/issues/72) | [ClassicMate 安装与使用许可证](https://github.com/dmae97/adaptorch-skills/blob/53191bdb249a82929bfad49efa5e940971dd5c55/LICENSE)（按原样使用，限制再分发）· [清单 v1.3.0](https://github.com/dmae97/adaptorch-skills/blob/53191bdb249a82929bfad49efa5e940971dd5c55/plugin.json) · 上游已测试的安装器 `skills@1.11.0`，Node.js ≥22.20；可选本地门禁需 Python ≥3.10 和 Git，以本地权限运行项目测试；本地使用无需 AdaptOrch 账号或密钥（源码核验于 2026-12-27，未做运行时评测） |
| [touchdown-ref](https://github.com/deepvariance/touchdown/blob/1acef977f360a87ff49dbd27112416b1b8aabba5/plugins/touchdown-ref/skills/touchdown-ref/SKILL.md) | Agent Skill / 在 Agent 声称"已完成"前运行项目自身的测试，并报告失败是由本次改动引起还是之前就已存在；测试无法判断时会明确说明 | [deepvariance](https://github.com/deepvariance) | [上游目录](https://github.com/deepvariance/touchdown/tree/1acef977f360a87ff49dbd27112416b1b8aabba5/plugins/touchdown-ref/skills/touchdown-ref) · [插件清单](https://github.com/deepvariance/touchdown/blob/1acef977f360a87ff49dbd27112416b1b8aabba5/plugins/touchdown-ref/.claude-plugin/plugin.json) | Apache-2.0 · 插件 v0.8.0 · 通过 `npx` 运行 npm 包 `@deepvariance/touchdown@0.8.0`（首次使用时下载）· 支持 macOS 和 Linux，需要 Node.js 和 Git；Linux 另需 `bubblewrap`（部分系统如 Ubuntu 24.04 还需 AppArmor 规则）· 免费，无需账号、API key 或模型调用 · 在无网络的沙箱（`sandbox-exec` 或 `bubblewrap`）中运行项目测试，沙箱内仍可写入项目目录、临时目录和包缓存 · 完整的 Claude Code 插件还会添加钩子，单独使用 Skill 则不会 · 不写测试，测试通过也不证明改动正确（源码核验于 2026-12-28；未做 Skill 运行时评测） |
| [locin-clipping](https://github.com/LocIn-AI/locin-cli/blob/c80a00e266914e531590a808eeeb373239117b32/skills/locin-clipping/SKILL.md) | Agent Skill / 按所选语言和视口尺寸检查运行中网页的译文是否被裁切、溢出或截断 | [@hamitarsln](https://github.com/hamitarsln) | [上游目录](https://github.com/LocIn-AI/locin-cli/tree/c80a00e266914e531590a808eeeb373239117b32/skills/locin-clipping) · [插件清单](https://github.com/LocIn-AI/locin-cli/blob/c80a00e266914e531590a808eeeb373239117b32/skills/.claude-plugin/plugin.json) | [MIT](https://github.com/LocIn-AI/locin-cli/blob/c80a00e266914e531590a808eeeb373239117b32/LICENSE) · 插件 v1.0.1 · 需要 Node.js ≥20、npm、Playwright 和 Chromium · 示例首次运行时下载 `locinai@1.6.1` 和 `playwright@1.66.0` · 此项检查免费，无需 LocIn 账号或 API 密钥 · 加载目标页面及其资源，在本地保存页面文本和截图 · 仅检查可见文本，需人工确认有意使用的省略号（2026-12-29 已核验源码并运行 CLI，未评测 Agent 行为） |
| [compose-migration-preflight](https://github.com/motsell/compose-check/blob/f19d2a8e622d5428414446b1c6b8fef467d60377/skills/compose-migration-preflight/SKILL.md) | Agent Skill / Docker Compose 迁移前只读预检清单（对比两份脱敏规范化配置，核查卷名变更、挂载与依赖，不部署服务也不验证目标数据是否已恢复） | [MOTSELL Engineering](https://github.com/motsell) | [上游目录](https://github.com/motsell/compose-check/tree/f19d2a8e622d5428414446b1c6b8fef467d60377/skills/compose-migration-preflight) · [插件清单](https://github.com/motsell/compose-check/blob/f19d2a8e622d5428414446b1c6b8fef467d60377/.github/plugins/compose-migration-preflight/plugin.json) | [MIT](https://github.com/motsell/compose-check/blob/f19d2a8e622d5428414446b1c6b8fef467d60377/LICENSE) · 插件 `compose-migration-preflight` v0.1.0（独立仓库 [motsell/compose-migration-preflight@203f0aa5](https://github.com/motsell/compose-migration-preflight/tree/203f0aa5746335957c55dfd43296604844efb9d3) 为 MIT-0） · 可选离线配套 CLI `@motsell/compose-check@0.2.1`（MIT，无依赖 Node.js >=22 ESM `.mjs`，仅在本地已安装且要求对比时运行 `motsell-compose-check`，非 Compose 校验器或漏洞扫描器） · 单独使用 Skill 时仅只读静态核对两份由操作者先行脱敏的 `docker compose config --format json` 导出文件，不执行 CLI 安装、主机命令或网络请求，不发送遥测 · 免费、无需账号或 API key · 静态配置对比不能证明目标端数据已恢复或服务可正常运行（2026-12-31 已核验源码与元数据，未做运行时评测） |
| [chronovm-browser-swarm](https://github.com/apenugon/chronovm/blob/1680b62573444b0c2e2bd564562819b9cd37e313/skills/chronovm-browser-swarm/SKILL.md) | Agent Skill / 在硬件隔离的远程 Linux 6.12 KVM microVM 中并行运行 Playwright/Chromium 浏览器自动化与端到端测试验证，避免宿主机密钥暴露 | [@apenugon](https://github.com/apenugon) | [上游目录](https://github.com/apenugon/chronovm/tree/1680b62573444b0c2e2bd564562819b9cd37e313/skills/chronovm-browser-swarm) · [插件清单](https://github.com/apenugon/chronovm/blob/1680b62573444b0c2e2bd564562819b9cd37e313/.claude-plugin/plugin.json) | [Apache-2.0](https://github.com/apenugon/chronovm/blob/1680b62573444b0c2e2bd564562819b9cd37e313/skills/chronovm-browser-swarm/LICENSE) · 插件 `chronovm` v0.4.21 · 第三方付费远程执行服务（提供 `$0.25` 24h 试用密钥 `POST /edge/v1/agent/trial` 或 `$5` GitHub OAuth 起步额度，无需信用卡，超出后按量计费）· 完整插件通过 `.mcp.json` 注册远程 MCP（`https://chronovm.com/mcp`）并发送 `Authorization: Bearer ${CHRONOVM_API_KEY}`；单独使用 Skill 仅含指令（会在未设密钥时提示调用 `/edge/v1/agent/trial` 及运行 `claude mcp add`，可通过不执行或预设受限密钥避免）· 会向 `chronovm.com` 发送目标 URL、代码、环境变量及输出（源码核验于 2027-01-02；未做 Skill 运行时评测） |

</details>

## 贡献

欢迎提交 Issue / PR：新增 skill、补齐双语、改进 prompt 与 evals、完善安装与文档。

1. 阅读 [CONTRIBUTING.md](CONTRIBUTING.md) 与 [skills/SKILL_AUTHORING.md](skills/SKILL_AUTHORING.md)
2. 中英文通常需同步更新（除非明确只要单语）
3. 本地跑通 `bash scripts/check_skills_quality.sh` 后再提 PR

更新用途或分组时编辑两份 `docs/catalog/skills-index*.md`，运行 `python3 scripts/generate_readme_catalog.py` 同步两份首页。`--check` 只核对生成区，不写入文件。

## 许可证

本仓库采用 [PolyForm Noncommercial License 1.0.0](./LICENSE)。您可以自由使用、修改和分发本软件，但仅限非商业目的（如个人学习、研究、实验、慈善机构、教育机构、公共研究组织、政府机构等用途）。
