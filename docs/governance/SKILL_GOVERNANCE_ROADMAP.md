<div align="right"><strong>🇨🇳 中文</strong> | <a href="./SKILL_GOVERNANCE_ROADMAP_EN.md">🇬🇧 English</a></div>

# Skill 治理与长期路线图

> 本文是后续治理的上下文入口。既有 `QA_SKILLS_EVOLUTION_ROADMAP.md` 保留已完成版本的历史记录；两者不互相覆盖。

## 治理原则

坚持“先匹配，后增强；先合并，后新增”。稳定物理目录负责兼容性；虚拟 Domain、Matrix、metadata、Workflow 和文档负责发现与治理。

## 当前基线

[PR #74](https://github.com/naodeng/awesome-qa-skills/pull/74) 已合入 main。[质量门禁](https://github.com/naodeng/awesome-qa-skills/actions/runs/51761407496)覆盖 CLI、安装保护与原生 Windows 双运行时。合并与正式发布分开记录，版本以 [Releases](https://github.com/naodeng/awesome-qa-skills/releases) 为准。GitHub Project 用于执行跟踪，卡片完成不代表业务验收。

- **已验证** · [审计](../reviews/2026-12-19-v22-audit-remediation.md) QA-01/02/08/09。安装保护、空匹配和测试收集见 [PR 门禁](https://github.com/naodeng/awesome-qa-skills/actions/runs/51006328353)，Windows 双运行时各 9 项含真实跨盘。[develop 推送](https://github.com/naodeng/awesome-qa-skills/actions/runs/51006325400)触发成功。QA-06/07 的全局作用域和发布入口已复核，CLI 1.11.0 隔离安装后项目列表为空，全局仅 functional-testing，移除后为空。
- **限定范围完成** · QA-03/04/05 见[业务批次](../reviews/2026-12-20-v22-business-eval-batches.md)与[运行索引](../../evidence/skill-quality/2026-12-20-v22-business-batches/luna-max/index.json)。复算 108+20 条选例均 PASS，归档存在且迁移前源包哈希相符。64 次尝试中保留 3 次失败。同模型判分、显式路由只支持选例结论。Claude 路径仍受环境阻塞，当前无需重试。 场景迁移升版后，受影响包的旧记录只作历史证据，需重新执行才能证明现行版本。
- **不再适用** · 旧 CLI 1.7.0 作为当前门禁、W3 全量重跑和由单轮推断稳定率均不纳入计划。暂未发现新增 P0，若可复现丢包、源包改写或错误放行，暂停对应交付，先补失败用例和双语回归。

## 当前需求池

| 优先级与阶段 | ID 与价值 | 范围、依赖及验收 |
| --- | --- | --- |
| P0 · 按缺陷触发 | 安装、数据与判分安全 | 发现丢包、覆盖源文件或可复现错误放行时阻断相关交付。先保留失败输入，修复后同输入通过，错误对照仍须拒绝。 |
| P1 · 维护 | 文档与工程规范 | 维护者把现行规则归到[文档策略](DOCUMENTATION_POLICY.md)和脚本。双语入口、链接、独立安装、配置与质量门禁通过。按影响同步 Matrix、索引、安装入口与贡献说明。 |
| P1 · 完整性 | BI-01/02/03、EV-03 | 从原 42 对包的 78 条断言差异和 15 包的 64 个示例差异中筛出实际行为缺口。首批两对包三对用例已核对。每批 3–5 对，独立副本示例可用，必要步骤与结果一致。生成型用例实际检查文件，缺文件、错来源和重复字段必须失败。 |
| P2 · 使用体验 | H01、CA-03、D02 | 依据误路由反馈核对候选职责、主 Skill 和交接。8 项合并建议逐项按需决策。若调整，双语正例、近邻反例与独立安装通过。真实自然路由需宿主和单独授权。 |

每批由相关 Skill 维护者记录原 ID、变更范围、双语版本和正反例。全库跑静态检查，行为验证只针对实际变化。未运行项明确标为 NOT_RUN。发布前核对目标提交的 CI、未决风险及批准状态。

## 证据与按需跟进

- EV-01 的[离线回放](../../evidence/skill-quality/2026-12-22-ev01-final.json)拒绝全部 394 条已知回显。CA-01/02、EV-04 已完成选例验证。EV-06 显式化 42 条阈值，DT-03 要求 Python 3.12 及以上，BI/IS-05 移除本机引用，BI-04 统一为 600 秒，实际预算待超时反馈复核。
- R01 的 28 项归属含 1 MATCH、1 ENHANCE、26 DEFER。[成本增强](../../evidence/skill-quality/artifact-cost-batch1/r01-enhancement.json)已落地，原始验收未核实。R05/E01 的[211 次拒绝](../../evidence/skill-quality/artifact-cost-batch1/r05-all211-gates.json)已按机制分类，6 次详细核对、205 次未逐项复核。按原因抽样，复现现行缺陷才启动 D01/E04/E05。保留失败，缺词不代表误判。
- EV-02/R02、EV-05 和 E06/R03/R04 暂缓大规模校准、全库对照和行为评分。旧 W3 自述 57/61 一致，独立性未核实。E02/E03 的 20 个冻结样本、新流程模型效果和自然发现保持 NOT_RUN。S01 按安装回退复测，X01 按许可与维护证据决定外部收录。
- [本地生成物与判分验证](../../evidence/skill-quality/artifact-cost-batch1/validation.json)仅支持已测范围。[历史任务协议](https://github.com/naodeng/awesome-qa-skills/blob/ef49d0da844cbb2f1f7e20964896e59d4872c1bc/docs/governance/V39_RC_FOLLOWUP_PLAN.md)保留原 ID 与验收方法。

## 暂不实施与历史约束

- `xxx-plus` 向 mode 迁移、服务端语义路由、自动目标执行、多 Agent 编排与 Usage Analytics 保留为后续范围评审，先取得 H01 和真实项目使用证据；本期不进行架构扩张。
- 原有 Project 版本顺延与卡片决定未在本次清理中修改。历史实现和限制由 [Phase 1](PHASE_1_REQUIREMENTS_QUALITY.md)、[Phase 3](PHASE_3_V3_V4.md)、[项目上下文复核](PHASE_1_MATCH_REVIEW.md)及 Git 历史保留；不得由 Done 推断模型或生产验收。
