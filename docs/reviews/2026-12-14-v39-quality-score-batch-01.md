<div align="right"><strong>🇨🇳 中文</strong> | <a href="./2026-12-14-v39-quality-score-batch-01_EN.md">🇬🇧 English</a></div>

# v3.9-RC 九维质量评分：第 1 批（历史草案，已并入全量评分）

**历史状态：分批复核草案。** 用户随后指示一次性完成全部项目；这 5 项已采用本报告建议分数写入 Registry，并纳入[全量评分报告](2026-12-14-v39-quality-score-final.md)。本文件保留当时的详细证据说明。依据已确认的六档锚点分别评分：每维分数为满分的 0%、20%、40%、60%、80% 或 100%。候选/生命周期状态不加减分。

## 证据状态与建议总分

五项的 EN/ZH Skill、主 Prompt、Eval 配置与 case、`agents/openai.yaml` 均已检查，并核对了适用的 workflow、reference、template 和辅助脚本。当前 readiness 中没有这五项的语言目标，已审计 W3 manifest 中也没有这五项的当前包观测；因此本批只评价静态设计，建议 `quality_score.state=PARTIALLY_SCORED`。缺少运行证据不扣任一静态维度分；也不据此给出 Stable/Beta 等正式等级。Registry 当前记录仍为 `NOT_SCORED`；旧 Quality Score 均无历史基线。

表格中的包内简写路径分别指向 `skills/en/testing-workflows/<skill>/...` 与 `skills/zh/testing-workflows/<skill>/...`；治理文档路径为仓库根目录下的相对路径。

| Registry 顺序 | Skill | EN 静态设计分 | ZH 静态设计分 | canonical 暂定下限 | 建议状态 | 当前 `eval_execution` |
| ---: | --- | ---: | ---: | ---: | --- | --- |
| 1 | `tdd-quality-workflow` | 92/100 | 92/100 | 92/100 | `PARTIALLY_SCORED` | `UNASSESSED` |
| 2 | `daily-testing-workflow` | 83/100 | 83/100 | 83/100 | `PARTIALLY_SCORED` | `NOT_RUN` |
| 3 | `discover-testing` | 88/100 | 88/100 | 88/100 | `PARTIALLY_SCORED` | `NOT_RUN` |
| 4 | `multi-role-quality-synthesis` | 95/100 | 95/100 | 95/100 | `PARTIALLY_SCORED` | `NOT_RUN` |
| 5 | `product-quality-perspective` | 89/100 | 89/100 | 89/100 | `PARTIALLY_SCORED` | `NOT_RUN` |

canonical 暂定下限按 EN/ZH 总分较低者计算，只有两种语言都具备当前包运行证据后才形成正式分级。以下每行的分数顺序均为 **EN / ZH**；相同分值来自分别审查后两端落在同一锚点，并非将一端分数复制给另一端。

## 1. `tdd-quality-workflow`

证据：EN/ZH `SKILL.md`（When to use / Workflow / Core constraints，17、21、28 行）；主 Prompt（Inputs and scope、Phase evidence、Test effectiveness，5、9、19 行）；`workflow.yaml`（44 行）；`output-templates/tdd-evidence-report.md`（9 行）；`evals/eval.yaml`（9 行）及 8 个 case/独立 grader。当前 execution 为 `UNASSESSED`；本次未发现有效当前包 readiness/W3 记录。

