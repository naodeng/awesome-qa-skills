<div align="right"><a href="./2026-12-19-skill-distribution-performance-review_EN.md">🇬🇧 English</a></div>

归档说明：保留第一阶段结论与状态。P1 实施见[安装排障与远程探针](../integrations/SKILLS_INSTALL_TROUBLESHOOTING.md)。归档证据为测量 JSON、三次 leaf Git trace 和更新日志的精选副本；已脱敏本机路径与主机名，摘要在证据 MANIFEST.json 中。完整本机实验工件不加入仓库。

# Awesome QA Skills 安装与分发性能专项审查

状态：第一阶段技术探索；未实施整改。日期：2026-12-19 UTC。

## 1. 根因分析

原始用户日志只有 Clone 300 秒超时，未提供当时 CLI 版本、网络、完整日志，因此不能回溯认定唯一根因。当前证据定位到 Git 数据传输路径：本地安装全部成功；独立浅克隆三次中两次超过 330 秒仍在收包，最后进度分别约 8.51 MiB / 24 KiB/s 和 3.11 MiB / 31 KiB/s；同时也出现远程单 Skill 约 7–9 秒成功的样本。仓库内容量与网络波动可能共同影响，未证实是服务器限速、运营商、代理或其他链路因素。330 秒是实验程序期限，不是复现 CLI 的 SKILLS_GIT_CLONE_TIMEOUT。

**已确认的独立缺陷：最新 CLI 的稀疏优化在本库会回退。** 1.11.0 对 leaf URL 先 partial clone，随后为检查符号链接，对所有祖先 pathspec 执行递归 ls-tree。因为祖先包含 skills，它列出整个 skills 树，输出 1,083,823 字节；Node execFile 默认上限为 1,048,576。原样本地执行稳定报 ERR_CHILD_PROCESS_STDIO_MAXBUFFER；增大实验缓冲后可读完，且该树没有符号链接。三个远程 leaf trace 都出现“部分克隆 → ls-tree → 全仓浅克隆”，第一例被 90 秒实验预算中断，后两例成功。这解释最新 leaf 路径失去优化，不能当作原始故障已定根因。

**CI 缺口：** 当前 workflow 将 SKILLS_CLI_PACKAGE 指向 checkout，只覆盖本地发现和英文单 Skill smoke；GitHub checkout 成功不等于 skills add 的远程 clone 成功。另有运行环境差异：两个下载的 npm 包均声明 node >=22.20.0，而 workflow setup-node 配置为 20。这里只确认元数据不一致，未执行 Node 20 或声称现有 CI 失败。

## 2. 仓库体积

审查 main 提交：458a06feb2d14014eac477a10cc23a58c0f08f4a，与实验 ls-remote HEAD 一致。现有未跟踪审查资料未改动。HEAD 共 49,616,346 字节（47.318 MiB）、18,375 个文件路径。文件系统 du 约 .git 240 MiB、skills 44 MiB，包含分配块和本地忽略产物，不能当成下载量。

| Directory | Tracked MiB | Paths |
|---|---:|---:|
| docs | 18.307 | 796 |
| skills | 14.028 | 8304 |
| evidence | 9.042 | 1651 |
| installers | 3.214 | 7369 |
| scripts | 1.166 | 121 |
| resources | 0.561 | 76 |
| legacy-prompts | 0.497 | 31 |

Git 本地对象：pack 231.54 MiB，松散对象 1.57 MiB；本地所有引用可达的独特 blob 共 24,302 个、逻辑大小 336,347,865 字节。此数字包含本地 refs 可达历史，不代表远端历史或 depth=1 的流量。最大历史 blob 约 2.55 MB，主要是质量评分报告。

EN 7,409,061 字节，ZH 7,267,878 字节，各 307 Skills；Skill 内 evals 4,708,944 字节、prompts 3,428,863 字节、scripts 1,649,506 字节。后三项与语言分组重叠，不可相加。docs+evidence 为 28,677,536 字节，约占 HEAD 57.8%。installers 有 7,369 个小文件，体积 3,370,641 字节，路径与 checkout 开销也值得监控。

