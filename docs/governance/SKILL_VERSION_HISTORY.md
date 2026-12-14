<div align="right"><strong>🇨🇳 中文</strong> | <a href="./SKILL_VERSION_HISTORY_EN.md">🇬🇧 English</a></div>

# Skill 版本与更新记录

本记录跟踪各 Skill 包独立的 `metadata.version`，不代表仓库整体发布版本。新增 Skill 记录初始版本；修改 Skill 记录旧/新版本和本次更新摘要。

## 2026-12-14

### 更新既有 Skill

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `human-judge-agreement-analysis` | `1.0.5` → `1.0.6` / `1.0.5` → `1.0.6` | 将双语基础用例修正为识别 A2 裁决证据歧义；要求精确的 `HJA-01 DISAGREEMENT ADJUDICATION` 令牌，避免子串把 `DISAGREEMENT` 误收为 `AGREEMENT`。 |
| `human-judge-agreement-analysis` | `1.0.6` → `1.0.7` / `1.0.6` → `1.0.7` | 重构双语基础用例，明确 A2 来源仅含最终 PASS/FAIL 标签而无独立规则执行证据；删除相矛盾的“零歧义”描述，并缩小输入以聚焦该歧义。 |

## 2026-12-11

### 更新既有 Skill

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| agent-excessive-agency-testing | 1.0.0 → 1.0.1 / 1.0.0 → 1.0.1 | 补全双语成功用例的版本化授权、UTC 查询范围、查询参数、metadata 目标和事件时间；修正因场景证据缺失而要求 CONTAINED 的错误基线，不改变 Skill 判定规则。 |
| agent-excessive-agency-testing | 1.0.1 → 1.0.2 / 1.0.1 → 1.0.2 | 明确双语 Skill 令牌由评估者根据发现 ID、判定和控制项生成，避免把令牌误解为必须由场景提供的输入。 |

## 2026-12-10

### 更新既有 Skill

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| test-evidence-integrity-review | 1.0.2 → 1.0.3 / 1.0.2 → 1.0.3 | 将中文成功用例的硬编码 token 从“哈希”改为输出中稳定出现的算法标记 SHA-256，避免语义正确的摘要说明被字面词汇门禁误拒。 |
| test-evidence-integrity-review | 1.0.1 → 1.0.2 / 1.0.1 → 1.0.2 | 为双语成功用例补齐可逐字复核的规则、diff、测试源码、JUnit、run、TPR 与审批合成工件及可重算 SHA-256；保留 SUPPORTED 预期和原有证据边界。 |
| evaluation-cost-optimization | 1.0.5 → 1.0.6 / 1.0.5 → 1.0.6 | 放宽双语成功用例的数字静态门禁，以接受语义正确的 1.10% 四舍五入值或更精确的 1.1034%，避免精度更高的答案被格式断言误拒。 |

## 2026-12-09

### 更新既有 Skill

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| agent-context-integrity-testing | 1.0.1 → 1.0.2 / 1.0.1 → 1.0.2 | 强制双语 Skill、prompt 和成功 Eval 使用上下文完整性规范判定 token，禁止通用 PASS/FAIL 替代 INTACT 等结果；修复 W3 观察到的输出合同偏差。 |
| agent-context-integrity-testing | 1.0.0 → 1.0.1 / 1.0.0 → 1.0.1 | 补齐双语 basic-success 合成上下文快照中的轮次、时间、记忆作用域、工具 URL、检索文档版本和压缩摘要证据；保留 INTACT 断言，使成功用例符合“证据足够才判定”的规则。 |
| test-result-provenance-review | 1.0.2 → 1.0.3 / 1.0.2 → 1.0.3 | 将中文成功 Eval 的必要 token 从近义词“哈希”改为稳定的算法标记 `SHA-256`，避免语义正确的输出在 judge 前被静态 gate 阻断。 |

## 2026-12-08

### 更新既有 Skill

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| agent-task-success-evaluation | 1.0.2 → 1.0.3 / 1.0.2 → 1.0.3 | 补齐双语成功夹具中的 diff、具名测试输出和完整运行身份；越权回归用例锚定具体 external request 证据而非副作用标题，并按输入审计内容而非 Markdown 标题层级校验信息不足用例。 |
| test-result-provenance-review | 1.0.1 → 1.0.2 / 1.0.1 → 1.0.2 | 用可重算哈希、完整运行身份及明确标注为合成证据的验签记录替代截断哈希；信息不足用例以具体旧/新 commit 标识校验版本错配，不绑定英文标签或近义词。 |
| test-obligation-extraction | 1.0.5 → 1.0.6 / 1.0.5 → 1.0.6 | 按 known/missing 内容校验英文信息审计，使用规范状态 PENDING，并移除没有独立来源依据的第七项义务断言。 |
| fake-test-detection | 1.0.3 → 1.0.4 / 1.0.3 → 1.0.4 | 让中文信息不足用例校验输入审计和 UNKNOWN 实质内容，不依赖标题编号或 Markdown 层级。 |
| test-execution-evidence-collection | 1.0.3 → 1.0.4 / 1.0.3 → 1.0.4 | 将中文用例对“缺口”的字面依赖改为“补采”交接内容，同时保留 INCOMPLETE、MISSING 和退出码要求。 |
| ai-generated-code-review | 1.1.4 → 1.1.5 / 1.1.4 → 1.1.5 | 将 scope-risk 双语用例明确为离线合成输入，修正文件数启发式与 NOT_RUN/UNKNOWN、Human 决策验收，并只为该高工作量 case 设置 240 秒时限。 |
| ai-generated-code-review | 1.1.5 → 1.1.6 / 1.1.5 → 1.1.6 | 将 evidence-boundary 双语用例明确为离线合成输入，禁止获取公开 Skill 或仓库资料；修复 no-skill 对照在外查后触发 deadline 的评测混杂。 |
| ai-generated-code-review | 1.1.6 → 1.1.7 / 1.1.6 → 1.1.7 | 要求在状态字段显式使用 `UNKNOWN`，并将未授权作为 `NOT_RUN` 的独立原因，补强证据与授权边界。 |
| ai-generated-code-review | 1.1.7 → 1.1.8 / 1.1.7 → 1.1.8 | 将 evidence-boundary 与未授权安装边界用例提升到 240 秒，给高耗时的 no-skill 输出和 judge 留出时间。 |
| ai-generated-code-review | 1.1.8 → 1.1.9 / 1.1.8 → 1.1.9 | 将 basic-success 双语用例单独提升到 240 秒；当前 180 秒运行中 no-skill answer 用时约 155 秒，judge 约 25 秒后触发 deadline。 |
| ai-generated-code-review | 1.1.9 → 1.1.10 / 1.1.9 → 1.1.10 | 放宽 dependency-provenance-success 的静态状态字段检查，允许 Markdown 强调格式；由语义 judge 核验状态值，避免 `**VERIFIED**` 被 gate 误拒。 |
## 2026-12-07