| 维度（满分） | 建议分 EN / ZH | 证据文件与位置（EN / ZH） | 理由、缺口与置信度 |
| --- | ---: | --- | --- |
| Problem Value（15） | 15 / 15 | `SKILL.md:17`；`prompts/tdd-quality-workflow.md:5` | 聚焦 Red/Green/Refactor 可核验性与测试有效性，用户问题和交付价值具体。缺口：未发现实质静态缺口。置信度：高。 |
| Scope Clarity（10） | 8 / 8 | `SKILL.md:21`、`:28`；`workflow.yaml:44` | 明确覆盖实施与只读审查、授权、非目标及状态边界。缺口：workflow 各阶段标为 `read_only`，但名称含 Green/Refactor/Evidence 且主 Prompt 允许授权后执行，执行语义略有歧义。置信度：高。 |
| Input Quality（10） | 10 / 10 | `prompts/tdd-quality-workflow.md:3`、`:9` | 指定行为、验收、约定、授权、运行记录和来源；缺失写 `UNKNOWN`，dirty 状态也要求可追溯。缺口：未发现实质静态缺口。置信度：高。 |
| Analysis Depth（15） | 12 / 12 | `prompts/tdd-quality-workflow.md:11`、`:19` | 阶段按各自证据判断，并处理收集失败、零测试、回归、变异测试和可选门禁。缺口：测试有效性评估给出风险要点，但没有项目化分析量表；这是可配置边界。置信度：高。 |
| Output Actionability（15） | 15 / 15 | `SKILL.md:42`；`output-templates/tdd-evidence-report.md:9` | 模板要求范围、阶段、命令/结果/版本/来源、限制、门禁和后续动作，能直接用于审查与交接。缺口：未发现实质静态缺口。置信度：高。 |
| Evidence Quality（10） | 10 / 10 | `prompts/tdd-quality-workflow.md:9`、`:13` | 状态定义绑定实际运行、退出码、测试数和源版本；明确不从后续 Green 倒推 Red。缺口：未发现实质静态缺口。置信度：高。 |
| Reusability（10） | 8 / 8 | `SKILL.md:36`；`workflow.yaml:44` | 主 Prompt、模板和独立 case grader 可在不同项目复用。缺口：workflow 含外部 Skill ID，并与只读阶段权限存在语义耦合；独立复制时需按需解释或忽略 workflow 编排。置信度：中。 |
| Eval Coverage（10） | 10 / 10 | `evals/eval.yaml:9`；`evals/cases/red.yaml`、`evals/cases/missing.yaml`、`evals/cases/setup.yaml`、`evals/cases/injection.yaml`、`evals/cases/mutation.yaml` | 8 个 EN/ZH 对应 case 覆盖完整周期、证据缺失、环境错误、未执行、提示注入和变异结果；grader 校验阶段状态和证据字段。缺口：静态覆盖完整，但没有本批当前包运行记录。置信度：高。 |
| Documentation（5） | 4 / 4 | `SKILL.md:36`；`agents/openai.yaml:5`；`output-templates/tdd-evidence-report.md:1` | 入口、主 Prompt、模板、元数据和双语内容完整。缺口：ZH `agents/openai.yaml` 的 `default_prompt` 保留英文。置信度：高。 |

## 2. `daily-testing-workflow`

证据：EN/ZH `SKILL.md`（When to Use / Core Constraints / Progressive Disclosure，19、31、39 行）；主 Prompt（阶段与门禁、handoff、输出，15、26、39、71 行）；`reference.md`、`workflow.yaml`、6 个 case、多个输出模板及转换/解析脚本。当前 execution 为 `NOT_RUN`；本次未发现有效当前包 readiness/W3 记录。