最大的当前文件是中英文最终质量评分报告（各约 2.55 MB）、治理 registry（2.52 MB）和历史 runtime evidence（1.76 MB）。完整前 30 见 size.json。相同 blob 的工作树冗余约 3.48 MB，主要是各 Skill 自带脚本、eval 模板和少量证据副本；Git 本身会按对象去重。独立安装要求使部分重复必要，不建议据此删除共享副本、有效 Eval 或证据。未认定任何文件可直接安全删除；生成产物应先查生产者、消费者与可重建性。

## 3. 安装性能探索基线

环境：Darwin arm64、Apple Git 2.54.0、Node 26.15.1、npm 11.21.3、Python 3.12。npm 官方 registry 查询 latest=1.11.0；固定版 1.7.0。CLI 使用下载的官方 npm 包和运行依赖直接启动，版本固定；禁止 lifecycle 脚本安装依赖。首次沙箱内 DNS 不可用，网络实验经沙箱外执行后能够连接。这是工具环境差异，不能归因为用户网络。

每次使用新目标目录、新临时 HOME，关闭 telemetry，未改真实工具安装。依赖预先安装，因此下表不含 npx 冷下载耗时。操作系统页缓存、GitHub/CDN 缓存与出口区域未受控，HTTP_PROXY 等环境变量未设置不能证明不存在系统代理。部分网络组交叠运行，因此数据只作探索样本，不能据此做严格 A/B 提速倍数或性能 SLA。

| CLI | Operation | Seconds (three trials) | Result |
|---|---|---|---|
| 1.7.0 | local list | 0.203, 0.138, 0.139 | 3/3 |
| 1.7.0 | local single | 0.16, 0.149, 0.152 | 3/3 |
| 1.7.0 | local all | 0.875, 0.877, 0.826 | 3/3 |
| 1.7.0 | local zh-single | 0.16, 0.152, 0.138 | 3/3 |
| 1.11.0 | local list | 0.111, 0.101, 0.107 | 3/3 |
| 1.11.0 | local single | 0.109, 0.112, 0.111 | 3/3 |
| 1.11.0 | local all | 0.67, 0.695, 0.672 | 3/3 |
| 1.11.0 | local zh-single | 0.169, 0.117, 0.119 | 3/3 |

| CLI / method | Operation | Seconds | Completed within harness budget |
|---|---|---|---|
| 1.11.0 | remote leaf | 90.088 (censored), 31.653, 10.896 | 2/3 |
| 1.7.0 | remote single | 8.915, 7.349, 7.313 | 3/3 |
| 1.11.0 | remote single | 7.465, 7.647, 7.858 | 3/3 |
| 1.7.0 | remote list | 90.016 (censored), 90.018 (censored), 5.963 | 1/3 |
| 1.7.0 | remote all | 8.743, 7.993, 8.021 | 3/3 |
| 1.11.0 | remote list | 5.727, 6.399, 6.145 | 3/3 |
| 1.11.0 | remote all | 8.201, 7.968, 7.698 | 3/3 |
| git | shallow clone | 330.007 (censored), 330.007 (censored), 4.943 | 1/3 |
| git | manual partial + sparse | 3.376, 3.442, 3.805 | 3/3 |

单 Skill 与全量分别是 --skill functional-testing 和 --skill '*' -g -a codex -y；显式选择 Codex 避免交互/多 Agent 因素。中文单 Skill 使用本地 skills/zh 源。list 为“启动+发现+输出”，不是纯 discovery 时间；远程 list 还含 clone。measurements.json (`clone-stages.json` section) 给出远程 clone 单独时间，纯 discovery 的独立计时 NOT_RUN。对照小仓库 octocat/Hello-World 三次 clone 为 1.207、1.688、1.343 秒，只证明相同实验期间存在可用 GitHub Git 路径。