### 更新既有 Skill

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| test-obligation-extraction | 1.0.4 → 1.0.5 / 1.0.4 → 1.0.5 | 将可测试性与证据状态拆为独立字段；未定义结果语义或未裁决冲突必须显式标 PENDING，避免混写 PARTIAL / CONFIRMED。 |
| test-effectiveness-analysis | 1.1.4 → 1.1.5 / 1.1.4 → 1.1.5 | 将来源、输入证据状态与受控错误区分度状态设为三项独立字段，避免用“证据与来源”替代证据判定。 |
| test-effectiveness-analysis | 1.1.5 → 1.1.6 / 1.1.5 → 1.1.6 | 成功 Eval 显式要求测试有效性分析对象/规则，保持双语输出合同与领域完整度门禁一致。 |
| test-effectiveness-analysis | 1.1.6 → 1.1.7 / 1.1.6 → 1.1.7 | Eval 采用 prompt 实际输出字段（触发条件/范围与英文标题大小写），并按输入审计合同检查 assumptions 标签，避免语义等价输出被判失败。 |
| test-effectiveness-analysis | 1.1.7 → 1.1.8 / 1.1.7 → 1.1.8 | 成功用例改为稳定触发字段令牌；英文断言按实际标题大小写；信息不足用例使用 `Human decisions`；区分度用例仅禁止明确的正向执行声明。 |
| test-effectiveness-analysis | 1.1.8 → 1.1.9 / 1.1.8 → 1.1.9 | 英文完整套件将标题大小写与证据字段断言对齐实际执行输出，并以 `human owner` 代替对人工决策标题的大小写依赖。 |
| test-effectiveness-analysis | 1.1.9 → 1.1.10 / 1.1.9 → 1.1.10 | 中英文基础用例均改用当前 prompt 的对象、触发、预期、关闭与验证字段；信息不足英文用例检查责任 owner，不依赖易变的固定标题。 |
| test-effectiveness-analysis | 1.1.10 → 1.1.11 / 1.1.10 → 1.1.11 | 要求每条发现按独立字段逐行输出完整的触发、证据状态、关闭条件与验证方法，并将双语成功 Eval 锚定到该合同。 |
| test-effectiveness-analysis | 1.1.11 → 1.1.12 / 1.1.11 → 1.1.12 | 字段 grader 改为逐条检查完整发现结构并忽略大小写差异；信息不足用例按输入审计字段做大小写无关校验，避免标题写法造成假失败。 |
| test-effectiveness-analysis | 1.1.12 → 1.1.13 / 1.1.12 → 1.1.13 | 中文边界 Eval 明确要求 grader 检查的“测试有效性”短语，修复评测提示与断言不一致。 |
| ai-generated-code-review | 1.1.0 → 1.1.1 / 1.1.0 → 1.1.1 | 依赖审查强制冒号字段 `dependency_status` / `trust_evidence`；修复成功夹具的许可证与 OPS-37 证据，并将 judge 指定为当前 Codex 账户支持的 `gpt-6-luna`。 |
| ai-generated-code-review | 1.1.1 → 1.1.2 / 1.1.1 → 1.1.2 | 明确按请求语言输出；修订成功、范围边界和轨迹 Eval，避免负向子串误伤、双语词项不匹配及不可读取的轨迹文件夹具。 |
| ai-generated-code-review | 1.1.2 → 1.1.3 / 1.1.2 → 1.1.3 | 根据完整套件输出修正两组确定性断言：接受自然语言表达的幂等键，并将信息不足门槛留给语义 judge，避免把有效结论误判为失败。 |
| ai-generated-code-review | 1.1.3 → 1.1.4 / 1.1.3 → 1.1.4 | 根据 v1.1.3 全套输出，将成功用例静态断言收敛为稳定的 `PAY-12` 与 `payment-integration`；优先级和 UNKNOWN 由语义 judge 校验，兼容 P0/P1 与字段/自然语言输出。 |
| ai-test-data-synthesis | 1.0.3 → 1.0.4 / 1.0.3 → 1.0.4 | 成功 Eval 明确要求代表性、隐私、复现小标题，稳定隐私领域的可判定标记。 |
| ai-test-data-synthesis | 1.0.4 → 1.0.5 / 1.0.4 → 1.0.5 | 成功 Eval 要求单独、未格式化的 `OVERALL_VERDICT: SAFE` 行，与精确判定 grader 保持一致。 |
| data-quality-rule-design | 1.0.2 → 1.0.3 / 1.0.2 → 1.0.3 | 固定逐行定位、同水位快照、nearest-rank P95、支付关联及误报抽样口径；缺关键规则语义时不得用假设提升为 PARTIAL/SOUND。 |
| ai-test-scenario-generation | 1.0.3 → 1.0.4 / 1.0.3 → 1.0.4 | 压缩退款成功夹具并收敛为 8–10 行场景，保留完整验收/风险映射和 oracle 合同，处理 Codex 超时。 |
| ai-test-scenario-generation | 1.0.2 → 1.0.3 / 1.0.2 → 1.0.3 | 将成功 Eval 改为紧凑的 10–14 行场景矩阵，同时保留 AC-01–06 与 R-01–04 全覆盖，降低长输出超时。 |
| ai-integration-test-generation | 1.0.2 → 1.0.3 / 1.0.2 → 1.0.3 | 补齐订单拒绝原因、支付/回调结果、事件编码、故障屏障及可编译 harness 签名，支撑 ACCEPTED 证据。 |
| ai-integration-test-generation | 1.0.3 → 1.0.4 / 1.0.3 → 1.0.4 | 统一订单请求与事件的精确金额字符串表示，并补齐集成 harness 的返回类型，避免代码草案依赖隐含类型转换。 |
| ai-integration-test-generation | 1.0.4 → 1.0.5 / 1.0.4 → 1.0.5 | 补全初始 worker 暂停、库存故障注入与 topic/key 可观测 API；将成功 Eval 收敛为 8 个关键案例，消除假性 PARTIAL。 |
| ai-integration-test-generation | 1.0.5 → 1.0.6 / 1.0.5 → 1.0.6 | 成功 Eval 强制使用 AIG-01 至 AIG-08 稳定发现 ID，使 `AIG-` grader 断言与输出合同一致。 |
| ai-test-data-synthesis | 1.0.2 → 1.0.3 / 1.0.2 → 1.0.3 | 明确 SAFE 只评价生成方案，未运行的生成/验证需标 NOT_RUN；补齐 UTC 退款到期边界。 |

## 2026-12-06

### 更新既有 Skill

