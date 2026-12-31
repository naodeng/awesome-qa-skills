<div align="right"><strong>🇨🇳 中文</strong> | <a href="./SKILL_GOVERNANCE_ROADMAP_EN.md">🇬🇧 English</a></div>

# Skill 治理与长期路线图

本页统一维护当前需求和后续迭代。全库静态检查，按变化核对内容，按需验证行为。

## 治理原则

先匹配再增强，最后才新增。核心 QA、工程化 QA、生产质量和 AI 质量通过目录与矩阵导航，保持包名和独立安装边界稳定。

## 当前基线

当前发布基线为 [v2.6](https://github.com/naodeng/awesome-qa-skills/releases/tag/v2.6)，共 317 对中英文 Skill。[PR #87](https://github.com/naodeng/awesome-qa-skills/pull/87) 已合并。QA-01–05 和 DOC-01–03 已交付 API CI 修复、隔离安装检查和双语首页目录。

- **已验证** · [审计](../reviews/2026-12-19-v22-audit-remediation.md) QA-01/02/08/09。安装保护、空匹配和测试收集见 [PR 门禁](https://github.com/naodeng/awesome-qa-skills/actions/runs/51006328353)，Windows 双运行时各 9 项含真实跨盘。[develop 推送](https://github.com/naodeng/awesome-qa-skills/actions/runs/51006325400)触发成功。QA-06/07 的全局作用域和发布入口已复核，CLI 1.11.0 隔离安装后项目列表为空，全局仅 functional-testing，移除后为空。
- **限定范围完成** · QA-03/04/05 见[业务批次](../reviews/2026-12-20-v22-business-eval-batches.md)与[运行索引](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/2026-12-20-v22-business-batches/luna-max/index.json)。复算 108+20 条选例均 PASS，归档存在且迁移前源包哈希相符。64 次尝试中保留 3 次失败。同模型判分、显式路由只支持选例结论。Claude 路径仍受环境阻塞，当前无需重试。 场景迁移升版后，受影响包的旧记录只作历史证据，需重新执行才能证明现行版本。
- **不再适用** · 旧 CLI 1.7.0 作为当前门禁、W3 全量重跑和由单轮推断稳定率均不纳入计划。暂未发现新增 P0，若可复现丢包、源包改写或错误放行，暂停对应交付，先补失败用例和双语回归。

## 当前需求池

| 优先级与阶段 | ID 与价值 | 范围、依赖及验收 |
| --- | --- | --- |
| P0 · 按缺陷触发 | 安装、数据与判分安全 | 发现丢包、覆盖源文件或可复现错误放行时阻断相关交付。先保留失败输入，修复后同输入通过，错误对照仍须拒绝。 |
| P1 · v2.7 | RUN-01/02/03 · 本地冒烟通过 | 双语验证 JMeter 5.6.3 单样本、Newman 6.2.1 回环和 Playwright 1.58.2 无浏览器测试。保留报告反例。未验证负载、浏览器 E2E 或模型行为。 |
| P1 · v2.7 | RUN-04 · 脚本盘点完成 | 核查 38 对带脚本的包，含 14 对 Shell 入口。相关问题由 RUN-05/06/07 跟进。 |
| P1 · v2.7 | RUN-05/06/07 · 离线验证通过 | Supertest 与 pytest 先检查依赖。已验证 20 对包的外部模板转换、源文件保护和 JMeter、Playwright 只读安装报告路径。Gatling 使用替身验证报告，真实 Scala 启动器集成未运行。 |
| P1 · 维护 | 文档与工程规范 | 维护者把现行规则归到[文档策略](DOCUMENTATION_POLICY.md)和脚本。双语入口、链接、独立安装、配置与质量门禁通过。按影响同步 Matrix、索引、安装入口与贡献说明。 |
| P1 · 完整性 | BI-01/02/03、EV-03 | 已筛查 15 对示例和 22 对参考资料差异，已清理空入口、重复参考和历史跳转页。剩余路径差异涉及 8 对可选示例和 1 对参考资料（`requirements-analysis` 英文包的故障排查指南）。原 42 对包的 78 项断言差异按使用影响复核，不要求逐字对齐。后续仅对影响使用的差异补双语正反例。生成型包验证实际产物、来源与失败路径。路径一致不证明语义一致。 |
| P2 · 使用体验 | H01、CA-03、D02 | 依据误路由反馈核对候选职责、主 Skill 和交接。8 项合并建议逐项按需决策。若调整，双语正例、近邻反例与独立安装通过。真实自然路由需宿主和单独授权。 |

每批由相关 Skill 维护者记录原 ID、变更范围、双语版本和正反例。全库跑静态检查，行为验证只针对实际变化。未运行项明确标为 NOT_RUN。发布前核对目标提交的 CI、未决风险及批准状态。

## 迭代与退出条件

1. **治理收尾 P1**。按[发布标准](SKILL_GOVERNANCE_V1.md#release-checks)检查文档、静态门禁、安装和目标提交 CI。合并与发布分别确认。
2. **完整性维护 P1**。按中英文实际包核对目录、链接、示例和版本。发现缺陷时先补失败用例，独立复制后复测。历史运行不补录。
3. **体验改进 P2**。由真实反馈触发常用流程、易混淆路由和生成物验证。确认入口、交接与可检查结果后结束。全库模型评分不作为发布条件。

## 证据与按需跟进

- EV-01 的[离线回放](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/2026-12-22-ev01-final.json)拒绝全部 394 条已知回显。CA-01/02、EV-04 已完成选例验证。EV-06 显式化 42 条阈值，DT-03 要求 Python 3.12 及以上，BI/IS-05 移除本机引用，BI-04 统一为 600 秒，实际预算待超时反馈复核。
- R01 的 28 项归属含 1 MATCH、1 ENHANCE、26 DEFER。[成本增强](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/artifact-cost-batch1/r01-enhancement.json)已落地，原始验收未核实。R05/E01 的[211 次拒绝](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/artifact-cost-batch1/r05-all211-gates.json)已按机制分类，6 次详细核对、205 次未逐项复核。按原因抽样，复现现行缺陷才启动 D01/E04/E05。保留失败，缺词不代表误判。
- EV-02/R02、EV-05 和 E06/R03/R04 暂缓大规模校准、全库对照和行为评分。旧 W3 自述 57/61 一致，独立性未核实。E02/E03 的 20 个冻结样本、新流程模型效果和自然发现保持 NOT_RUN。S01 按安装回退复测，X01 按许可与维护证据决定外部收录。
- [本地生成物与判分验证](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/artifact-cost-batch1/validation.json)仅支持已测范围。[历史任务协议](https://github.com/naodeng/awesome-qa-skills/blob/ef49d0da844cbb2f1f7e20964896e59d4872c1bc/docs/governance/V39_RC_FOLLOWUP_PLAN.md)保留原 ID 与验收方法。

## 暂不实施与历史约束

- `xxx-plus` 向 mode 迁移、服务端语义路由、自动目标执行、多 Agent 编排与 Usage Analytics 保留为后续范围评审，先取得 H01 和真实项目使用证据；本期不进行架构扩张。