| 维度（满分） | 建议分 EN / ZH | 证据文件与位置（EN / ZH） | 理由、缺口与置信度 |
| --- | ---: | --- | --- |
| Problem Value（15） | 15 / 15 | `SKILL.md:19`；`prompts/daily-testing-workflow.md:3` | 明确解决单日 QA 节奏、门禁、缺陷和收口交接。缺口：未发现实质静态缺口。置信度：高。 |
| Scope Clarity（10） | 8 / 8 | `SKILL.md:31`；`prompts/daily-testing-workflow.md:39`；`workflow.yaml:58` | 明确自己负责阶段与门禁，细项交给类型 Skill；红环境不得声称执行成功。缺口：workflow 的 execute 步骤仍标 `read_only`，与执行阶段名称及授权执行的表述需要读者理解其仅负责编排/交接。置信度：高。 |
| Input Quality（10） | 8 / 8 | `prompts/daily-testing-workflow.md:9`、`:58` | 覆盖目标、环境、缺陷、容量和限制；信息不全时提供草案并标假设。缺口：每日 pass criteria 需用户按项目定制，输入字段没有统一机器可读 schema。置信度：高。 |
| Analysis Depth（15） | 12 / 12 | `prompts/daily-testing-workflow.md:15`、`:26`、`:103` | 6 阶段有进入/退出条件，含启动、午间、收口门禁，并适配夜班和容量。缺口：对多目标争抢资源的取舍仍依赖用户补充的容量和优先级信息。置信度：高。 |
| Output Actionability（15） | 12 / 12 | `prompts/daily-testing-workflow.md:51`、`:71`；`output-templates/template-json.json:1` | 输出范围、队列、门禁、当前阶段、下一 Skill、风险和收口，模板支持常见格式。缺口：模板偏通用 QA 报告，不完全映射七段日计划结构。置信度：高。 |
| Evidence Quality（10） | 8 / 8 | `prompts/daily-testing-workflow.md:28`、`:32`；`evals/cases/review-red-night-shift.yaml:8` | 明确把环境就绪和执行结果绑定可观察证据，阻塞保持 `NOT_RUN/BLOCKED`。缺口：Prompt 没有统一规定日计划事实的来源 ID/版本字段。置信度：高。 |
| Reusability（10） | 8 / 8 | `SKILL.md:39`；`scripts/convert_formats.py:218`；`scripts/parse_formats.py:123`；`scripts/xlsx_reader.py` | 有格式模板、转换和解析脚本，且脚本与 Skill 同目录。缺口：多格式脚本未作为本轮行为证据运行；独立复制时需一并保留 XLSX 读取辅助模块。置信度：中。 |
| Eval Coverage（10） | 8 / 8 | `evals/eval.yaml:17`；`evals/cases/edge-incomplete-input.yaml`、`evals/cases/review-red-night-shift.yaml`、`evals/cases/review-unstarted-p0.yaml`、`evals/cases/review-unregistered-close-failure.yaml` | 6 个双语 case 覆盖成功、信息不全、门禁/交接、夜班红环境和 P0 收口风险，包含 rule-based 与 agent judge。缺口：样例数量有限，部分 agent judge 判据较宽；当前包未运行。置信度：中。 |
| Documentation（5） | 4 / 4 | `SKILL.md:39`；`reference.md:1`；`README.md:7`；`agents/openai.yaml:5` | 双语入口、阶段映射、使用说明和模板齐全。缺口：ZH OpenAI 元数据的 short description 使用英文；README 安装脚本说明依赖仓库根目录。置信度：高。 |

## 3. `discover-testing`

证据：EN/ZH `SKILL.md`（路由边界、可用性、加载顺序，19、25、29、36 行）；主 Prompt（澄清、可信可用性、组合路由、决策和交付，9、26、32、86、147 行）；生成型 `reference.md`；包含当前 307 canonical ID 的 inventory；34 个 case。当前 execution 为 `NOT_RUN`；本次未发现有效当前包 readiness/W3 记录。

| 维度（满分） | 建议分 EN / ZH | 证据文件与位置（EN / ZH） | 理由、缺口与置信度 |
| --- | ---: | --- | --- |
| Problem Value（15） | 15 / 15 | `SKILL.md:19`；`prompts/discover-testing.md:3` | 在执行前把 QA 请求路由到正确 Skill，解决混合阶段、多方向和错误泛化推荐。缺口：未发现实质静态缺口。置信度：高。 |
| Scope Clarity（10） | 8 / 8 | `SKILL.md:29`、`:36`；`prompts/discover-testing.md:32` | 规定路由和 handoff，不代替目标 Skill 执行；主 Skill 唯一、辅助最多一个。缺口：依赖大量 route 表和共享 inventory，路由重叠时需要模型综合选择。置信度：高。 |
| Input Quality（10） | 8 / 8 | `prompts/discover-testing.md:18`、`:26` | 请求目标、阶段、交付形状、约束及可信 Host 可用性均有输入定义；缺目标时先澄清。缺口：Host 清单没有固定输入 schema，ID inventory 本身不能证明当前安装。置信度：高。 |
| Analysis Depth（15） | 15 / 15 | `prompts/discover-testing.md:32`、`:40`、`:86` | 先判能力阶段，再结合组合路由、workflow/type、专长、工具链、辅助和缺口；覆盖 AI 子域及不可用能力。缺口：未发现实质静态缺口。置信度：高。 |
| Output Actionability（15） | 12 / 12 | `prompts/discover-testing.md:147`、`:168` | 输出 route、唯一主/辅、理由、假设、下一步和交接输入；模糊输入有固定澄清路径。缺口：输出结构以自然语言为主，JSON 只在适配器需要时附加。置信度：高。 |
| Evidence Quality（10） | 8 / 8 | `prompts/discover-testing.md:26`、`:30`、`:80`；`references/skill-capability-inventory.json`（`snapshot_date`、`installation_evidence`） | 明确区分 ID 存在、Host 可用、UNKNOWN/UNAVAILABLE，并禁止虚构运行结果。缺口：inventory 是静态快照，当前 Host 状态必须另取可信证据。置信度：高。 |
| Reusability（10） | 8 / 8 | `SKILL.md:25`、`:44`；`reference.md:3` | 自包含 reference 与完整本地 ID inventory，独立使用时有明确规则。缺口：inventory 是 2026-11-30 快照，虽含 307/307 当前 canonical ID，仍需随 Registry 维护；workflow 中四步的 `depends_on` 均为空。置信度：中。 |
| Eval Coverage（10） | 10 / 10 | `evals/eval.yaml:13`；`evals/cases/`（34 项） | 34 个双语 case 覆盖成功、澄清、路由邻近项、组合路线、可用性、AI 能力缺口和注入；22 rule-based、11 script、1 agent judge。缺口：静态套件未在本批运行。置信度：高。 |
| Documentation（5） | 4 / 4 | `SKILL.md:44`；`reference.md:1`；`agents/openai.yaml:5`；`references/skill-capability-inventory.json` | Prompt、reference、输出格式和元数据丰富且双语。缺口：ZH `agents/openai.yaml` 的 display name 仍为英文；inventory 维护日期需明确刷新。置信度：高。 |

