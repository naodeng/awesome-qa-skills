<div align="right"><a href="./2026-12-19-process-document-cleanup_EN.md">English</a></div>

# 全项目过程文档与过程文件清理

## 2026-12-23 · 九份本地历史审计材料

按用户明确授权核对 main 工作区九份未跟踪材料。两份 Review 与 README 的重复介绍/索引退役；ISSUES.md 与 issues.json 的所有字段逐项一致，保留后者内容；两份 JSON、矩阵和必要复现归并为[单份基线证据](../../evidence/skill-quality/2026-12-18-audit-baseline.json)。七份 Markdown 和两份 JSON 原路径均删除，不新建 archive 或平行报告。

26 个原始 ID 全部接回[审计对照](2026-12-19-v22-audit-remediation.md)和[权威需求池](../governance/SKILL_GOVERNANCE_ROADMAP.md)，补回 CA-01/02/03、EV-02/03/04/05/06、BI-01/02/03 和 DT-03 的未闭环要求。旧清单里“尚未开始整改”、CLI 1.7.0 和下一补丁建议不再指导当前执行；原建议、验收与历史结果仅按对应基线保存。

删除前校验原九份文件 SHA-256；证据保留脱敏后的原问题与汇总完整解析值、五张历史矩阵、关键复现和四份完整日志，以及原始/脱敏内容哈希。除个人主目录和机器临时目录外不改写历史结果。另四份 Git 忽略的本地原始日志原位保留，不删除；它们不是新增的四份未跟踪文档。原文件未进 Git，不能声称从历史提交恢复全文；有用内容的去向由证据中的 source_documents 登记。

本轮只改项目文档和证据，未改 Skill、安装器或判分逻辑，不升 Skill 版本。在该文档清理基线 `fcf7c0e9`，CA-01 内容和 EV-04 矛盾反例仍未修复，不能因删除旧报告而关闭；后续修复与选例证据见[权威需求池](../governance/SKILL_GOVERNANCE_ROADMAP.md)。验证结果见基线证据 validation（整理时）与 pre_submission_validation（提交前完整门禁）；未执行新的模型或外部目标测试。


## 2026-12-22 复核 · ec0ba6d8

按 git ls-files 和仓库相对链接检查器扫描 18,833 个跟踪路径、3,195 份 Markdown。docs 下 468 份 Markdown 无字节相同组。检查范围为本地路径，未验证外部网址、页内锚点或逐篇语义等价。

| 处理 | 范围与结论 |
| --- | --- |
| Keep | 保留 27 份计划、26 份设计、生成视图、共享契约和历史证据。 |
| Update | 对齐贡献门禁、安装指引、维护规则、导航和覆盖引用。新增四对双语门禁登记。 |
| Merge | QA-01–09 与 v3.9-RC 优先级汇入[路线图](../governance/SKILL_GOVERNANCE_ROADMAP.md)，保留原验收细节。 |
| Archive | 12 月 19 日审计与 20 日业务批次的中英文记录均原位标注历史快照，保留证据路径与哈希。 |
| Delete | 移除 7 份已替代的实施计划和 1 份交接副本，共 66,940 字节。另移除无引用的零字节占位文件 bug-report-formats.txt。 |
| Pending | 资源模板的 26 处旧链接随合并退役。历史运行输出的 15 处运行时路径按原样保留。 |

341 项候选对账得到 266 个精确匹配、35 个别名、40 个未知。12 个 P1 未知项已有[延期决定](2026-12-05-v39-rc-p1-unknown-semantic-review.md)。由 R01 追踪证据缺口，不因名称未知直接新增包。

[EV-01 回放](../../evidence/skill-quality/2026-12-22-rule-echo.json)仅覆盖主套件中显式单 judge、类型为 rule_based 且有 prompt 的用例。中文 207、英文 187 条接受回显。两条 YAML 数字令牌导致 JSON 解码失败，仅在调试输入中将 120 转为字符串后两条均拒绝回显。本次验证判分器，和此前 128 条模型选例分母不同。