两个版本本地全量各安装 307 个英文 Skill，逐文件核对 4,109 个文件哈希，全部相同；英文单 Skill 52 个文件、中文 68 个文件，三次各自完全一致。远程单 Skill 成功样本也校验了 52 个文件。完整性只针对当前提交的安装文件，不等于 Skill 行为或模型评测。

手工 partial+sparse 三次保留完整 leaf（含 Eval），pack 文件合计均 1,257,880 字节。这是磁盘 pack 大小，不是 TLS/HTTP 实际线速下载量。真实 wire bytes、运营商/大陆网络测试、严格串行无并发基线均 NOT_RUN；不把新目标目录等同于无缓存互联网。中断样本是 HARNESS_TIMEOUT，不能当作 CLI 自身 90 秒超时。未给 n=3 样本作总体可靠性推断。

| CLI | Update case | Exit / status | Seconds |
|---|---|---|---:|
| 1.7.0 | update | 0 | 1.366 |
| 1.11.0 | update | 0 | 1.409 |
| 1.11.0 | update-from-1.7 | 0 | 1.471 |

更新命令退出 0 仍需读日志判断更新是否真的检查/执行。原始日志见 extra-*update*。本地安装明确不同：1.7.0 没有对应全局锁记录；1.11.0 记录本地来源，但 update 提示 Local path 不能自动检查。远程旧锁到新版的无变更检查只证明本次路径，不等于真实内容变更、回滚、离线、篡改或跨来源迁移通过。

补充：以本地源隔离网络 Clone，使用每组全新 npm cache 后立即复用同一 cache，两个版本各三组 npx 安装冷/热对照均通过。下表含 npm 启动和本地单 Skill 安装，不可与远程 direct-node 数值相加冒充完整冷启动远程测试；互联网/CDN 和 OS 缓存仍未受控。

| CLI | npm cache | Seconds (three trials) | Result |
|---|---|---|---|
| 1.7.0 | cold | 3.326, 3.299, 3.248 | 3/3 |
| 1.7.0 | warm | 0.784, 0.778, 0.775 | 3/3 |
| 1.11.0 | cold | 2.503, 2.752, 2.595 | 3/3 |
| 1.11.0 | warm | 0.667, 0.728, 0.671 | 3/3 |

独立浅克隆成功样本耗时 4.943 秒，磁盘 .pack 为 11,278,895 字节；含索引的 git count-objects size-pack 为 11.34 MiB。与 sparse 的磁盘包体积可对照，但不等于真实 wire bytes。

远程全量成功样本均核对 307 个 Skill / 4,109 个文件，无差异；远程 list 在 1.7.0 的前两次因 90 秒预算中断，第三次成功。两版本全局 update 日志均确认 up to date，旧 1.7.0 锁交给 1.11.0 也确认 up to date；三个更新后副本的文件哈希仍一致。这是无变更检查的 PASS，实际变更传播仍 NOT_RUN。

## 4. 分发方案比较

| 方案 | 收益与成本 | 身份/更新影响 | 建议 |
|---|---|---|---|
| 保留原地址，排障与本地 fallback | 最小改动；超时变量只用于恢复 | 远程身份不变；本地更新有差异 | 第一优先 |
| 上游修复 sparse ls-tree 缓冲问题 | 避免新版 leaf 多做一次 clone；需上游验证 | 可继续原 owner/repo；leaf 路径的锁需回归 | 高优先调查 |
| 清理当前工作树 | 降 payload/路径数量；需使用证据 | 原地址不变；不能删除有效证据 | 有依据后小步做 |
| 每 Skill/语言 release archive | 少量文件按需取；需 manifest/校验/完整资源 | 手动解压不自动等价 CLI 更新/统计 | 优先离线原型 |
| 同仓分发分支 | 不另建 owner/repo，branch 完整小树 | source/ref/skillPath 变化仍需锁与统计验证 | 第二阶段候选 |
| 独立仓库 | 隔离开发体积；双仓同步与安全成本较高 | owner/repo 改变，不能假设 ID/统计继承 | 暂缓 |
| Well-known HTTP | 可避开 git；需文件列表、digest 与发布同步 | host 来源身份，不自动继承 GitHub 审计/统计 | 只做沙盒探索 |