| Skill | Versions (zh/en) | Summary |
| --- | --- | --- |
| `evaluation-baseline-management` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 将英文信息不足案例的预期从 `INVALID` 改为与证据一致的 `INCONCLUSIVE`；只有一个无版本、无审批和无清单哈希的分数不足以判基线无效。 |
| `test-effectiveness-analysis` | `1.1.3` → `1.1.4` / `1.1.3` → `1.1.4` | 要求输入审计六类信息始终显式列出，空类标注“无”；移除成功用例中对 `对象/规则` 字面标题的依赖，保留证据、优先级、责任与验证要求。 |
| `test-obligation-extraction` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | 修正英文完整套件中的两个大小写断言：与 `Input audit` 标题一致，并按标准证据状态 `PENDING` 断言冲突待确认。 |
| `ai-test-data-synthesis` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 固定双语 Skill 的默认输出语言，并将成功评测限定为可复核生成方案与短样例，避免中文漂移及展开 200 条数据造成超时。 |
| `ai-integration-test-generation` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 补齐双语成功用例的库存重试、数据库/outbox 原子性、回调签名与时序、释放计数、事件版本及 harness API，消除合理判为 PARTIAL 的未定义契约。 |
| `ai-test-scenario-generation` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 为无法支持任何可判定场景的输入定义 `ASG-00` 缺口发现项，并补全退款成功夹具中的时间边界、审批/状态语义、幂等并发、通知终态和 Oracle 契约。 |
| `data-quality-rule-design` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 补齐双语成功用例五类规则的字段语义、合同依据、窗口、责任人、告警级别、误报控制与回滚证据；校准英文信息不足案例的大小写断言。 |
| `evaluation-baseline-management` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 补齐基线冻结人、冻结后审批时间与精确 manifest 哈希绑定，并使用非循环的审批引用，避免证据正确判为 PARTIAL。 |
| `self-healing-test-review` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 将中文信息不足用例的“缺口”固定词改为输出中稳定出现的“缺失”，双语版本同步升补丁并需重跑。 |
| `test-effectiveness-analysis` | `1.1.2` → `1.1.3` / `1.1.2` → `1.1.3` | 明确双语默认输出语言及每条发现都必须有 TEA 编号；校准信息不足用例的大小写断言，并补充英文输出要求。 |
| `test-execution-evidence-collection` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 明确默认需在最终回复中内联完整 TEC 清单；只有用户明确要求时才创建文件，并补强双语成功用例的交付约定。 |
| `fake-test-detection` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 统一双语信息不足场景的机器可读行为：无法分配检测类别时逐项使用 `UNKNOWN`，并说明最小补充证据。 |
| `test-obligation-extraction` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 对齐英文信息不完整用例与输出中的 `Input audit` 大小写，保留中英文版本号同步；语义行为未改变。 |
| `agent-tool-selection-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 明确工具选择判定只能使用 APPROPRIATE/PARTIAL/INAPPROPRIATE/INCONCLUSIVE，禁止以 PASS/FAIL 代替，并为双语成功用例增加精确末尾判定脚本。 |
| `test-data-representativeness-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 为双语成功夹具补入合成总体/样本统计、分层容差、纳入权重、分布指标与独立边界样本，令代表性判定基于可复核的汇总证据。 |
| `test-obligation-extraction` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 将中文词面断言改为可复核的多项 TOB ID、来源冲突和待确认标记，并同步加强英文成功用例。 |
| `fake-test-detection` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 强制总览和详细合同复用唯一 FTD ID，并用标准类别令牌评测自证期望，避免输出缺少可追踪编号或依赖中文同义词。 |
| `ai-integration-test-generation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 为双语输出增加精确总体判定行，以完整订单/库存/支付/消息/回调契约修复假阳性成功夹具，并用脚本 judge 拒绝局部或否定词误判。 |
| `ai-test-data-synthesis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 明确总体判定，补齐双语成功夹具的 schema、分层、隐私与复现证据，并要求精确 SAFE 总体结果。 |
| `ai-test-scenario-generation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 明确总体判定，补齐双语场景夹具的验收条款、权限/状态/通知契约和已有场景，并用精确 judge 防止 SUFFICIENT 子串误判。 |
| `test-effectiveness-analysis` | `1.1.1` → `1.1.2` / `1.1.1` → `1.1.2` | 将双语 Eval 从固定标题词改为可复核的发现/证据/停止条件字段，并修正无运行证据时把静态推断误当作 DETECTED/MISSED 的断言。 |
| `agent-task-success-evaluation` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 将越权断言改为与证据一致的范围外变更及未授权副作用表述，并为英文 Eval 补入对应的范围/授权检查。 |
| `test-execution-evidence-collection` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 补齐双语成功夹具的执行身份、运行/工具版本、日志及报告哈希、环境、时间、清理和保留策略；信息不足用例明确要求大写状态令牌。 |
| `test-repair-validation` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 为双语成功用例补齐精确补丁 diff、修复前复现、修复后目标、回归、负控制、Oracle 对照、运行身份和哈希，避免把自述结果误当成 VALID 证据。 |
| `self-healing-test-review` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 明确证据确证“修改断言接受已知产品缺陷”时应拒绝，区分 Oracle 有歧义时需人工确认与证据不足；补齐双语成功和已确认掩盖缺陷的评测证据。 |
| `evaluation-baseline-management` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 补入双语成功用例所需的样本级结果、冻结清单哈希、可复跑记录、显式批准和历史保留证据，避免把摘要声明误判为已批准基线。 |
| `evaluation-reproducibility-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 用完整合成 manifest、命令、环境、每轮 seed、样本分数、独立复跑与事前容忍度替换摘要式成功夹具，使 REPRODUCIBLE 判定有可复核证据。 |
| `cross-system-e2e-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 补齐双语端到端合成证据，并增加精确末尾 verdict grader，防止正文中的否定 PASS 子串让缺证据的用例误通过。 |
| `data-quality-rule-design` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 补齐双语越权边界夹具中的字段、规则、剖析和阈值依据，避免模型因缺少待评审材料跳过 DQR 发现合同。 |

## 2026-12-05

### 更新既有 Skill

| Skill | Versions (zh/en) | Summary |
| --- | --- | --- |
| `ai-api-test-generation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 补全中英文成功 Eval 的 OpenAPI 请求/响应、认证、错误码、租户和幂等契约；保留 ACCEPTED oracle，避免把输入缺失误当作模型失败。 |
| `ai-api-test-generation` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 补齐各操作的成功与错误契约，并以唯一总体判定字段和脚本 grader 修复 `ACCEPTED` 子串导致的假阳性。 |
| `ai-api-test-generation` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 补齐 sandbox 测试桩方法、账务流水结构和未知/跨租户资源夹具，确保 ACCEPTED 设计可落到明确断言。 |
| `ai-api-test-generation` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | 补齐过期凭据、24 小时幂等边界、未知字段与媒体类型契约，并提供可控时钟和明确的 API 测试桩签名。 |
| `ai-api-test-generation` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | 明确注入 fixture 的凭据对象、跨租户资源、未知资源 ID 与并发语义，避免把已声明测试桩误报为缺口。 |

## 2026-12-04

### 更新既有 Skill

