<div align="right"><strong><a href="./README.md">🇨🇳中文</a></strong> | <strong>🇬🇧English</strong></div>

# Awesome QA Skills

Install individual testing Skills for Codex, Cursor, Claude Code and other AI tools. Turn a requirement into test cases or use a workflow to plan regression and release checks.

[![License: PolyForm Noncommercial 1.0.0](https://img.shields.io/badge/License-PolyForm%20Noncommercial%201.0.0-blue.svg)](./LICENSE)
[![Skills](https://img.shields.io/badge/skills-634%20(zh%2Ben)-0A7EA4)](./docs/catalog/skills-index_EN.md)
[![Workflows](https://img.shields.io/badge/workflows-25-informational)](./skills/en/testing-workflows/)
[![Testing types](https://img.shields.io/badge/testing%20types-286-informational)](./skills/en/testing-types/)
[![Skill engineering](https://img.shields.io/badge/skill%20engineering-6-informational)](./skills/en/skill-engineering/)
[![skills.sh](https://skills.sh/b/naodeng/awesome-qa-skills)](https://skills.sh/naodeng/awesome-qa-skills)

**Quick links:** [Find a Skill by task](#find-a-skill-by-task) · [Complete Skill catalog](docs/catalog/skills-index_EN.md) · [Quick start](#quick-start) · [Community-recommended external Skills](#community-recommended-external-skills) · [Installation guide](scripts/INSTALL_SKILLS_EN.md) · [Documentation map](docs/README_EN.md)

**Latest release:** [Latest](https://github.com/naodeng/awesome-qa-skills/releases/latest) · **Online directory:** [https://inaodeng.com/qaskills/](https://inaodeng.com/qaskills/)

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

### Specialist workflows

- [New feature testing workflow](skills/en/testing-workflows/new-feature-testing-workflow/)
- [Bug fix verification workflow](skills/en/testing-workflows/bug-fix-verification-workflow/)
- [Regression testing workflow](skills/en/testing-workflows/regression-testing-workflow/)
- [API testing workflow](skills/en/testing-workflows/api-testing-workflow/)
- [Exploratory testing workflow](skills/en/testing-workflows/exploratory-testing-workflow/)
- [Performance testing workflow](skills/en/testing-workflows/performance-testing-workflow/)
- [Security testing workflow](skills/en/testing-workflows/security-testing-workflow/)
- [Mobile testing workflow](skills/en/testing-workflows/mobile-testing-workflow/)
- [End to end testing workflow](skills/en/testing-workflows/e2e-testing-workflow/)
- [Automation development workflow](skills/en/testing-workflows/automation-development-workflow/)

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

## Supported AI tools

Use `npx skills` to install one or more Skills. It targets the current project by default. Add `-g` for a global installation or `-a codex` to select Codex. Choose one language per target because both packages share the same name.

For environments without Node.js, custom destinations or backups before reinstalling, use the fallback Bash or PowerShell scripts from a checkout. They support Codex, Cursor, Claude Code, Kiro, OpenCode and Trae. See the [installation guide](scripts/INSTALL_SKILLS_EN.md) for paths and manual copying.

## Quality and evaluation

Catalog checks cover package structure, local references, bilingual versions and evaluation configuration. CLI tests install and remove representative packages. Static results cannot establish behavior across every model or host.

Scripted Skills need their own runtimes. Check package instructions and target authorization first. The API quick start expects HTTP 200 from `GET /health`. Supply a reviewed contract for other endpoints.

- [Documentation](docs/README_EN.md) · [FAQ](FAQ_EN.md) · [Installation troubleshooting](docs/integrations/SKILLS_INSTALL_TROUBLESHOOTING_EN.md)
- [CLI compatibility](docs/integrations/SKILLS_CLI_INTEGRATION_EN.md) · [Quality engineering](docs/skill-quality-engineering/README_EN.md)
- [Roadmap](docs/governance/SKILL_GOVERNANCE_ROADMAP_EN.md) · [Skill version history](docs/governance/SKILL_VERSION_HISTORY_EN.md) · [Directory guide](skills/DIRECTORY_GUIDE_EN.md)

<details>
<summary>Project preview</summary>

![Awesome QA Skills social preview](social-preview.jpg)

</details>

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

</details>

## Contributing

Issues and PRs are welcome: new skills, bilingual parity, prompt/evals improvements, installers, and docs.

1. Read [CONTRIBUTING_EN.md](CONTRIBUTING_EN.md) and [skills/SKILL_AUTHORING_EN.md](skills/SKILL_AUTHORING_EN.md)
2. Update zh and en together unless the change is intentionally single-language
3. Run `bash scripts/check_skills_quality.sh` before opening a PR

## License

This repository is licensed under the [PolyForm Noncommercial License 1.0.0](./LICENSE). You may use, modify, and distribute the software for noncommercial purposes only (e.g. personal study, research, experimentation, charitable organizations, educational institutions, public research organizations, or government institutions).
