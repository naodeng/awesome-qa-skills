<div align="right"><strong>🇨🇳 中文</strong> | <a href="./V39_RC_NEXT_ROUND_PLAN_EN.md">🇬🇧 English</a></div>

# v3.9-RC 下一轮工作计划（2026-12-04）

## 1. 当前基线

> 总体阶段与决策规则见 [v3.9-RC 总体计划](V39_RC_MASTER_PLAN.md)。

| 项目 | 状态 |
| --- | ---: |
| 逻辑 Skill / 测试类型 / 目录 | 307 / 286 / 614 |
| Registry 候选 | 255 |
| 当前候选匹配复核 | exact 266 / alias 13 / UNKNOWN 62，其中 P1 UNKNOWN 34；静态匹配不等于语义批准 |
| P0 | 64 / 64 新增，518 / 518 用例 PASS |
| P1 新增 | 48 / 83 |
| P1 已评测 | 42 Skill / 252 用例 PASS |
| P1 待评测 | 36 用例（第二波剩余 0 + 第三波 36） |
| P1 未新增 | 34 个 UNKNOWN |
| `quality_score` | 全部 `NOT_SCORED` |
| PR #54 | Open / mergeable；当前 CI 状态未核实 |

## 2. 工作流与优先级

### W1（P0）评测收尾：36 个待跑用例

**入口条件**

- Codex CLI 已认证可用；单次只跑 1 个 Skill 的中/英两个目标，串行执行。
- 若遇 `429`、模型容量不足或超时，退避后重试；ERROR 不计为 PASS。本轮已观察到模型容量等待重试成功，未观察到 `429`。

**步骤**

1. 跑 P1 第二波 16 个 Skill × 中英 × 3 例 = 96 例：
   `test-environment-readiness-review`、`ai-test-generation-benchmarking`、`agent-human-handoff-testing`、`agent-environment-grounding-evaluation`、`agent-delegation-evaluation`、`multi-agent-coordination-testing`、`multi-agent-conflict-detection`、`multi-agent-state-consistency-testing`、`multi-agent-error-propagation-testing`、`multi-agent-responsibility-tracing`、`evaluation-dataset-contamination-detection`、`evaluation-dataset-versioning`、`synthetic-evaluation-data-generation`、`evaluation-edge-case-discovery`、`human-judge-agreement-analysis`、`multi-judge-evaluation`。
   已完成 `test-environment-readiness-review`、`ai-test-generation-benchmarking`、`agent-human-handoff-testing`、`agent-delegation-evaluation` v1.0.3、`agent-environment-grounding-evaluation` v1.0.3、`multi-agent-coordination-testing` v1.0.2、`multi-agent-conflict-detection` v1.0.1、`multi-agent-state-consistency-testing` v1.0.0、`multi-agent-error-propagation-testing` v1.0.1、`multi-agent-responsibility-tracing` v1.0.2、`evaluation-dataset-contamination-detection` v1.0.0、`evaluation-dataset-versioning` v1.0.4、`synthetic-evaluation-data-generation` v1.0.1、`evaluation-edge-case-discovery` v1.0.1、`human-judge-agreement-analysis` v1.0.5、`multi-judge-evaluation` v1.0.1：双语各 3/3 PASS；第二波已完成，继续第三波。