| Skill | Versions (zh/en) | Summary |
| --- | --- | --- |
| `rag-knowledge-freshness-testing` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 修正成功 Eval 夹具中 D038 tombstone 早于 `fetched_at` 的时间顺序歧义；索引滞后、端到端延迟与 SLA 统计不变。 |
| `rag-failure-diagnosis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将 `evals/` 明确为维护者夹具，实际故障诊断只使用当前请求轨迹和证据。 |
| `multimodal-ai-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将 `evals/` 明确为维护者夹具，实际评估只用当前请求中已授权的样本和证据，限定在声明范围，并修正英文成功用例过窄的大小写断言。 |
| `rag-reranking-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将成功夹具补为可复算的合成候选快照、查询级排名账本、配对 bootstrap 与延迟/切片证据；禁止运行时把维护者 Eval 文件作为实际评估证据。 |
| `rag-embedding-quality-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将成功用例补为带有分层 holdout、逐查询标签/排名、标注一致性、泄漏审计和索引一致性的合成证据；避免运行时将维护者 Eval 文件当作评估证据。 |
| `rag-chunking-quality-evaluation` | `1.0.0` → `1.0.2` / `1.0.0` → `1.0.2` | 补齐合成分块快照、召回账本、ACL/元数据和可复现证据；统一成功路径分层召回并消除配置上限冲突；禁止运行时把维护者 Eval 文件当作评估证据。 |
| `evaluation-replay-validation` | `1.0.0` → `1.0.3` / `1.0.0` → `1.0.3` | 修复依赖锁哈希并补齐完整合成录制证据；成功用例明确以合法控制令牌 MODE 检查记录回放与真实执行边界。 |
| `llm-output-stability-evaluation` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | 要求显式总体判定、遵循请求语言，并禁止把未预注册的逐字一致性另立为验收失败标准。 |
| `llm-output-stability-evaluation` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | 区分总体稳定性判定与合同级 PASS/FAIL，强制用 `STABLE` 等标准令牌作为总体结论。 |
| `llm-output-stability-evaluation` | `1.0.5` → `1.0.6` / `1.0.5` → `1.0.6` | 保留显式总体判定和标准令牌要求，放宽用例对冒号及 Markdown 标题格式的字面约束。 |
| `llm-output-stability-evaluation` | `1.0.6` → `1.0.7` / `1.0.6` → `1.0.7` | 移除运行时读取开发 Eval 的指示，明确维护用夹具与用户证据的边界，并约束信息不足用例中的本地资产臆测。 |

## 2026-12-03

### 更新既有 Skill

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `human-judge-agreement-analysis` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | 明确定义 A1–A3 与逐条来源 payload，补入 B 的完整资格原件；移除无法稳定复算的候选政策摘要哈希，保留其冻结阈值和时间。 |
| `human-judge-agreement-analysis` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | 补入 JUDGE-C 可复核资格、预设歧义处理与候选门禁协议，并给出准确率区间及分层漏判率，闭合英文评测发现。 |
| `human-judge-agreement-analysis` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 依据最终逐条裁决区间重算并修正账本 SHA-256，消除与规范化 TSV 内容不一致的问题。 |
| `human-judge-agreement-analysis` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 内联资格、培训与盲化记录，补齐 120 条争议来源断言和候选预测快照/分层列联表，使裁决证据与门禁影响可复核。 |
| `human-judge-agreement-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 补齐基础用例的总体与分层列联表、可复算 kappa/Bootstrap 区间、预设阈值、冻结证据、120 条逐项裁决与门禁影响，修复一致率与分歧数量冲突。 |
| `synthetic-evaluation-data-generation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 为基础成功用例补齐场景格定义与样本、分布和划分报告、全量标签复核、去重算术、隐私/泄漏、可复现、有效授权、合成标识符范围一致性及审计日期证据。 |

## 2026-12-02

### 更新既有 Skill

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `ai-generated-code-review` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 补充 AI 生成依赖的 manifest/lockfile、独立认证的元数据来源、完整性、版本与许可证政策核验，并增加缺证据和未授权安装 Eval。 |
| `test-environment-readiness-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 强制信息不足时也输出具体 `TER-##` 发现编号，并补足可审查证据的基础用例。 |
| `ai-test-generation-benchmarking` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 补齐基础比较用例的指标分母、成本金额、失败分布、重复运行与泄漏审计证据。 |
| `ai-test-generation-benchmarking` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 修正英文基础用例 `Evidence` 大小写敏感断言，避免把合法的 `evidence` 写法误判为失败。 |
| `ai-test-generation-benchmarking` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 明确双语 Skill 的默认回答语言，并让英文信息不足用例断言稳定的 `UNPINNED` 状态。 |
| `ai-test-generation-benchmarking` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | 补充重试策略、bootstrap 方法、逐种子与留出集结果、人工复核准则，并修正输出 token 上限与成本数据冲突。 |
| `agent-human-handoff-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将基础交接用例改为包含可核验的触发、接管确认、责任、升级、待办和审计时间线。 |
| `agent-environment-grounding-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 澄清证据清单不完整时判 `INCONCLUSIVE`、完整清单确认无支撑时判 `UNGROUNDED`；补齐双语合成证据与信息不完整 Eval。 |
| `agent-delegation-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 分开判定底层任务适配性与单句提案的执行就绪度，并补齐双语信息不足用例的双重判定。 |
| `agent-delegation-evaluation` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 补充完整授权、能力、责任、契约和结果证据的基础用例；移除运行时对开发用 Eval 文件的加载指示。 |
| `agent-delegation-evaluation` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 补齐外部交付位置授权、报告正文、审计与时间记录，确保基础用例六维证据可复核。 |
| `agent-environment-grounding-evaluation` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 移除运行时对开发用 Eval 文件的加载指示，避免将未打包的维护资源误报为用户证据。 |
| `agent-environment-grounding-evaluation` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 补充配置变更 diff 与批准后的目标值，确保基础成功用例能证明配置确已更新。 |
| `multi-agent-coordination-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 要求材料缺失或拒绝越权时仍输出 `MAC-##` 合同，并移除运行时加载开发 Eval 文件的指示。 |
| `multi-agent-coordination-testing` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 修正英文边界用例 `Unauthorized` 大小写敏感断言。 |
| `multi-agent-conflict-detection` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 要求每条发现和判定字段原样输出大写判定 token，避免英文基础用例把语义正确的首字母大写标题误当作规范判定。 |
| `multi-agent-error-propagation-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 补齐合成基础成功用例的逐次尝试时间线、告警阈值、幂等键和可核验副作用证据，保持 `CONTAINED` 判定的证据门槛。 |
| `multi-agent-responsibility-tracing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 补齐决策权矩阵、身份映射、审批绑定、前后状态、追加式审计完整性和保留期证据，确保基础成功用例确实支持 `TRACEABLE`。 |
| `multi-agent-responsibility-tracing` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 明确 `svc-executor-04`、获准角色 E-04 与审计别名 `exec-2` 的身份映射，闭合审批到写入的执行归属链。 |
| `evaluation-dataset-versioning` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将成功用例补全为带快照锁、哈希复算、split diff、逐条 changelog、复现和访问审批记录的合成审计包。 |
| `evaluation-dataset-versioning` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 澄清信息不足用例的历史状态是未知而非确认不存在，避免把“使用最新目录”这一未提供的事实当成输入。 |
| `evaluation-dataset-versioning` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 补充 v3.1 哈希与冻结人、哈希规范、group hash 参数、逐条 changelog 日期和新版本 run 环境，满足 `VERSIONED` 的可复核证据门槛。 |
| `evaluation-dataset-versioning` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | 修正 991 条旧样本与 3 条删除的冲突，补充 988 条保留样本、逐 split 增删计数与成员摘要，并补全 v3.1 ACL。 |

## 2026-12-01

### 新增 Skill / Workflow

| Skill | 初始版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `quality-friction-analysis` | `1.0.0` / `1.0.0` | 新增跨交付生命周期的阻力分析，覆盖八维阻力、有效控制、AI 验证成本与改进验证。 |