### 退役步骤与证据去向

原文件可按日期和主题从提交 `ec0ba6d8` 的 `docs/superpowers/plans/` 追溯。未删除历史运行文件。

- 2026 年 8 月 3 日和 20 日 · 初期有 58 个入口已升级、10 套试点评测。[编写指南](../../skills/SKILL_AUTHORING.md)及现行 skill-prose-review、skill-change-verification、skill-prose-trim 包替代创建步骤。后续模型验证归入 E01/E02。
- 9 月 13 日和 16 日 · 初始 79 对盘点、16 个虚拟域、20 条匹配与合并关系分别追溯到 [Registry](../governance/skill-governance-registry.yaml)、[域定义](../governance/virtual-domains.yaml)与[复核视图](../governance/PHASE_0_MATCH_MERGE_REVIEW.md)。静态覆盖不能证明运行质量。
- 9 月 19 日 · [路线图](../governance/SKILL_GOVERNANCE_ROADMAP.md)保留排期调整和门禁计数。
- 11 月 6 日 · [Project #4 收口记录](../governance/PROJECT_4_SKILL_CARDS_CLOSEOUT.md)覆盖 23 张卡和 21 个候选（EXISTING 9、MATCH 2、MERGE 10），只改状态。实施计划记载测试通过 412 项，生成的收口记录为 414 项，两者均记载 Eval 348/348。数量差异原因未核实。本批未变更行为，也未声称运行模型。
- 独立交接说明并入 [AGENTS.md](../../AGENTS.md)，双语导航直接指向该入口。
- 二次整合将 15 对旧提示词的方法和检查清单并入同名包，按领域提供可选示例，移除旧角色设定、重复指令和旧目录。见[场景索引](../README.md)。原稿可按 ec0ba6d8 追溯。
- [生成器](../../scripts/upgrade_audit_business_evals.py)的 1 份源夹具和[工作流校验器](../../scripts/validate_workflow_contracts.py)的 6 份输入原位保留。其余 69 份资源按用途整合为包内场景、格式样例和离线示例，旧示例的外站依赖和失效入口不延续。

本次整合共移除 100 份旧文件（30 份旧提示词、1 份旧索引、69 份资源）。下方早期快照中的保留决定仅适用于当时版本。23 对包同步升版后，原 128 条 Luna Max 选例中 120 条源包哈希仍匹配。functional-testing 和 regression-test-selection 各 4 条仅作旧版记录，未重跑模型。

[逐项迁移记录](../../evidence/skill-quality/2026-12-22-content-migration.json)保存 100 份已合并文件与 7 份保留文件的原始 SHA-256、处理决定和目标路径。完整门禁 527 项中 526 通过、1 项 Windows 专属测试跳过。CLI、6 份 JSON 示例及空记录反例、4 份 XML、JavaScript 语法通过。未运行 Selenium 浏览器、Cucumber、云 CI 平台或新的模型评测。

## 早期基线


在 `b42f89b01b3ac315d9c1452436c484fbabb9fe1b` 对全仓 18412 个已跟踪路径盘点：检查文本中的文件名/路径引用、内容完全重复组、脚本/CI 消费者及现行包和契约替代关系。这是静态依赖盘点，不代表逐项证明所有历史计划已完成；不能仅因无引用就删除。

## 删除已过期的实施步骤

八个工具专属包及八个角色/阶段包均有中英文现行实现；其现行 Skills、保留的设计及作者指南替代内嵌创建步骤，不删除实际运行结果。两份旧 CLI 计划描述已过期的 1.7.0 范围和命令，现行集成/安装文档、可执行门禁及 1.11.0 探针已取代。下列四份计划无对应英文文件，清理前没有仓库内文件名/路径入站引用，未发现脚本或 CI 消费这些计划。

| 删除路径 | 字节数 | 清理前入站引用 |
|---|---:|---:|
| `docs/superpowers/plans/2026-08-07-tool-specific-testing-skills.md` | 42530 | 0 |
| `docs/superpowers/plans/2026-08-11-role-stage-quality-skills.md` | 27211 | 0 |
| `docs/superpowers/plans/2026-09-19-v1-5-skills-cli-implementation.md` | 4744 | 0 |
| `docs/superpowers/plans/2026-09-20-v2-skills-cli-integration.md` | 3847 | 0 |

## 精简元数据与保留证据

两份归档 npm package 元数据保留 name、version、engines、dependencies、bin、license、repository，仅去掉无关开发脚本、关键词及包发布信息；未删除耗时、失败、完整性或审计观测。归档 MANIFEST 已重算。其他分发基线文件，包括准备失败、慢速收包、trace、复现和最终验证摘要，全部保留。

所有 Skill/Eval 包、质量运行证据、重复运行输出（即使内容一致）、历史质量报告、现行治理生成视图及输入均保持不变。重复输出可能属于不同运行；生成文件可能由门禁消费。旧兼容资源及用途未确定的历史计划保留。main 工作区原有未跟踪修改不动。

删除/精简内容共 84,499 字节，尚未扣除本份简短双语记录。不改写 Git 历史，旧文件可从基线提交追溯。这次保守清理不能声称显著改善 clone 速度。完整本地盘点只作为审查工件，不另提交大批过程数据。

## 验证

PASS：完整质量门禁、477 项单元测试、双语文档、受保护路径 diff 检查及归档 MANIFEST 哈希。未修改 Skill 包，行为 Eval 重放为 SKIPPED。不推送、不改写历史。

## 补充：实验资料收敛

15 份辅助测量/元数据文件按原文件名无损合并至 `evidence/skill-distribution/2026-12-19-baseline/measurements.json`，删除原文件前已逐项校验解析值完全相等。`size.json` 保留所有汇总及前 30 大文件，将冗长重复路径清单改为出现次数、冗余字节及两条代表路径；完整旧清单可从前序 Git 提交追溯。原始网络失败、三份 leaf trace、更新结果、缺陷复现及最终 P1 验证继续保留。引用与 MANIFEST 同步更新；前文保留状态描述首次清理，本节记录后续收敛。

收敛验证 PASS：完整质量门禁（477 项测试）、双语引用、15 个合并分区解析值完全相等、体积统计总量不变及 MANIFEST 哈希。基线归档由 28 份文件减为 14 份，296,909 字节减为 233,601 字节，减少 63,308 字节。

## 其余项目文件复核

检查根目录素材、旧提示词、resources、安装器、脚本、测试、CI 及生成视图。删除下列五份无引用的一次性脚本：两份针对已不存在的 `_external` 结构，三份会覆盖早期固定 Eval 配置/用例且不走版本生命周期。其目标现行用例文件均确认存在，没有删除活跃 Eval 或质量证据，也未执行这些脚本重新生成或覆盖 Skill。

| 删除脚本 | 字节数 | 文件名/模块名入站引用 |
|---|---:|---:|
| `scripts/migrate_external_to_local_refs.py` | 3653 | 0 |
| `scripts/optimize_skills_links_and_snapshots.py` | 6830 | 0 |
| `scripts/write_a2_eval_cases.py` | 26689 | 0 |
| `scripts/write_a3_eval_cases.py` | 27628 | 0 |
| `scripts/write_pilot_eval_cases.py` | 15713 | 0 |

保留 `scaffold_tool_specific_skills.py`：`test_skill_version_generation.py` 仍导入。31 份 legacy 提示词是已声明兼容内容，且并非当前 prompt 的完全相同副本；根目录图片由双语 README 引用，均保留。工作流公共 Schema/模板由文档、校验器和测试使用；Skill 内副本保障独立安装。安装快捷脚本与生成视图是公开入口或门禁维护产物，保留。不因缺少入站引用就删除用途不确定的手动工具。

补充验证 PASS：126 个现行目标用例文件保留，Skill/Eval/evidence 无 diff；双语检查、完整质量门禁及 477 项测试通过。删除脚本源码共 80,513 字节。
