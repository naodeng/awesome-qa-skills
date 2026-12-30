<div align="right"><strong>🇨🇳中文</strong> | <strong><a href="./README_EN.md">🇬🇧English</a></strong></div>

# Awesome QA Skills

为 Codex、Cursor、Claude Code 等 AI 工具提供可独立安装的测试技能。你可以从一条需求开始设计用例，也可以按工作流组织回归和发布检查。

[![License: PolyForm Noncommercial 1.0.0](https://img.shields.io/badge/License-PolyForm%20Noncommercial%201.0.0-blue.svg)](./LICENSE)
[![Skills](https://img.shields.io/badge/skills-634%20(zh%2Ben)-0A7EA4)](./docs/catalog/skills-index.md)
[![Workflows](https://img.shields.io/badge/workflows-25-informational)](./skills/zh/testing-workflows/)
[![Testing types](https://img.shields.io/badge/testing%20types-286-informational)](./skills/zh/testing-types/)
[![Skill engineering](https://img.shields.io/badge/skill%20engineering-6-informational)](./skills/zh/skill-engineering/)
[![skills.sh](https://skills.sh/b/naodeng/awesome-qa-skills)](https://skills.sh/naodeng/awesome-qa-skills)

**快速入口：** [按任务查找 Skill](#按任务查找-skill) · [完整技能目录](docs/catalog/skills-index.md) · [快速开始](#快速开始) · [社区推荐的外部 Skills](#社区推荐的外部-skills) · [安装说明](scripts/INSTALL_SKILLS.md) · [文档导航](docs/README.md)

**最新发布：** [Latest](https://github.com/naodeng/awesome-qa-skills/releases/latest) · **在线目录：** [中文 Skill 目录](https://inaodeng.com/zh-cn/qaskills/)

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

### 专项工作流

- [新功能开发测试流程](skills/zh/testing-workflows/new-feature-testing-workflow/)
- [缺陷修复验证流程](skills/zh/testing-workflows/bug-fix-verification-workflow/)
- [回归测试流程](skills/zh/testing-workflows/regression-testing-workflow/)
- [API 测试流程](skills/zh/testing-workflows/api-testing-workflow/)
- [探索性测试流程](skills/zh/testing-workflows/exploratory-testing-workflow/)
- [性能测试流程](skills/zh/testing-workflows/performance-testing-workflow/)
- [安全测试流程](skills/zh/testing-workflows/security-testing-workflow/)
- [移动端测试流程](skills/zh/testing-workflows/mobile-testing-workflow/)
- [端到端测试流程](skills/zh/testing-workflows/e2e-testing-workflow/)
- [自动化开发流程](skills/zh/testing-workflows/automation-development-workflow/)

## 项目包含什么

每种语言有 **317 个 Skill**，中英文合计 **634 个 Skill 目录**：

| 类别 | 数量 | 覆盖范围 |
| --- | ---: | --- |
| 测试工作流 | 25 / 语言 | 路由、需求到测试、PR 审查、变更回归、迭代与发布流程、质量视角 |
| 测试类型 | 286 / 语言 | 需求与策略、用例、功能/API/UI、回归、性能、安全、生产质量、AI/LLM/Agent 测试 |
| Skill Engineering | 6 / 语言 | Skill 质量审查、评测、变更验证与文案审查 |

每个 Skill 都是可独立安装的目录，包含 `SKILL.md`、主提示词和工具元数据；部分 Skill 还提供示例、模板、脚本和评测用例。

[完整技能目录](docs/catalog/skills-index.md) · [中文技能](skills/zh/README.md) · [技能关系图](docs/catalog/skills-graph.md)

`ai-assisted-testing` 用于借助 AI 完成测试。测试 AI 产品本身时，请从目录中的 AI Native QA Skills 选择专项技能。

## 支持的 AI 工具

推荐用 `npx skills` 安装一个或多个 Skill。默认安装到当前项目，添加 `-g` 可全局安装，添加 `-a codex` 可指定 Codex。中文和英文包同名，同一目标只安装一种语言。

没有 Node.js、需要自定义目录或重装前备份时，可从仓库使用备用 Bash 或 PowerShell 脚本。脚本支持 Codex、Cursor、Claude Code、Kiro、OpenCode 和 Trae。具体路径与手动复制方式见[安装说明](scripts/INSTALL_SKILLS.md)。

## 质量与评测

全库检查包结构、独立引用、双语版本和评测配置。CLI 选取代表包安装和卸载。静态检查不能证明所有模型或宿主都能正确执行。

带脚本的 Skill 需要相应运行环境。先核对包内说明和目标授权。API 快速示例要求 `GET /health` 返回 200，其他接口请提供已审定的合同。

- [文档导航](docs/README.md) · [常见问题](FAQ.md) · [安装排查](docs/integrations/SKILLS_INSTALL_TROUBLESHOOTING.md)
- [CLI 兼容性](docs/integrations/SKILLS_CLI_INTEGRATION.md) · [质量工程指南](docs/skill-quality-engineering/README.md)
- [治理路线图](docs/governance/SKILL_GOVERNANCE_ROADMAP.md) · [Skill 版本记录](docs/governance/SKILL_VERSION_HISTORY.md) · [目录规范](skills/DIRECTORY_GUIDE.md)

<details>
<summary>项目预览</summary>

![Awesome QA Skills 社交媒体预览图](social-preview.jpg)

</details>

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

</details>

## 贡献

欢迎提交 Issue / PR：新增 skill、补齐双语、改进 prompt 与 evals、完善安装与文档。

1. 阅读 [CONTRIBUTING.md](CONTRIBUTING.md) 与 [skills/SKILL_AUTHORING.md](skills/SKILL_AUTHORING.md)
2. 中英文通常需同步更新（除非明确只要单语）
3. 本地跑通 `bash scripts/check_skills_quality.sh` 后再提 PR

## 许可证

本仓库采用 [PolyForm Noncommercial License 1.0.0](./LICENSE)。您可以自由使用、修改和分发本软件，但仅限非商业目的（如个人学习、研究、实验、慈善机构、教育机构、公共研究组织、政府机构等用途）。