仅在临时目录按 HEAD 生成完整 archive 测量（没有删 Eval/资源，也没有发布）：

| Temporary archive (complete tracked scope) | Bytes |
|---|---:|
| full-skills.tar.gz | 4384469 |
| en-skills.tar.gz | 2084403 |
| en-functional.tar.gz | 22059 |
| zh-functional.tar.gz | 41160 |

这说明轻量产物具有潜力，未证明其在 CLI HTTP 安装、更新或统计上可用。先保留完整 leaf，只有引用/运行验证通过后才考虑剔除开发文件。

## 5. 最小必要优化建议

推荐先保留仓库与默认安装地址，补充能区分 DNS、ls-remote、收包、discovery 的诊断说明与明确的本地更新限制；将超时延长列为临时恢复措施。建立独立远程探针，继续让 PR 本地门禁验证 checkout。向上游准备可复现 sparse 缓冲问题的最小材料，未经授权不提交 issue。短期需要时可文档化手工部分克隆+本地安装，但要明确其源记录差异，不能宣称自动更新等价。

暂不删除文件、改写历史、升级 pin、迁移仓库或创建分发分支。是否新增 release 下载包，应在确认方案后再实施。

## 6. TDD 与安装回归验收计划

1. 先为上游 sparse 问题建立 >1 MiB tree 的失败用例，并覆盖阈值两侧、祖先/目标路径符号链接与命令失败回退；修复必须保留现有符号链接安全策略，避免仅无限放大缓冲。
2. 对选定产物先建立完整文件清单与哈希失败用例，覆盖缺 prompt、references、scripts、agents、Eval 与坏相对链接；保留完整 leaf 是首个可验证目标。
3. 固定 SHA、CLI 1.7.0 与候选版、受支持 Node 版本；EN/ZH 分开 target，覆盖 discovery、英文/中文单个、307 全量、copy/symlink、项目/全局锁、升级旧锁。
4. 真实更改源副本后检查 update 的变更传播、二次幂等、上游删除、离线失败与锁保持；远程 GitHub、branch、HTTP 各自验证。测试不能以“exit 0”替代内容与锁断言。
5. 清洁 runner 分开计时 npm bootstrap、clone、discovery、copy/link、audit 和 update。每组至少三次；冷包缓存与热包缓存各自运行，记录网络、流量口径和失败日志；大陆网络需真实独立 runner，限速模拟只能作为补充。
6. 实施后运行仓库质量 gate、CLI compatibility gate；若 Skill 包发生变化同步双语 patch 版本和历史，并运行相关 skill-up。此次无代码/Skill 改动，项目质量门禁及行为 eval 为 SKIPPED，不声称 CI 已运行。

## 7. skills.sh 数据与安全审计兼容性

1.7.0 已支持 /.well-known/agent-skills/index.json 与旧 /.well-known/skills/index.json；非 GitHub HTTP 源有无需 git 的安装路径，也有 digest 驱动的 update 实现。因此不能说 Well-known 不支持更新。

但来源身份不同：GitHub 为 owner/repo；Well-known 标识取 hostname（去 www.），不是 URL 路径。以同 host 的不同路径分语言不会自动支持同名 Skill 并存。锁记录包含来源 URL/路径及 hash/digest 等，改分支、仓库或 host 均需实测，不能直接重写已有锁冒充迁移完成。

源码中 GitHub audit 请求依赖可解析的 owner/repo 和 public 判断；HTTP 源不会自动继承同样的 GitHub 审计展示。安装 telemetry 与 audit 是独立流程；本地源通常不走安装 telemetry，Well-known 上报 host 来源与 URL map。实验已关闭 telemetry，既不会用这些样本增加统计，也不能验证平台统计归并。