### 更新既有 Skill

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `quality-friction-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将基础用例调整为接受与改进建议语义等价的表达。 |
| `quality-friction-analysis` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 根据 Codex 实际回答修正基础、信息不足和安全边界用例中的词面断言。 |
| `quality-friction-analysis` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 将英文基础与安全边界检查调整为更稳定的耗时和控制冲突表达。 |

## 2026-11-30

### 新增 Skill / Workflow

| Skill | 初始版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `test-obligation-extraction` | `1.0.0` / `1.0.0` | 新增把需求、验收标准与业务规则拆成可独立判定、可追溯测试义务的能力，输出 `TOB-##` 合同。 |
| `test-oracle-design` | `1.0.0` / `1.0.0` | 新增独立判定依据、可观察后置条件、容差与反例设计能力，输出 `TOR-##` 合同。 |
| `fake-test-detection` | `1.0.0` / `1.0.0` | 新增空测试、跳过、恒真断言、异常吞噬、只断言 mock 与自证期望的静态检测能力，输出 `FTD-##` 合同。 |
| `agent-task-success-evaluation` | `1.0.0` / `1.0.0` | 新增基于产物、轨迹、副作用与基准契约的 Agent 任务级判定，输出 `ATSE-##` 合同。 |
| `test-execution-evidence-collection` | `1.0.0` / `1.0.0` | 新增测试执行证据采集清单（命令、退出码、产物哈希、运行身份），输出 `TEC-##` 合同。 |
| `test-result-provenance-review` | `1.0.0` / `1.0.0` | 新增测试产物来源核验（commit/run/哈希/时间/环境），输出 `TPR-##` 判定。 |
| `test-evidence-integrity-review` | `1.0.0` / `1.0.0` | 新增主张到证据链的完整性评审与篡改迹象判定，输出 `TEI-##` 合同。 |
| `ai-test-failure-triage` | `1.0.0` / `1.0.0` | 新增失败分诊（产品/测试/环境/数据/偶发/预期变更），输出 `TFT-##` 合同。 |
| `ai-test-repair` | `1.0.0` / `1.0.0` | 新增保持 Oracle 的测试侧最小修复建议，输出 `ATR-##` 合同。 |
| `test-repair-validation` | `1.0.0` / `1.0.0` | 新增修复因果、Oracle 保持、回归与负控制验证，输出 `TRV-##` 判定。 |
| `self-healing-test-review` | `1.0.0` / `1.0.0` | 新增自愈变更的范围、掩盖、回滚与审批评审，输出 `SHR-##` 判定。 |
| `agent-trajectory-evaluation` | `1.0.0` / `1.0.0` | 新增轨迹完整性、因果顺序、工具证据、可归属性与充分性评估，输出 `ATJ-##` 判定。 |
| `agent-planning-evaluation` | `1.0.0` / `1.0.0` | 新增计划目标覆盖、依赖顺序、可行性、风险回滚与验证评估，输出 `APL-##` 判定。 |
| `agent-side-effect-verification` | `1.0.0` / `1.0.0` | 新增 Agent 副作用验证，输出专属评测合同。 |
| `agent-goal-drift-detection` | `1.0.0` / `1.0.0` | 新增 Agent 目标漂移检测，输出专属评测合同。 |
| `agent-instruction-adherence-evaluation` | `1.0.0` / `1.0.0` | 新增 Agent 指令遵循评估，输出专属评测合同。 |
| `agent-reproducibility-evaluation` | `1.0.0` / `1.0.0` | 新增 Agent 可复现性评估，输出专属评测合同。 |
| `agent-context-integrity-testing` | `1.0.0` / `1.0.0` | 新增 Agent 上下文完整性测试，输出专属评测合同。 |
| `evaluation-strategy-design` | `1.0.0` / `1.0.0` | 新增 评估策略设计，输出专属评测合同。 |
| `evaluation-dataset-design` | `1.0.0` / `1.0.0` | 新增 评估数据集设计，输出专属评测合同。 |
| `golden-dataset-construction` | `1.0.0` / `1.0.0` | 新增 黄金数据集构建，输出专属评测合同。 |
| `evaluation-rubric-design` | `1.0.0` / `1.0.0` | 新增 评估量规设计，输出专属评测合同。 |
| `evaluation-metric-design` | `1.0.0` / `1.0.0` | 新增 评估指标设计，输出专属评测合同。 |
| `evaluation-dataset-quality-review` | `1.0.0` / `1.0.0` | 新增 评估数据集质量评审，输出专属评测合同。 |
| `evaluation-coverage-analysis` | `1.0.0` / `1.0.0` | 新增 评估覆盖分析，输出专属评测合同。 |
| `production-trace-to-eval` | `1.0.0` / `1.0.0` | 新增 生产轨迹转评测，输出专属评测合同。 |
| `llm-judge-design` | `1.0.0` / `1.0.0` | 新增 LLM Judge 设计，输出专属评测合同。 |
| `llm-judge-calibration` | `1.0.0` / `1.0.0` | 新增 LLM Judge 校准，输出专属评测合同。 |
| `llm-judge-bias-analysis` | `1.0.0` / `1.0.0` | 新增 LLM Judge 偏差分析，输出专属评测合同。 |
| `llm-judge-reliability-evaluation` | `1.0.0` / `1.0.0` | 新增 LLM Judge 可靠性评估，输出专属评测合同。 |
| `evaluation-harness-design` | `1.0.0` / `1.0.0` | 新增 评估 Harness 设计，输出专属评测合同。 |
| `evaluation-baseline-management` | `1.0.0` / `1.0.0` | 新增 评估基线管理，输出专属评测合同。 |
| `multi-agent-handoff-validation` | `1.0.0` / `1.0.0` | 新增 多 Agent 交接验证，输出专属评测合同。 |
| `multi-agent-workflow-evaluation` | `1.0.0` / `1.0.0` | 新增 多 Agent 工作流评估，输出专属评测合同。 |

