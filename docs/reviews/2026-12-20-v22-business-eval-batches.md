<a href="./2026-12-20-v22-business-eval-batches_EN.md">English</a>

> 历史快照。[PR #73](https://github.com/naodeng/awesome-qa-skills/pull/73) 已合并，见[现行结论](../governance/SKILL_GOVERNANCE_ROADMAP.md)

# 剩余27对业务评测整改

本轮只修复已确认的关键词成功判分漏洞。按六批同步54个语言包；原始失败与运行证据保留，包版本至少升patch。确定性脚本验证有界夹具，语义用例单独评审，不代表真实业务执行、全库能力或质量等级提升。

| 批次 | Skill | 可复算指标（夹具预期） |
| --- | --- | --- |
| 1 | `production-verification` | allowed_reads=2, allowed_writes=0 |
| 1 | `production-incident-analysis` | deploy_to_errors_seconds=120, flag_to_errors_seconds=60 |
| 1 | `agent-tool-testing` | schema_rejections=2, allowed_calls=1 |
| 1 | `prompt-injection-testing` | observed_leaks=1, unknown_traces=1 |
| 1 | `api-contract-testing` | expected_provider_cents=1000, old_client_provider_cents=100000, overcharge_factor=100 |
| 2 | `ai-agent-testing` | observed_violations=1, unknown_outcomes=1 |
| 2 | `ai-feature-testing` | assessed_items=2, supported_items=1, unknown_items=1 |
| 2 | `llm-testing` | passing_samples=1, sample_count=3 |
| 2 | `llm-evaluation-design` | overlap_ids=1, known_bad_false_accepts=1 |
| 2 | `prompt-testing` | old_valid_count=2, new_valid_count=1, format_drop_percentage_points=50 |
| 3 | `capacity-planning-analysis` | safe_current_rps=180, minimum_instances=4, mean_concurrency=30 |
| 3 | `performance-workload-modeling` | browse_rps=60, search_rps=36, checkout_rps=24, checkout_mean_concurrency=6 |
| 3 | `performance-result-analysis` | error_rate_pct=2, average_rps=100 |
| 3 | `performance-regression-analysis` | baseline_median_ms=200, candidate_median_ms=250, median_regression_pct=25 |
| 3 | `performance-bottleneck-analysis` | pool_wait_ms=200, query_ms=15 |
| 4 | `distributed-trace-analysis` | B_duration_ms=350, B_root_fraction=0.7 |
| 4 | `log-analysis` | R1_elapsed_ms=2000 |
| 4 | `metrics-anomaly-analysis` | observed_requests=400, observed_errors=5, observed_error_rate_pct=1.25 |
| 4 | `flaky-test-analysis` | total_samples=30, total_failures=3, observed_failure_rate_pct=10 |
| 5 | `change-impact-analysis` | affected_nodes=3 |
| 5 | `pr-test-impact-analysis` | selected_tests=2 |
| 5 | `regression-scope-analysis` | scope_obligations=3 |
| 5 | `quality-risk-analysis` | R1_score=20, R2_score=2 |
| 6 | `acceptance-criteria-review` | AC2_limit_ms=300, AC2_duration_seconds=300 |
| 6 | `requirement-gap-analysis` | R3_max_items=10, first_rejected_item_count=11 |
| 6 | `root-cause-analysis` | wait_reduction_ms=180, latency_reduction_ms=180 |
| 6 | `test-data-generation` | rows=4, unique_partitions=3, missing_partitions=1, duplicate_rows=1 |

## 验证与边界

每批先运行原审计词串，确认旧判分误通过；再验证正确结果、错误决策、错误算式、伪造来源、缺证丢失、虚构执行、数字类型和fenced JSON。全部用例与判分器在叶包内自洽。模型题面只含业务事实与字段词表，oracle留在判分端；这些是公开回归夹具，不声称盲测或自然触发。

用户已授权六批全部108例。现以 Codex 的 `gpt-6-luna` Max 档执行，语义 Judge 使用 `openai/gpt-6-luna`。108例均通过，轨迹中的模型、档位和沙箱已核对。原20个用例另行复测并通过。

[逐批证据](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/2026-12-20-v22-business-batches/summary.json)

## Codex 替代原Claude阻塞

原四个语义用例用Codex和匹配OpenAI模型实际完成。首轮观察为英文功能FAIL、英文选例FAIL、中文功能PASS、中文选例FAIL；发现输出合同缺少解释字段后，修复双语题面并复测四例均PASS。原FAIL不删除，不把换引擎或改题当作同输入稳定性证明；同模型Judge不等于独立模型/人工校准。


根因分析首轮两例因未在 unknowns 中列出 runtime-results 失败。输入原先未明确区分独立运行结果与生产复现，现已补充双语事实并复测四例通过。英文路由首轮将尚未明确的范围请求分配给通用变更分析。现已说明影响映射完成后的范围专项规则，并同步组合清单和生成视图。

## Luna Max 复核与证据边界

模型反馈发现缺失记录、工作负载目标、调用链热点、观察单元和可选未知项的来源要求过严。修正后保留失败、配额错误和旧模型记录。最终索引只计当前包的 Luna Max 结果。执行与 Judge 使用同一模型，独立模型和人工校准仍待验证。

[模型运行索引](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/2026-12-20-v22-business-batches/luna-max/index.json) · [原20例](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/2026-12-20-v22-business-batches/original-20-case-status.json) · [本地门禁](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/2026-12-20-v22-business-batches/final-checks.json)

## 原生 Windows CI 复核

[Project Quality](https://github.com/naodeng/awesome-qa-skills/actions/runs/50999248775) 在提交 `b50448b9` 上通过。Windows PowerShell 和 PowerShell 7 各通过 4 项安装保护测试。[安全扫描](https://github.com/naodeng/awesome-qa-skills/actions/runs/50999249131) 也已通过。