平台怎样计算/合并安装量、Skill ID、历史 audit 展示属于服务端规则，本次没有后台权威证据，标为 BLOCKED/待平台确认。迁移验收需记录原 owner/repo/canonical name、URL、平台 ID 与 audit 页面映射，取得平台说明并在沙盒验证，不能从客户端源码推断统计保留。

## 8. 分阶段整改与验收状态

| 阶段 | 交付/验收 | 当前状态 |
|---|---|---|
| P0 探索 | 体积、版本源码、重复安装样本、稀疏缺陷复现、CI 差距、方案比较 | 已提供；限制见第 3 节 |
| P1 最小整改，待确认 | 排障文档双语、单独远程 smoke/探针、受支持 Node、上游复现材料 | NOT_RUN；本次未实施 |
| P2 产物沙盒，待确认 | 同 SHA 完整 leaf archive/同仓 branch/Well-known 对照；文件与 update/锁回归 | NOT_RUN；未发布 |
| P3 发布决策 | 大陆/其他网络、冷/热缓存、平台统计与审计书面确认、回滚路径 | BLOCKED 于环境与平台证据 |

远程成功率受控环境全通过、单个 30 秒/全量 120 秒可保留为候选目标，不是现有结果或已承诺门禁；先建立串行基线再确定阈值。体积增长先告警而非任意硬阻断；远程波动与确定性包缺损应分开报告。未提交、未 push，main 和既有工作区保持原状。

## Sources / 一手来源

- [Pinned 1.7.0 clone and timeout implementation](https://github.com/vercel-labs/skills/blob/7407f3893ad4dceab546ac002c3ef806e4000c73/src/git.ts).
- [1.11.0-era sparse implementation, immutable source snapshot](https://github.com/vercel-labs/skills/blob/97dc068369c333513f644050f39315cb745d73d4/src/sources/git.ts). Npm tarballs inspected locally are the authority for measured CLI runs.
- [Pinned discovery](https://github.com/vercel-labs/skills/blob/7407f3893ad4dceab546ac002c3ef806e4000c73/src/skills.ts), [add / telemetry / audit integration](https://github.com/vercel-labs/skills/blob/7407f3893ad4dceab546ac002c3ef806e4000c73/src/add.ts).
- [Pinned well-known provider](https://github.com/vercel-labs/skills/blob/7407f3893ad4dceab546ac002c3ef806e4000c73/src/providers/wellknown.ts), [update implementation](https://github.com/vercel-labs/skills/blob/7407f3893ad4dceab546ac002c3ef806e4000c73/src/update.ts).
- [Node child_process documentation](https://nodejs.org/api/child_process.html#child_processexecfilefile-args-options-callback): execFile defaults maxBuffer to 1 MiB.
- [Owning CI workflow at reviewed commit](https://github.com/naodeng/awesome-qa-skills/blob/458a06feb2d14014eac477a10cc23a58c0f08f4a/.github/workflows/project-quality.yml), [compatibility gate](https://github.com/naodeng/awesome-qa-skills/blob/458a06feb2d14014eac477a10cc23a58c0f08f4a/scripts/check_skills_cli_compatibility.sh).

Selected tables, Git traces, update logs and the buffer reproduction are in [evidence](https://github.com/naodeng/awesome-qa-skills/tree/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-distribution/2026-12-19-baseline/). JSON stores per-trial observations; no benchmark failures are silently discarded. Setup failures before runtime dependencies were provisioned are retained in the `local-setup-failed.json` section of measurements.json and excluded from installation success denominators.

证据收敛说明：辅助测量现已按原文件名无损合并到 `measurements.json`。`size.json` 保留目录汇总、前 30 大文件和重复数量/样例，移除展开的重复路径列表。慢速克隆原始日志、三份 leaf trace、更新日志、缺陷复现及最终 P1 摘要继续保留，历史结论和失败观测不变。