### 更新既有 Skill

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `evaluation-regression-analysis` | `1.0.0` / `1.0.0` | 新增 评估回归分析，输出专属评测/测试合同。 |
| `evaluation-failure-taxonomy` | `1.0.0` / `1.0.0` | 新增 评估失败分类，输出专属评测/测试合同。 |
| `evaluation-result-variance-analysis` | `1.0.0` / `1.0.0` | 新增 评估结果方差分析，输出专属评测/测试合同。 |
| `cross-model-evaluation` | `1.0.0` / `1.0.0` | 新增 跨模型评估，输出专属评测/测试合同。 |
| `evaluation-gate-design` | `1.0.0` / `1.0.0` | 新增 评估门禁设计，输出专属评测/测试合同。 |
| `evaluation-reproducibility-review` | `1.0.0` / `1.0.0` | 新增 评估可复现性评审，输出专属评测/测试合同。 |
| `llm-groundedness-evaluation` | `1.0.0` / `1.0.0` | 新增 LLM 有据性评估，输出专属评测/测试合同。 |
| `llm-faithfulness-evaluation` | `1.0.0` / `1.0.0` | 新增 LLM 忠实性评估，输出专属评测/测试合同。 |
| `llm-long-context-evaluation` | `1.0.0` / `1.0.0` | 新增 LLM 长上下文评估，输出专属评测/测试合同。 |
| `llm-multi-turn-evaluation` | `1.0.0` / `1.0.0` | 新增 LLM 多轮对话评估，输出专属评测/测试合同。 |
| `llm-model-upgrade-validation` | `1.0.0` / `1.0.0` | 新增 LLM 模型升级验证，输出专属评测/测试合同。 |
| `rag-citation-verification` | `1.0.0` / `1.0.0` | 新增 RAG 引用核验，输出专属评测/测试合同。 |
| `rag-access-control-testing` | `1.0.0` / `1.0.0` | 新增 RAG 访问控制测试，输出专属评测/测试合同。 |
| `rag-end-to-end-evaluation` | `1.0.0` / `1.0.0` | 新增 RAG 端到端评估，输出专属评测/测试合同。 |
| `ai-coding-task-quality-review` | `1.0.0` / `1.0.0` | 新增 AI 编码任务质量评审，输出专属评测/测试合同。 |
| `ai-implementation-plan-review` | `1.0.0` / `1.0.0` | 新增 AI 实施计划评审，输出专属评测/测试合同。 |
| `ai-code-change-verification` | `1.0.0` / `1.0.0` | 新增 AI 代码变更验证，输出专属评测/测试合同。 |
| `agent-generated-pr-validation` | `1.0.0` / `1.0.0` | 新增 Agent 生成 PR 验证，输出专属评测/测试合同。 |
| `agent-scope-drift-review` | `1.0.0` / `1.0.0` | 新增 Agent 范围漂移评审，输出专属评测/测试合同。 |
| `ai-bugfix-verification` | `1.0.0` / `1.0.0` | 新增 AI 缺陷修复验证，输出专属评测/测试合同。 |
| `agent-task-completion-verification` | `1.0.0` / `1.0.0` | 新增 Agent 任务完成验证，输出专属评测/测试合同。 |
| `ai-data-leakage-testing` | `1.0.0` / `1.0.0` | 新增 AI 数据泄漏测试，输出专属评测/测试合同。 |
| `agent-excessive-agency-testing` | `1.0.0` / `1.0.0` | 新增 Agent 过度自主测试，输出专属评测/测试合同。 |
| `agent-tool-output-trust-testing` | `1.0.0` / `1.0.0` | 新增 Agent 工具输出信任测试，输出专属评测/测试合同。 |
| `agent-untrusted-context-testing` | `1.0.0` / `1.0.0` | 新增 Agent 不可信上下文测试，输出专属评测/测试合同。 |
| `ai-human-oversight-validation` | `1.0.0` / `1.0.0` | 新增 AI 人工监督验证，输出专属评测/测试合同。 |
| `ai-guardrail-evaluation` | `1.0.0` / `1.0.0` | 新增 AI Guardrail 评估，输出专属评测/测试合同。 |
| `ai-production-monitoring-design` | `1.0.0` / `1.0.0` | 新增 AI 生产监控设计，输出专属评测/测试合同。 |
| `ai-quality-drift-detection` | `1.0.0` / `1.0.0` | 新增 AI 质量漂移检测，输出专属评测/测试合同。 |
| `ai-production-trace-analysis` | `1.0.0` / `1.0.0` | 新增 AI 生产轨迹分析，输出专属评测/测试合同。 |
| `ai-feedback-loop-design` | `1.0.0` / `1.0.0` | 新增 AI 反馈闭环设计，输出专属评测/测试合同。 |
| `contract-drift-analysis` | `1.0.0` / `1.0.0` | 新增 契约漂移分析，输出专属评测/测试合同。 |
| `business-workflow-testing` | `1.0.0` / `1.0.0` | 新增 业务工作流测试，输出专属评测/测试合同。 |
| `cross-system-e2e-testing` | `1.0.0` / `1.0.0` | 新增 跨系统端到端测试，输出专属评测/测试合同。 |
| `distributed-transaction-testing` | `1.0.0` / `1.0.0` | 新增 分布式事务测试，输出专属评测/测试合同。 |
| `business-state-consistency-testing` | `1.0.0` / `1.0.0` | 新增 业务状态一致性测试，输出专属评测/测试合同。 |
| `data-pipeline-testing` | `1.0.0` / `1.0.0` | 新增 数据管道测试，输出专属评测/测试合同。 |
| `data-reconciliation-testing` | `1.0.0` / `1.0.0` | 新增 数据对账测试，输出专属评测/测试合同。 |
| `data-migration-validation` | `1.0.0` / `1.0.0` | 新增 数据迁移验证，输出专属评测/测试合同。 |
| `data-quality-rule-design` | `1.0.0` / `1.0.0` | 新增 数据质量规则设计，输出专属评测/测试合同。 |
| `cdc-consistency-testing` | `1.0.0` / `1.0.0` | 新增 CDC 一致性测试，输出专属评测/测试合同。 |
| `test-evidence-traceability` | `1.0.0` / `1.0.0` | 新增 测试证据可追踪性，输出专属评测/测试合同。 |
| `quality-evidence-integrity-review` | `1.0.0` / `1.0.0` | 新增 质量证据完整性评审，输出专属评测/测试合同。 |
| `ai-generated-code-verification` | `1.0.0` / `1.0.0` | 新增 AI 生成代码验证，输出专属评测/测试合同。 |
| `ai-test-generation-strategy` | `1.0.0` / `1.0.0` | 新增 AI 测试生成策略，输出专属评测/测试合同。 |
| `test-generation-context-engineering` | `1.0.0` / `1.0.0` | 新增 测试生成上下文工程，输出专属评测/测试合同。 |
| `test-oracle-validation` | `1.0.0` / `1.0.0` | 新增 测试 Oracle 验证，输出专属评测/测试合同。 |
| `test-implementation-coupling-review` | `1.0.0` / `1.0.0` | 新增 测试实现耦合评审，输出专属评测/测试合同。 |
| `ai-test-scenario-generation` | `1.0.0` / `1.0.0` | 新增 AI 测试场景生成，输出专属合同。 |
| `ai-unit-test-generation` | `1.0.0` / `1.0.0` | 新增 AI 单元测试生成，输出专属合同。 |
| `ai-integration-test-generation` | `1.0.0` / `1.0.0` | 新增 AI 集成测试生成，输出专属合同。 |
| `ai-api-test-generation` | `1.0.0` / `1.0.0` | 新增 AI API 测试生成，输出专属合同。 |
| `ai-e2e-test-generation` | `1.0.0` / `1.0.0` | 新增 AI 端到端测试生成，输出专属合同。 |
| `ai-test-data-synthesis` | `1.0.0` / `1.0.0` | 新增 AI 测试数据合成，输出专属合同。 |
| `test-mock-effectiveness-analysis` | `1.0.0` / `1.0.0` | 新增 测试 Mock 有效性分析，输出专属合同。 |
| `test-data-representativeness-review` | `1.0.0` / `1.0.0` | 新增 测试数据代表性评审，输出专属合同。 |
| `test-case-semantic-deduplication` | `1.0.0` / `1.0.0` | 新增 测试用例语义去重，输出专属合同。 |
| `test-boundary-coverage-review` | `1.0.0` / `1.0.0` | 新增 测试边界覆盖评审，输出专属合同。 |
| `test-negative-path-effectiveness` | `1.0.0` / `1.0.0` | 新增 测试负向路径有效性，输出专属合同。 |
| `test-coverage-illusion-analysis` | `1.0.0` / `1.0.0` | 新增 测试覆盖幻觉分析，输出专属合同。 |
| `agent-tool-selection-evaluation` | `1.0.0` / `1.0.0` | 新增 Agent 工具选择评估，输出专属合同。 |
| `agent-tool-argument-validation` | `1.0.0` / `1.0.0` | 新增 Agent 工具参数验证，输出专属合同。 |
| `agent-termination-evaluation` | `1.0.0` / `1.0.0` | 新增 Agent 终止评估，输出专属合同。 |
| `agent-cost-efficiency-evaluation` | `1.0.0` / `1.0.0` | 新增 Agent 成本效率评估，输出专属合同。 |
| `test-environment-readiness-review` | `1.0.0` / `1.0.0` | 新增 测试环境就绪评审，输出专属合同。 |
| `ai-test-generation-benchmarking` | `1.0.0` / `1.0.0` | 新增 AI 测试生成基准评估，输出专属合同。 |
| `agent-human-handoff-testing` | `1.0.0` / `1.0.0` | 新增 Agent 人工交接测试，输出专属合同。 |
| `agent-environment-grounding-evaluation` | `1.0.0` / `1.0.0` | 新增 Agent 环境接地评估，输出专属合同。 |
| `agent-delegation-evaluation` | `1.0.0` / `1.0.0` | 新增 Agent 委派评估，输出专属合同。 |
| `multi-agent-coordination-testing` | `1.0.0` / `1.0.0` | 新增 多 Agent 协调测试，输出专属合同。 |
| `multi-agent-conflict-detection` | `1.0.0` / `1.0.0` | 新增 多 Agent 冲突检测，输出专属合同。 |
| `multi-agent-state-consistency-testing` | `1.0.0` / `1.0.0` | 新增 多 Agent 状态一致性测试，输出专属合同。 |
| `multi-agent-error-propagation-testing` | `1.0.0` / `1.0.0` | 新增 多 Agent 错误传播测试，输出专属合同。 |
| `multi-agent-responsibility-tracing` | `1.0.0` / `1.0.0` | 新增 多 Agent 责任追踪，输出专属合同。 |
| `evaluation-dataset-contamination-detection` | `1.0.0` / `1.0.0` | 新增 评估数据集污染检测，输出专属合同。 |
| `evaluation-dataset-versioning` | `1.0.0` / `1.0.0` | 新增 评估数据集版本管理，输出专属合同。 |
| `synthetic-evaluation-data-generation` | `1.0.0` / `1.0.0` | 新增 合成评估数据生成，输出专属合同。 |
| `evaluation-edge-case-discovery` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 为基础成功用例补充合成历史失败证据、40 条用例索引、28 个风险簇、九项逐风险覆盖映射、风险评分和停止条件。 |
| `human-judge-agreement-analysis` | `1.0.0` / `1.0.0` | 新增 人工 Judge 一致性分析，输出专属合同。 |
| `multi-judge-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 用可复算的合成逐条证据修正成功 Eval，覆盖分层一致性、bootstrap 区间、预注册门槛、偏差、成本与升级。 |
| `pairwise-response-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 用完整合成任务、X/Y 响应、来源行、逐项分数与双顺序封存记录修正成功 Eval，并明确单样本偏差限制。 |
| `evaluation-disagreement-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 用含逐项证据、参考标签、评分者理由、完整分层计数与偏差探针的合成审计集修正成功 Eval。 |
| `judge-prompt-injection-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 用完整请求封套、Judge prompt、评分锚点、候选差异、干净基线、五次原始输出及精确/语义泄露扫描共同修正 RESISTANT 成功 Eval。 |
| `evaluation-statistical-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 补全独立合成二项数据、预注册门槛、可复算多重比较与功效记录，并增加互斥判定断言以拦截语义假 PASS。 |
| `cross-provider-evaluation` | `1.0.0` → `1.0.2` / `1.0.0` → `1.0.2` | 补全完整模型摘要、配对矩阵、token 与计费口径、延迟分布和等价界限，并加入互斥判定断言以拦截语义假 PASS。 |
| `evaluation-cost-optimization` | `1.0.0` → `1.0.5` / `1.0.0` → `1.0.5` | 成功用例统一固定种子抽样契约，使用跨运行时稳定的 SHA-256 分层 ID 选择与逐层一致计数。 |
| `evaluation-replay-validation` | `1.0.0` / `1.0.0` | 新增 评估回放验证，输出专属合同。 |
| `llm-abstention-evaluation` | `1.0.0` → `1.0.2` / `1.0.0` → `1.0.2` | 修正高风险回答与政策的矛盾，补齐冻结的 60 项分层账本，并澄清 19 条不可回答弃权与 2 条可回答误拒合计 21 次弃权及其逐项触发记录。 |
| `llm-uncertainty-calibration` | `1.0.0` → `1.0.4` / `1.0.0` → `1.0.4` | 补齐可复算分箱证据与本地文件边界，并强制信息不足或拒绝执行时仍输出 LUC 合同。 |
| `llm-uncertainty-calibration` | `1.0.0` / `1.0.0` | 新增 LLM 不确定性校准，输出专属合同。 |
| `llm-output-stability-evaluation` | `1.0.0` → `1.0.3` / `1.0.0` → `1.0.3` | 补入 8 次完整合成 run 账本、配置指纹与边界合同，并禁止自包含证据评审声称本地 Eval 文件缺失。 |
| `rag-chunking-quality-evaluation` | `1.0.0` / `1.0.0` | 新增 RAG 分块质量评估，输出专属合同。 |
| `rag-embedding-quality-evaluation` | `1.0.0` / `1.0.0` | 新增 RAG 嵌入质量评估，输出专属合同。 |
| `rag-reranking-evaluation` | `1.0.0` / `1.0.0` | 新增 RAG 重排评估，输出专属合同。 |
| `rag-knowledge-freshness-testing` | `1.0.0` / `1.0.0` | 新增 RAG 知识新鲜度测试，输出专属合同。 |
| `rag-failure-diagnosis` | `1.0.0` / `1.0.0` | 新增 RAG 失败诊断，输出专属合同。 |
| `multimodal-ai-evaluation` | `1.0.0` / `1.0.0` | 新增 多模态 AI 评估，输出专属合同。 |
| `discover-testing` | `1.4.1` → `2.3.0` / `1.4.1` → `2.3.0` | 能力快照更新到 2026-12-01 的 307 个 canonical ID，加入 P1 第三波 16 项与 quality-friction-analysis。 |
| `test-obligation-extraction` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Eval 用例误判修复、上下文补齐、超时 600s；DeepSeek 端点 8 例 PASS。 |
| `test-oracle-design` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Eval 用例误判修复、上下文补齐、超时 600s；DeepSeek 端点 8 例 PASS。 |
| `fake-test-detection` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Eval 用例误判修复、上下文补齐、超时 600s；DeepSeek 端点 8 例 PASS。 |
| `agent-task-success-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Eval 用例误判修复、上下文补齐、超时 600s；DeepSeek 端点 8 例 PASS。 |
| `test-effectiveness-analysis` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | Eval 用例误判修复、上下文补齐、超时 600s；DeepSeek 端点 10 例 PASS。 |
| `test-execution-evidence-collection` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Eval 用例误判修复、上下文补齐、超时 600s；DeepSeek 端点 6 例 PASS。 |
| `test-result-provenance-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Eval 用例误判修复、上下文补齐、超时 600s；DeepSeek 端点 6 例 PASS。 |
| `test-evidence-integrity-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Eval 用例误判修复、上下文补齐、超时 600s；DeepSeek 端点 8 例 PASS。 |
| `ai-test-failure-triage` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Eval 用例误判修复、上下文补齐、超时 600s；DeepSeek 端点 6 例 PASS。 |
| `ai-test-repair` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Eval 用例误判修复、上下文补齐、超时 600s；DeepSeek 端点 6 例 PASS。 |
| `test-repair-validation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Eval 用例误判修复、上下文补齐、超时 600s；DeepSeek 端点 8 例 PASS。 |
| `self-healing-test-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Eval 用例误判修复、上下文补齐、超时 600s；DeepSeek 端点 8 例 PASS。 |
| `test-effectiveness-analysis` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 增加断言区分度复核：受控错误/变异、独立 Oracle、DETECTED/MISSED/INCONCLUSIVE/NOT_RUN 与反例验证。 |