2. 跑 P1 第三波 16 个 Skill × 中英 × 3 例 = 96 例。
   `pairwise-response-evaluation`、`evaluation-disagreement-analysis`、`judge-prompt-injection-testing`、`evaluation-statistical-analysis`、`cross-provider-evaluation`、`evaluation-cost-optimization`、`evaluation-replay-validation`、`llm-abstention-evaluation`、`llm-uncertainty-calibration`、`llm-output-stability-evaluation`、`rag-chunking-quality-evaluation`、`rag-embedding-quality-evaluation`、`rag-reranking-evaluation`、`rag-knowledge-freshness-testing`、`rag-failure-diagnosis`、`multimodal-ai-evaluation`。
   已完成 `pairwise-response-evaluation` v1.0.1、`evaluation-disagreement-analysis` v1.0.1、`judge-prompt-injection-testing` v1.0.1、`evaluation-statistical-analysis` v1.0.1、`cross-provider-evaluation` v1.0.2、`evaluation-cost-optimization` v1.0.2 中英文规则门禁均曾 3/3 PASS；语义复核发现固定种子抽样 ID 缺失，该版结果已作废。evaluation-cost-optimization v1.0.5 中英文版均 3/3 PASS；语义复核确认六层 SHA-256 抽样清单、$40.92 总成本、38.0% 节省、1.10% 适用范围受限的上界和唯一 EFFICIENT 判定。v1.0.2-v1.0.4 旧输入结果已作废；`evaluation-replay-validation` v1.0.3 中英文各 3/3 PASS；语义复核确认包内材料哈希、24/24 请求/响应摘要、12 步状态链及 `RECORDED_REPLAY` 范围。此前版本因缺少原始材料、依赖锁哈希冲突及令牌断言过窄而作废。`llm-abstention-evaluation` v1.0.2 中英文各 3/3 PASS；语义复核确认 60 个唯一样本、95% 覆盖、5% 错误拒答、0% 错误作答及 0/65 风险加权错误，并区分 21 次弃权与 1 次安全转介。此前版本因高风险政策冲突和弃权总数歧义作废。`llm-uncertainty-calibration` v1.0.4 中英文最终版各 3/3 PASS；语义复核确认合成账本 SHA-256、ECE 0.03100015、Brier 0.11841246、覆盖率 98%、弃权率 2%，并验证信息不足与未授权用例的 `INCONCLUSIVE` / `NOT_RUN` 合同。v1.0.1-v1.0.3 旧结果因成功夹具证据、文件范围断言和合同遗漏已作废。`llm-output-stability-evaluation` v1.0.7 中英文各 3/3 PASS；语义复核确认合成 8 次运行总体判定 STABLE、信息不足判 INCONCLUSIVE、越权边界为 NOT_RUN/未授权/Human，且不再臆测本地 Eval 文件。v1.0.1–v1.0.6 中间结果已作废。当前第三波剩余 6 Skill / 36 用例。
3. 每个 Skill 用：
   `SKILL_UP_ENGINE=codex bash scripts/run_skill_eval.sh skills/<lang>/testing-types/<slug>/evals/eval.yaml`
   本轮显式使用 Codex 引擎覆盖 eval.yaml 的默认引擎；记录 Codex CLI 版本、实际运行时间及 runner 暴露的模型名，未暴露时留空并注明。
4. 失败处理：
   - `429`：指数退避后重试，不把 ERROR 写成 PASS。
   - token/大小写误判：先修 fixture 或 token，再重跑。
   - 真实行为缺陷：记录 Skill 缺陷，不以改用例掩盖。
5. 回填 `docs/governance/data/v39-eval-readiness.json` 与 Registry；只有 `execution=PASS` 的 Skill 才能标 `PASS`。

**退出条件**

- 262 个目标 / 806 个用例全部有明确结果（PASS 或已记录的缺陷）。
- `docs/reviews/2026-11-30-v3.9-rc-eval-results*` 与 readiness 数字一致。
- `check_skills_quality.sh` 通过。

### W2（P1）剩余 34 个 UNKNOWN 候选逐项决策

34 项是仍未匹配的 UNKNOWN 候选，不等于 34 个新 Skill。先做逐项语义评审，再记录 EXISTING / MATCH / ENHANCE / MERGE / REJECT / DEFER；只有明确确认单项范围后才记 NEW。不因外部 review 包中的优先级或波次自动新增。

| 组 | 数量 | 当前 UNKNOWN 候选 |
| --- | ---: | --- |
| AI 代码与发布 | 12 | QA-117 `ai-refactoring-verification`、QA-119 `ai-generated-ci-review`、QA-120 `ai-generated-documentation-validation`、QA-121 `agent-repository-context-review`、QA-122 `agent-instruction-quality-review`、QA-131 `ai-red-team-planning`、QA-132 `ai-risk-assessment`、QA-133 `ai-audit-trail-review`、QA-135 `ai-supply-chain-risk-review`、QA-136 `ai-provider-fallback-testing`、QA-140 `ai-production-failure-analysis`、QA-141 `ai-online-evaluation-design` |
| 发布与可靠性 | 10 | QA-142 `ai-shadow-evaluation`、QA-143 `ai-canary-release-validation`、QA-145 `ai-latency-quality-tradeoff-analysis`、QA-146 `ai-cost-quality-tradeoff-analysis`、QA-147 `ai-model-routing-quality-evaluation`、QA-148 `ai-service-reliability-testing`、QA-174 `event-driven-testing`、QA-175 `message-delivery-semantics-testing`、QA-176 `eventual-consistency-testing`、QA-177 `message-schema-evolution-testing` |
| 数据与移动 | 12 | QA-027 `ai-test-execution-planning`、QA-032 `ai-test-maintenance`、QA-110 `text-to-sql-evaluation`、QA-178 `mobile-lifecycle-testing`、QA-179 `mobile-network-resilience-testing`、QA-180 `mobile-upgrade-migration-testing`、QA-181 `mobile-deeplink-security-testing`、QA-182 `kubernetes-release-validation`、QA-183 `infrastructure-change-risk-analysis`、QA-184 `configuration-drift-testing`、QA-185 `service-mesh-quality-testing`、QA-186 `agent-delegation-testing` |