## 4. `multi-role-quality-synthesis`

证据：EN/ZH `SKILL.md`（输入、规则、输出契约，23、27、35、45 行）；主 Prompt（校验、分类、确定性合并、严重度、no-new-facts，19、26、36、48、56 行）；workflow；9 个 case，其中 8 个 agent judge、1 个脚本 grader。当前 execution 为 `NOT_RUN`；本次未发现有效当前包 readiness/W3 记录。

| 维度（满分） | 建议分 EN / ZH | 证据文件与位置（EN / ZH） | 理由、缺口与置信度 |
| --- | ---: | --- | --- |
| Problem Value（15） | 15 / 15 | `SKILL.md:17`、`:19`；`prompts/multi-role-quality-synthesis.md:3` | 明确解决同一质量阶段多角色报告的合并、冲突和可追溯性问题。缺口：未发现实质静态缺口。置信度：高。 |
| Scope Clarity（10） | 10 / 10 | `SKILL.md:27`、`:35`；`prompts/multi-role-quality-synthesis.md:19` | 只处理已提供报告；不同 stage 阻断合并；不调用角色 Skill、不代替决策。缺口：未发现实质静态缺口。置信度：高。 |
| Input Quality（10） | 10 / 10 | `SKILL.md:23`；`prompts/multi-role-quality-synthesis.md:5`、`:21` | 明确 source_id、stage、role、事实、证据及分析字段；缺 source_id 有本地 locator 规则；缺 stage 是阻断项。缺口：未发现实质静态缺口。置信度：高。 |
| Analysis Depth（15） | 15 / 15 | `prompts/multi-role-quality-synthesis.md:26`、`:36`、`:48`、`:56` | 分类事实/约束/分析项，限定等价合并条件，保留来源联合、冲突、少数高严重度和无新事实边界。缺口：未发现实质静态缺口。置信度：高。 |
| Output Actionability（15） | 15 / 15 | `SKILL.md:45`；`prompts/multi-role-quality-synthesis.md:62` | 固定 12 个输出区块，发现、分歧、阻塞、问题、行动和来源均可追溯。缺口：未发现实质静态缺口。置信度：高。 |
| Evidence Quality（10） | 10 / 10 | `SKILL.md:35`；`prompts/multi-role-quality-synthesis.md:40`、`:56` | 强制每项引用 source_id，分开事实/推断/项目约束，明确禁止补造事实和来源。缺口：未发现实质静态缺口。置信度：高。 |
| Reusability（10） | 8 / 8 | `SKILL.md:43`；`prompts/multi-role-quality-synthesis.md:7` | 不依赖角色 Skill，适用于多角色报告并能声明可选视角缺失。缺口：输入以文本字段约定表达，没有独立机器校验 schema。置信度：高。 |
| Eval Coverage（10） | 8 / 8 | `evals/eval.yaml:13`；`evals/cases/`（9 项） | 覆盖正常合并、冲突、缺少可选角色、PM 覆盖、来源并集、跨 stage、版本身份和相似标题不同条件。缺口：未见“没有任何报告”专门 case；当前包未运行。置信度：中。 |
| Documentation（5） | 4 / 4 | `SKILL.md:49`；`workflow.yaml:22`；`prompts/multi-role-quality-synthesis.md:62`；`agents/openai.yaml:5` | 双语入口、完整主规范、元数据齐全。缺口：workflow outputs 仅列 evidence_gaps、role_findings、follow_up_actions，未反映 Prompt 的完整 12 区块输出契约。置信度：高。 |