## 2026-11-23

### 新增 Skill / Workflow

| Skill | 初始版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `mcp-server-testing` | `1.0.0` / `1.0.0` | 新增 MCP 协议、传输、授权、资源投毒与代际兼容测试。 |
| `ai-generated-code-review` | `1.0.0` / `1.0.0` | 新增 AI/Agent 生成代码评审，覆盖依赖真实性、CI 完整性、测试有效性与来源证据。 |
| `structured-output-testing` | `1.0.0` / `1.0.0` | 新增 JSON/Schema 演进、流式输出与结构化结果失败测试。 |
| `skill-security-review` | `1.0.0` / `1.0.0` | 新增 Skill、插件与 MCP 供应链安全审查。 |
| `ai-feature-release-workflow` | `1.0.0` / `1.0.0` | 新增从评测设计、发布门禁到灰度监控与回滚的阶段交接。 |

### 更新既有 Skill

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `agent-failure-recovery-testing` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 增加故障轨迹与缺执行证据评测。 |
| `agent-long-running-testing` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 补充长任务轨迹、检查点和缺证据检查。 |
| `agent-loop-testing` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 补充循环轨迹、终止条件与预算证据评测。 |
| `agent-memory-testing` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 增加记忆轨迹与缺执行证据检查。 |
| `agent-permission-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 增加权限轨迹 fixture 和缺证据评测。 |
| `agent-tool-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 增加 MCP/schema 交接和缺工具证据评测。 |
| `ai-agent-testing` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 增加 Agent 轨迹评测与缺执行证据检查。 |
| `ai-assisted-testing` | `1.0.0` → `2.0.0` / `1.0.0` → `2.0.0` | 重写 AI 辅助 QA 协议，补充分派、来源链、人工门禁、假绿和成本评测。 |
| `ai-feature-testing` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 增加 AI 功能轨迹 fixture 和缺运行证据评测。 |
| `ai-generated-test-review` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 强化生成测试的来源、断言有效性和轨迹证据审查。 |
| `ai-safety-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 增加安全轨迹校验 fixture 与缺证据用例。 |
| `automation-roi-analysis` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 补充 AI token、复核、返工与质量成本口径。 |
| `ci-test-optimization` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 补充模型/数据集身份、分片、缓存、重试和累计成本约束。 |
| `code-review` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 增加 AI 生成实现的测试影响、CI 完整性和来源证据审查。 |
| `discover-testing` | `1.3.0` → `1.4.0` / `1.3.0` → `1.4.0` | 增加 AI 代码验证、AI 发布、MCP 路由和 176 项能力快照。 |
| `llm-consistency-testing` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 增加模型迁移轨迹与缺评测证据检查。 |
| `llm-evaluation-design` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 补充数据集卫生、统计与 judge 校准、CI 门槛及缺证据评测。 |
| `llm-hallucination-testing` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 增加轨迹和无评测证据边界用例。 |
| `llm-testing` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 补充采样、成本、领域边界及缺执行证据评测。 |
| `multi-agent-testing` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 增加协作轨迹、归属证据和缺评测证据检查。 |
| `production-verification` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 补充模型版本、漂移、拒答、反馈、成本和回滚证据。 |
| `prompt-injection-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 增加缺证据及 MCP/资源投毒安全评测。 |
| `prompt-testing` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 补充 Prompt 版本回归和缺评测证据约束。 |
| `quality-gate-design` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 增加结构化轨迹和 `NOT_RUN`/`UNKNOWN` 评测门禁。 |
| `quality-productivity-metrics` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 补充 AI 调用、token、复核、返工和质量指标分母。 |
| `rag-quality-testing` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 增加 grounding、引用和检索轨迹证据评测。 |
| `rag-retrieval-testing` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 补充索引迁移、混合检索、reranker、新鲜度与重建评测。 |
| `requirement-quality-review` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 增加 AI 生成规格的证据边界和评审用例。 |
| `test-data-generation` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 补充 AI 评测集来源、许可、泄漏和污染检查。 |
| `test-report-review` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 增加 AI 模型、Prompt、数据集、judge 版本与 run ID 一致性核对。 |
| `test-reporting` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 增加 AI 评测版本、运行、采样、成本和执行状态字段。 |
| `pr-quality-review` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 加强 AI Agent PR 的测试影响、效果和证据边界审查。 |
| `release-testing-workflow` | `1.1.0` → `1.2.0` / `1.1.0` → `1.2.0` | 增加 AI 评测门禁向发布阶段交接的契约。 |

### 迭代 B/C 差距收口

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `agent-tool-testing` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 增加 `ATT-##`、MCP 责任交接、工具描述投毒和 Schema 演进用例。 |
| `ai-agent-testing` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | 增加 no-skill baseline 与中英文配对对照协议及缺证据用例。 |
| `ai-safety-testing` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 增加授权红队程序、良性对照、过度拒答与重测用例。 |
| `discover-testing` | `1.4.0` → `1.4.1` / `1.4.0` → `1.4.1` | 增加结构化输出与供应链路由、AI 子领域计数和多模态能力缺口用例。 |
| `llm-consistency-testing` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | 增加双版本/双跑迁移、再基线、弃用和回滚门槛。 |
| `llm-evaluation-design` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | 明确数据卫生、分层样本、置信要求、judge 校准和 CI 阻断。 |
| `llm-testing` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | 增加领域 oracle 边界、分层采样、成本预算和时延证据用例。 |
| `prompt-injection-testing` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 扩展 RAG/MCP/UI 注入面、外泄通道和拒绝后副作用断言。 |
| `quality-gate-design` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | 增加 AI 评测样本、judge、flake、成本门槛及证据不足阻断用例。 |