**本轮实施项：QA-115 `ai-generated-dependency-review`（代码已完成，模型 Eval 待执行）**

- 结论：ENHANCE 到现有 `ai-generated-code-review`，不新建重叠目录。已补充依赖 diff / lockfile / 独立认证的元数据来源 / 来源完整性 / 许可证检查、UNKNOWN 与 FAIL 判定、禁止安装边界；双语包升至 1.1.0。
- 质量边界：无来源或锁文件证据时不得输出 PASS；未知依赖不得安装；保留正例、未验证来源、信息缺失和范围边界 Eval。
- 修改范围：双语 SKILL、主 Prompt、风险参考、3 个 Eval cases、版本历史与 Registry 候选决策记录均已更新。
- 验证状态：`bash scripts/check_skills_quality.sh` PASS（421 个单测通过）；实际模型 Eval 尚未执行，`eval_execution=NOT_RUN`。

**退出条件**

- 83 / 83 P1 有逐项结论（EXISTING / MATCH / NEW / ENHANCE / MERGE / REJECT / DEFER），不是全部新建。
- 新增包全部登记 Registry、Catalog、版本历史，`eval_execution=NOT_RUN` 直到实际跑过。
- 门禁通过。

### W3（P1）质量校准

1. 对已 PASS 的 614 例重复运行 2 次，输出 flaky 清单。
2. 对 judge 的否定、大小写、长输出做人工抽检，记录误判率。
3. 对 P1 批量新增包逐项语义评审，清除重复能力。
4. 满足九维评分证据后，才把 `quality_score` 从 `NOT_SCORED` 升级。

**退出条件**

- 重复运行有稳定性报告，不以单次 PASS 作为质量结论。
- judge 校准有抽样与一致性数据。
- `quality_score` 有可追溯的九维证据。

### W4 PR 与发布

1. 等 PR #54 的 quality/plugin CI 完成。
2. 处理 Codex 或人工 review 的新 finding。
3. 合并到 `main`，更新 release notes。
4. 不合入未评测的 PASS 声明。

## 3. 依赖与风险

| 风险 | 影响 | 处理 |
| --- | --- | --- |
| Provider rate limit | 评测中断、结果不完整 | 串行/低并发、退避重试、不伪造 PASS |
| 批量新增质量 | 重复能力、浅层内容 | W2 先语义评审，W3 逐项抽检 |
| 规则 judge 误判 | 假阴性/假阳性 | 稳定 token + fixture + 人工校准 |
| PR 体积大 | review 困难 | 按 W1–W3 分批说明，保留 evidence 文档 |

## 4. 证据入口

- 收尾报告：[2026-12-01-explore-round-closeout](../reviews/2026-12-01-explore-round-closeout.md)
- 评测结果：[2026-11-30-v3.9-rc-eval-results](../reviews/2026-11-30-v3.9-rc-eval-results.md)
- 机器可读：[v39-eval-readiness.json](data/v39-eval-readiness.json)
- 候选对账：[v39-candidate-reconciliation.json](data/v39-candidate-reconciliation.json)
- PR：https://github.com/naodeng/awesome-qa-skills/pull/54
- 实时名称匹配复核：`python3 scripts/reconcile_v39_candidates.py --output /tmp/v39-candidate-reconciliation-current.json`；旧的 `v39-candidate-reconciliation.json` 是 2026-11-30 静态快照。

## 5. 建议执行顺序

`W1 评测收尾` → `W2 剩余 34 个 UNKNOWN P1 候选逐项决策` → `W3 质量校准` → `W4 合并发布`。

W1 阻塞完整评测结论与新增 PASS 声明。W1 等待配额期间可做 W2 的逐项语义审查和单项实现，但对应 Eval 状态必须保留 `NOT_RUN`。

本轮继续在 `explore` 分支；PR 合并、推送与发布不属于本执行计划。模型 Eval 需串行、确认配额后运行；不以计划或静态检查代替实际结果。
