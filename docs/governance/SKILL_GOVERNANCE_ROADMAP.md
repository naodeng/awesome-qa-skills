<div align="right"><strong>🇨🇳 中文</strong> | <a href="./SKILL_GOVERNANCE_ROADMAP_EN.md">🇬🇧 English</a></div>

# Skill 治理与长期路线图

本页统一维护当前需求和后续迭代。全库静态检查，按变化核对内容，按需验证行为。

## 治理原则

先匹配再增强，最后才新增。核心 QA、工程化 QA、生产质量和 AI 质量通过目录与矩阵导航，保持包名和独立安装边界稳定。

## 当前基线

[v2.7](https://github.com/naodeng/awesome-qa-skills/releases/tag/v2.7) 共 317 对双语 Skill。[PR #88](https://github.com/naodeng/awesome-qa-skills/pull/88) 更新了 26 对。RUN-01–07 盘点 38 对带脚本的包，其中 14 对有 Shell 入口。已验证 6 对工具入口和 20 对模板转换。Gatling 使用替身，JMeter 使用单个离线样本，Playwright 未启动浏览器。负载、浏览器 E2E 和模型评测均为 NOT_RUN。

- **已验证** · [审计](../reviews/2026-12-19-v22-audit-remediation.md) QA-01/02/08/09。安装保护、空匹配和测试收集见 [PR 门禁](https://github.com/naodeng/awesome-qa-skills/actions/runs/51006328353)，Windows 双运行时各 9 项含真实跨盘。[develop 推送](https://github.com/naodeng/awesome-qa-skills/actions/runs/51006325400)触发成功。QA-06/07 的全局作用域和发布入口已复核，CLI 1.11.0 隔离安装后项目列表为空，全局仅 functional-testing，移除后为空。
- **限定范围完成** · QA-03/04/05 见[业务批次](../reviews/2026-12-20-v22-business-eval-batches.md)与[运行索引](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/2026-12-20-v22-business-batches/luna-max/index.json)。复算 108+20 条选例均 PASS，归档存在且迁移前源包哈希相符。64 次尝试中保留 3 次失败。同模型判分、显式路由只支持选例结论。Claude 路径仍受环境阻塞，当前无需重试。 场景迁移升版后，受影响包的旧记录只作历史证据，需重新执行才能证明现行版本。
- **不再适用** · 旧 CLI 1.7.0 作为当前门禁、W3 全量重跑和由单轮推断稳定率均不纳入计划。暂未发现新增 P0，若可复现丢包、源包改写或错误放行，暂停对应交付，先补失败用例和双语回归。

## 当前需求池

| 优先级与阶段 | ID 与价值 | 范围、依赖及验收 |
| --- | --- | --- |
| P0 · 按缺陷触发 | 安装、数据与判分安全 | 发现丢包、覆盖源文件或可复现错误放行时阻断相关交付。先保留失败输入，修复后同输入通过，错误对照仍须拒绝。 |
| P1 · v2.8 | RUN-08 · 只读安装 | 先检查 Postman 和 Gatling。将双语包分别复制到只读目录，用离线替身验证可写外部路径与权限不足两种情况。要求包外生成本次报告、源包不变、写入失败不报成功。复用 JMeter 和 Playwright 对照。 |
| P1 · v2.8 | EV-03 · 转换产物 | 在 RUN-06 基础上选取 `functional-testing` 和 `test-reporting`。从包外将含中文、逗号和空单元格的小样本转为 JSON 和 CSV，解析核对字段值与行数。重复执行不加 `--overwrite` 时保留已有产物，任何情况下都保护源文件。 |
| P1 · v2.8 | BI-01/02/03 · 示例可用性 | 按下方两组独立复制，核对前置条件、命令、产物及失败行为。历史 42 对包的 78 项断言差异仅在影响这些步骤时复核。每个修复都须有双语复现用例。 |
| P2 · 按需 | RUN-09 · Gatling | 依赖兼容的 Scala 启动器及获准的本机回环模拟服务。验证一次冒烟和缺报反例，记录启动器版本与本次 HTML 路径。环境不足时保留 NOT_RUN，不推断 SLO 达标。 |
| P2 · 反馈触发 | H01、CA-03、D02 · 路由 | 从可复现的误路由出发，每种语言验证一个目标请求、一个相邻反例、交接和独立安装。8 项合并建议仅在确认重叠时重审。自然路由需宿主和单独授权。 |

每批由相关 Skill 维护者记录原 ID、变更范围、双语版本和正反例。全库跑静态检查，行为验证只针对实际变化。未运行项明确标为 NOT_RUN。发布前核对目标提交的 CI、未决风险及批准状态。

## 迭代与退出条件

1. **v2.8 第一批**。先执行 RUN-08 和 EV-03，再检查 `api-testing`、`functional-testing`、`automation-testing`、`performance-testing` 的示例。确认缺陷时保留失败输入，修复后双语复测。
2. **v2.8 第二批**。复用首批检查，覆盖 `accessibility-testing`、`bug-reporting`、`mobile-testing`、`security-testing` 及 `requirements-analysis` 英文故障排查参考。将等效说明、可选差异、缺失步骤分类写入 PR，只补影响实际使用的内容。
3. **发布验收**。遵循[文档策略](DOCUMENTATION_POLICY.md)和[发布标准](SKILL_GOVERNANCE_V1.md#release-checks)。要求无未解决 P0，两批均有处理结论，版本同步，全量静态与离线回归、CLI 安装和 CI 通过。未触发的 P2 顺延，无需全库模型评测。

## 证据与按需跟进

- EV-01 的[离线回放](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/2026-12-22-ev01-final.json)拒绝全部 394 条已知回显。CA-01/02、EV-04 已完成选例验证。EV-06 显式化 42 条阈值，DT-03 要求 Python 3.12 及以上，BI/IS-05 移除本机引用，BI-04 统一为 600 秒，实际预算待超时反馈复核。
- R01 的 28 项归属含 1 MATCH、1 ENHANCE、26 DEFER。[成本增强](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/artifact-cost-batch1/r01-enhancement.json)已落地，原始验收未核实。R05/E01 的[211 次拒绝](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/artifact-cost-batch1/r05-all211-gates.json)已按机制分类，6 次详细核对、205 次未逐项复核。按原因抽样，复现现行缺陷才启动 D01/E04/E05。保留失败，缺词不代表误判。
- EV-02/R02、EV-05 和 E06/R03/R04 暂缓大规模校准、全库对照和行为评分。旧 W3 自述 57/61 一致，独立性未核实。E02/E03 的 20 个冻结样本、新流程模型效果和自然发现保持 NOT_RUN。S01 按安装回退复测，X01 按许可与维护证据决定外部收录。
- [本地生成物与判分验证](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/artifact-cost-batch1/validation.json)仅支持已测范围。[历史任务协议](https://github.com/naodeng/awesome-qa-skills/blob/ef49d0da844cbb2f1f7e20964896e59d4872c1bc/docs/governance/V39_RC_FOLLOWUP_PLAN.md)保留原 ID 与验收方法。

## 暂不实施与历史约束

- `xxx-plus` 向 mode 迁移、服务端语义路由、自动目标执行、多 Agent 编排与 Usage Analytics 保留为后续范围评审，先取得 H01 和真实项目使用证据；本期不进行架构扩张。
