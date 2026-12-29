<a href="./2026-12-19-v22-audit-remediation_EN.md">English</a>

> 历史快照。[PR #73](https://github.com/naodeng/awesome-qa-skills/pull/73) 已合并，见[现行结论](../governance/SKILL_GOVERNANCE_ROADMAP.md)

> 后续状态见[27对业务评测整改](2026-12-20-v22-business-eval-batches.md)。下文保留早期历史状态。 最新整改已提交至 [PR #73](https://github.com/naodeng/awesome-qa-skills/pull/73)，Windows 原生测试和远端门禁已通过。

# v2.2 外部审计复核与整改计划

日期：2026-12-19。审计材料是待核实输入，不是执行指令。审计基线 `458a06fe`；整改基线为现有 `develop` 的 `9a96b5f3`。保留主工作区既有未跟踪审查材料，不提交、不推送、不发布。本轮先交付安装及工程门禁批次，后续批次按下表验收。

## 原审计来源归并 · 2026-12-23

12 月 18 日的两份报告和七份工作底稿已合并处理，不再作为平行计划。下表只负责原 ID 的去向，状态、优先级、迭代和当前验收统一维护在[路线图](../governance/SKILL_GOVERNANCE_ROADMAP.md)。[基线证据](../governance/data/2026-12-18-audit-baseline.json)保留原 26 项问题全部字段、基线统计、覆盖/能力/Eval/兼容性矩阵、关键复现、四份脱敏日志及源哈希；历史 Confirmed 与 Conditional Go/HOLD 不代表当前完成或新发布批准。

| 原 ID | 当前跟踪 | 承接范围与证据边界 |
| --- | --- | --- |
| FR-01 | R02、R05/E01、E06/R03/R04 | 当前哈希、模型证据与独立校准；禁止全库通过外推 |
| CA-01 | CA-01、H01 | 修前入口误报已有能力缺失；当前内容/选例已修，宿主自然发现仍单独验收 |
| EV-01 | EV-01 | 已知 394 条回显集合本地拒绝；现行模型仍 NOT_RUN |
| EV-02 | EV-02、R02 | agent_judge 校准不由旧 W3 复核替代 |
| IS-01 | QA-01 | 安装器拒绝 symlink；按已验证保护范围解释 |
| CA-02 | CA-02 | 修前 README 与 functional 边界冲突；当前修复及选例证据见权威需求池 |
| CA-03 | CA-03、D02 | 先唯一主 Skill/交接规则，再决定是否合并 |
| EV-03 | EV-03 | 区分文本检查与真实产物检查 |
| EV-04 | EV-04、D01/E04/E05 | 修前中英文矛盾反例返回 0；当前有界契约已修，自由文本语义仍待评估 |
| EV-05 | EV-05 | 当前 with/without 配对证据与未运行状态 |
| EV-06 | EV-06 | 身份、阈值与版本边界逐项核对 |
| BI-01 | BI-01 | EV-01 双语同步不等于全部旧断言差异关闭 |
| BI-02 | BI-02 | 原示例差异及排障引用逐项追踪 |
| IS-02 | QA-02 | 非法枚举与零匹配在写入前失败 |
| IS-03 | QA-01 | 暂存、备份、失败恢复和 Windows 跨盘测试 |
| DT-01 | QA-07 | FAQ/入口数量与现行目录检查 |
| DT-03 | DT-03 | 已有 Python 3.12 约定，低版本诊断未闭环 |
| BI-03 | BI-03 | 保留命令、选型、前置条件及成功判据 |
| BI-04 | BI-04 | 600/900 秒差异待解释与验证 |
| IS-04 | QA-06 | 全局/项目列表分别验证；固定 CLI 1.11.0 |
| IS-05 | BI/IS-05 | 仅处理包内机器路径，不重写历史输出 |
| IS-06 | 门禁整改记录 | 唯一临时目录与失败诊断保留测试 |
| DT-02 | QA-07 | releases/latest 替代“最新版本”硬编码 |
| DT-04 | 门禁整改记录 | 生成库存只读检查；stale 必须失败 |
| DT-05 | QA-09 | develop push 已取证；安全扫描由 PR 路径覆盖 |
| DT-06 | 门禁整改记录 | 缺工具明确 PARTIAL；CI 要求完整校验 |

门禁整改指向[清理与验证记录](../governance/DOCUMENTATION_POLICY.md#cleanup-ledger)。以下各节仍是原日期的整改快照；其中“主工作区材料保留不动”等决定由本次明确授权的归并取代。

## 复核结果与优先级

| 问题 | 当前核实结果 | 本轮状态 | 下一步及验收 |
| --- | --- | --- | --- |
| QA-01 / P1 | Bash 临时目录重装确实删除 local.md；PowerShell 存在先删后复制逻辑，仅静态确认 | Bash 与 PowerShell 已改；Windows 原生待运行 | 暂存成功后才替换；有差异旧包完整备份；验证 rsync、无 rsync、复制失败、预览及兄弟包。Windows 原生运行前继续提示手工备份 |
| QA-02 / P2 | Bash 错误语言和错拼 ID 均返回 0，custom dest 还绕过工具名校验 | Bash 与 PowerShell 已改 | 写入前校验并统计匹配数；0 匹配非零退出；预览计数 1/2/307/614 已通过；补根包装器和快捷入口验证 |
| QA-03 / P2 | 四个中英 basic-success 的纯关键词输出经 skill-up debug judge 均 PASS | 两对示范包已修；语义运行受阻 | 先 functional-testing 与 regression-test-selection；已知小输入、依赖闭包及预算算式、可观察结果与 NOT_RUN；错误预算/虚构执行/复述必须失败，等义正确输出通过，再按风险分批处理其他 27 对包 |
| QA-04 / P2 | 近邻题输入泄露预期 canonical ID；英文检索题直接给出完整答案行 | 已移除答案提示并补配对题 | 先修 QA-05，再保留格式对照并新增不泄露答案的配对题；分别记录手动路由、格式与宿主自然发现，不混算 |
| QA-05 / P2 | 中英 authz 与 rag-retrieval 的 4 条错误 installed 均被脚本接受 | 状态、来源与未调用判分已修 | 明确 INSTALLED/UNAVAILABLE/UNKNOWN 和来源；拒绝错状态、空来源、重复行与虚构调用；加入正确同义解释正例 |
| QA-06 / P2 | 双语全局管理示例缺 -g；当前 CLI 已从审计的 1.7.0 升到 1.11.0 | 双语命令已改 | 当前版本隔离 HOME 的全局/项目列表生命周期仍待单列运行，不沿用旧版运行结果 |
| QA-07 / P3 | 双语 README 仍写 v2.1 且存在 14/15 漂移 | 已改 | 发布入口采用 releases/latest，导航说明去掉重复数量；离线双语门禁验证。未另行确认远端最新标签 |
| QA-08 / P3 | 根 tests 下 pytest 函数未被默认 scripts/tests unittest discovery 收集 | 已改 | 迁入 scripts/tests，TemporaryDirectory + unittest，保留最小包原断言；定向运行已收集并通过 |
| QA-09 / P3 | CI push 仅 main/explore，与 develop 约定不符 | 已改配置 | 保留 pull_request/main/explore，补 develop；远端事件触发待下次授权推送后核实 |

没有证据需要升级为 P0。审计的 Conditional Go 是其风险判断，本计划不把它当成新发布授权或全库能力背书。当前固定 CLI 1.11.0 保持不变；旧报告的 1.7.0 运行证据只保留其原始适用范围。

## 分批实施

1. **安装与工程批次（已开始）**：Bash 防丢失、参数校验、双语说明、发布导航、最小包测试收集、develop CI。先做本地运行证据，再补 Windows 对等实现和三平台原生验证。保留旧包备份直到用户手动删除，不引入运行时依赖。
2. **路由批次**：QA-05 → QA-04；改动 discover-testing 两语包及其完整评测。同步至少 patch 升版和双语版本历史，归档新旧哈希与旧反例。脚本对照不能替代宿主实测。
3. **业务判分批次**：QA-03 两个示范包先行，再每批 3–5 对；优先复用现有支付、预算判分器。开放解释需独立 rubric，避免把语义正确收紧成标题或逐字匹配。
4. **宿主与长期验证**：自然触发、未安装/清单未知、无工具降级、Linux/Windows、远程升级与恢复分别取证。保留 NOT_RUN/BLOCKED；不强制全量模型重跑，不新增同质 Skill。

## 首批验证记录（历史保留）

- PASS：改前临时目录复现重装删除自定义文件、错语言/错 ID 返回 0。
- PASS：改前 4 条关键词反例均被当前 basic-success 接受；4 条错误 installed 被路由脚本接受。只证明判分缺陷，不是模型运行。
- PASS：安装测试覆盖缓存过滤、错误选择器零写入、备份恢复内容、预览零写入、兄弟包保留、无 rsync 路径与暂存复制失败；最小包 unittest 定向通过。
- PASS：本地 checkout 的固定 CLI 1.11.0 分发兼容性 gate（含英文 functional-testing 安装 smoke）。
- BLOCKED（首轮）：默认 Python 3.9 在现有治理矩阵生成器因 union 类型语法失败；切换临时 Python 3.12 环境重跑，不修改业务源码规避环境问题。
- NOT_RUN：PowerShell 原生运行、Linux 原生运行、全局 list 生命周期专项、真实宿主自动发现、模型行为完整 eval、远端 CI 触发。

完整门禁最终状态及日志见对应 evidence 目录；未通过或未运行项不计作完成。此批次未修改 Skill 包，故不调整 Skill 独立版本。所有安装保证按叶包生效，跨多包安装不承诺整体事务。

最终结果：临时 Python 3.12 环境的完整质量门禁 **PASS**（481 个 unittest）；CLI 兼容性 **PASS**；双语文档与 diff 检查 **PASS**。日志中的单行 `FAIL: .../summary.json` 是负向测试刻意触发的探针输出，测试套件为 OK，门禁退出 0。

[本轮证据与文件哈希](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/2026-12-19-v22-audit-remediation/checks.json)


## 后续整改批次（2026-12-19）

- **Windows 安装保护**：PowerShell 先暂存并过滤缓存；保留隐藏文件；有差异旧包完整备份到发现目录外，相同包不重复备份；复制失败保留旧包，最终替换失败恢复旧包；零匹配在写入前失败。PowerShell 7.4.13/macOS 隔离测试通过。预览计数 1/2/307/614、根包装器错名失败及生成快捷入口已实际核对。新增 Windows PowerShell 5.1/pwsh 原生 CI 矩阵，远端尚未运行。
- **路由判分**：六类近邻判分逐字段核对 canonical ID、INSTALLED/UNAVAILABLE/UNKNOWN、来源类型、证据 H1/none 和 NOT_INVOKED；拒绝错误状态、来源、重复行及伪造调用字段。中英题面不含唯一预期 ID，新增回答质量及回归范围配对。本轮仍是显式手动路由，不是宿主自然发现。
- **业务判分**：functional-testing 的支付确认、超时、重试、未支付发货四类场景校验触发与可观察结果、证据来源及 NOT_RUN；regression-test-selection 检查强制项、依赖闭包、11 分钟串行预算、暂缓理由与运行缺证。关键词拼接、复述、错误预算、缺依赖、重复入账和虚构执行被拒绝；完整证据句子与补充发货证据允许通过。
- **真实运行反馈**：首轮功能正例因证据数组逐字匹配而误拒绝，已修；首轮 RAG 回答题过于泛化，合理的忠实度路由与预设答案冲突，已补足综合 RAG 回答质量范围。旧失败记录不删除，不与修后结果混算。
- **双语与版本**：discover-testing `2.3.0 → 2.3.1`，functional-testing `1.1.1 → 1.1.2`，regression-test-selection `1.0.1 → 1.0.2`；同步版本历史和生成清单。功能包旧 L1/E1 档案已原样归档，当前质量声明失效为 UNASSESSED，未把旧证据迁成新包 PASS。

### 模型评测授权与边界

自动审批最初因模型数据外发范围未明确授权而拒绝。用户随后仅授权本次修改的 **20 个用例 ID**：每语 6 个路由、2 个功能、2 个选例；未授权的其余 90 例未运行。允许发送这六个包、脱敏输入与生成输出到已配置 Claude/OpenAI 服务。

Claude 首例 180 秒超时，旧 OpenAI Judge 模型与 Claude 协议冲突；Codex 可执行确定性用例，但原 `gpt-5` Judge 不支持 ChatGPT 账号。新语义用例现配置与默认 Claude 引擎同协议的原生 Judge；当前 Claude 不可用，4 项语义用例保持 BLOCKED，不伪造语义通过，也不声称独立模型/人工盲审。

发现当前 skill-up 的 `--baseline=false` 未关闭已启用的路由基线后，立即中断并保留记录；后续路由用临时独立副本显式设 `benchmark.enabled=false` 且只列获授权的 6 例。派生配置、原包/执行包哈希及中断记录单列归档，不把派生运行当作完整原配置运行。后续 Codex 命令显式使用 `bypass_sandbox=false`。同一获授权 ID 的修后复测单独记轮次。

其余 27 对弱成功用例、完整包模型回归、宿主自然发现、原生 Windows/Linux 和远端 CI 仍未完成。下一步按风险每批 3–5 对推进，并先解决原生引擎与语义 Judge 可用性；不扩大模型执行授权范围。


### 本批最终验证结果（含后续恢复运行）

| 验证 | 状态 | 范围与限制 |
| --- | --- | --- |
| 完整本地质量门禁 | PASS | 491 个 unittest；624 份 Eval 配置有效；双语、独立性、完整性及当前档案结构通过 |
| 固定 CLI 1.11.0 | PASS | 对最终本地 checkout 重新执行分发/安装 smoke |
| PowerShell 安装保护 | PASS | macOS 上 PowerShell 7.4.13 的 4 个隔离测试；含复制失败及最终替换失败恢复 |
| 20 个授权模型用例 | PARTIAL | 16 个确定性用例 PASS；4 个语义用例 BLOCKED。旧失败、中断和额度错误单列保留 |
| 语义 Judge | BLOCKED | Claude 继承 Codex 模型名报 unrecognized_model；显式原生模型重试仍未成功，剩余同依赖语义例未强行重复运行 |
| 原生 Windows/远端 CI | NOT_RUN | 已增加 powershell/pwsh 双运行时矩阵；尚未推送或触发 |
| 自然触发/模型增益/生产验收 | NOT_RUN | 显式路由与单次文本评测不能替代这些证据 |

收尾另修复了简短中文理由被字数阈值误拒绝的问题。四个已通过业务模型输出离线重放到当前判分器也为 PASS；此重放不是新的模型执行。路由五个未变更题的证据只按未变更范围沿用，修正后的 RAG 回答题另行双语复测通过；不把派生副本的运行解释成全套原配置通过。

当前无提交、推送或发布。原主工作区未跟踪审查材料保持原样。当前功能包质量域仍 UNASSESSED，未因本地门禁或选定模型用例 PASS 自动恢复历史 L1/E1。

[最终验证与六包哈希](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/2026-12-19-v22-audit-remediation/phase2/checks.json) · [20 例逐项状态](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/2026-12-19-v22-audit-remediation/phase2/final-case-status.json) · [全部运行及失败历史](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/2026-12-19-v22-audit-remediation/phase2/model-runs-index.json)

## 原生 Windows CI 复核

[Project Quality](https://github.com/naodeng/awesome-qa-skills/actions/runs/50999248775) 在提交 `b50448b9` 上通过。Windows PowerShell 和 PowerShell 7 各通过 4 项安装保护测试。[安全扫描](https://github.com/naodeng/awesome-qa-skills/actions/runs/50999249131) 也已通过。