## 5. `product-quality-perspective`

证据：EN/ZH `SKILL.md`（输入、8 个 stage、责任边界、报告契约，24、30、48、54 行）；8 个 stage Prompt；workflow；14 个双语 case，覆盖成功、信息缺失、角色边界/冲突和不适用条件。当前 execution 为 `NOT_RUN`；本次未发现有效当前包 readiness/W3 记录。

| 维度（满分） | 建议分 EN / ZH | 证据文件与位置（EN / ZH） | 理由、缺口与置信度 |
| --- | ---: | --- | --- |
| Problem Value（15） | 15 / 15 | `SKILL.md:19`；`prompts/requirements-analysis.md:12` | 把产品价值、业务规则、范围、验收和决策风险带入多个 QA 阶段，用户价值明确。缺口：未发现实质静态缺口。置信度：高。 |
| Scope Clarity（10） | 10 / 10 | `SKILL.md:24`、`:30`、`:48`；`prompts/code-review.md:23` | 8 个受支持阶段逐一映射唯一 Prompt；不替代工程审查、测试执行或发布批准；不适用时停止。缺口：未发现实质静态缺口。置信度：高。 |
| Input Quality（10） | 8 / 8 | `SKILL.md:24`；`prompts/test-reporting.md:3` | 每阶段列出适用材料和可选上下文，并要求材料不足时标缺口。缺口：各阶段输入没有统一 schema，来源完整度由具体 Prompt 判断。置信度：高。 |
| Analysis Depth（15） | 12 / 12 | `prompts/requirements-analysis.md:12`；`prompts/test-strategy-review.md:12`；`prompts/test-report-review.md:12` | 不同阶段有对应的产品问题、适用性检查、边界和输出要求。缺口：没有统一风险分级量表，优先级仍依赖上下文。置信度：高。 |
| Output Actionability（15） | 12 / 12 | `SKILL.md:54`、`:77`；`prompts/test-case-writing.md:19` | 报告字段固定，行动需责任角色、证据关闭条件及来源/发现身份。缺口：未提供统一报告模板或跨阶段字段 schema。置信度：高。 |
| Evidence Quality（10） | 10 / 10 | `SKILL.md:48`、`:77`；`prompts/test-report-review.md:23` | 区分事实、证据、推断和未核实项；来源、版本、finding/action 关联明确；禁止推测测试和发布结论。缺口：未发现实质静态缺口。置信度：高。 |
| Reusability（10） | 8 / 8 | `SKILL.md:30`、`:66`；`prompts/`（8 个 stage） | 8 个阶段模块独立按需加载，适用于不同产品和 QA 输入。缺口：跨阶段仍依赖调用者准确传入受支持 `stage` 和选择唯一 Prompt。置信度：高。 |
| Eval Coverage（10） | 10 / 10 | `evals/eval.yaml:13`；`evals/cases/`（14 项） | 14 个 case 覆盖全部 8 个 stage，并检查信息不足、stage 不支持、无产品影响、角色冲突和证据误报。缺口：静态覆盖充分，但本批没有当前包运行。置信度：高。 |
| Documentation（5） | 4 / 4 | `SKILL.md:30`、`:66`；`agents/openai.yaml:5`；8 个主 Prompt | 双语入口与八阶段 Prompt 映射清楚，元数据及 case 成对。缺口：ZH `agents/openai.yaml` 的 default prompt 仍为英文；未提供独立输出模板。置信度：高。 |

## 本批限制与待办

- 以上数字是**静态包设计建议分**，不是 Eval PASS/FAIL、运行覆盖率、稳定率或发布结论。
- 五项均无本次找到的当前包运行证据，建议保留 `PARTIALLY_SCORED`；各自 `eval_execution` 仍保持 Registry 当前状态，尤其 `tdd-quality-workflow` 的 `UNASSESSED` 不改写成 `NOT_RUN`。
- 评分记录无历史分数，Enhance/Merge 前后变化记为 `no prior score`。
- 独立人工 Judge 校准仍是另一项工作。本报告不把 W3 一轮结果当作校准，也未完成 60 个 case ID / 61 条输出观测的盲审。
- 本批草案已被 2026-12-14 全量评分指示覆盖；正式状态与评分见全量报告和 Registry。
