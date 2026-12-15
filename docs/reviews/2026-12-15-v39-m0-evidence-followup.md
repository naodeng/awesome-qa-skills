<div align="right"><strong>🇨🇳 中文</strong> | <a href="./2026-12-15-v39-m0-evidence-followup_EN.md">🇬🇧 English</a></div>

# v3.9-RC M0 证据补充

## M0-03 历史需求追踪

复查 v3.9-RC 审查包。`historical-v2/MASTER_CANDIDATE_REGISTER.md` 与 `TRACEABILITY.md` 提供候选 ID 和来源优先级，现有 [341 项对账](../governance/data/v39-candidate-reconciliation.json)保留这些统计。`SPECIALIZED_DESIGNS_001_059.md` 明确将输入、方法、负例与边界标为新拟设计。它们不能证明不可见历史原子需求的原文或批准状态。

**状态 OPEN，范围已澄清。** 用户指定的需求基线就是 v3.9-RC 审查包。以包内候选 ID、来源优先级、专项设计及分组核验任务追踪到现行决策、验收和证据。现有 341 项对账保留了来源和六维匹配；设计草案与分组任务的细节程度不同。尚未映射的验收或证据逐项标注未知。包内未提供的更早历史条款记为来源限制，无需向用户索取其他文件，也不补造原文。

## M0-05 合成 runner Spike

附件 `workflow-v3.7/BENCHMARK_FIXTURES.md` 和 `fixtures.json` 给出 BM-01/BM-03 的开发样例及预期。本次将其具体化为[本地样例](../../evals/benchmarks/v39-m0/fixtures.json)，用[参考 runner](../../scripts/run_v39_m0_spike.py)检查恒真断言能否区分正确值与变异值，以及记录状态能否独立于 Agent 自述进行核对。四个对照均符合预期，结果和文件哈希见[参考结果](../governance/data/v39-m0-spike-result.json)。缺证为 INCONCLUSIVE，必需门禁缺失为 BLOCKED。

另用 Codex 只读模式对英文 Skill 各运行一次合成输入。BM-01 识别恒真断言，正常对照没有确认假测试；BM-03 空状态判 FAILED。最初的正常状态样例因缺创建轨迹判 PARTIAL，补充运行关联的前后状态及授权日志后判 SUCCESS。原始输出全部保留，逐条解释由本次 Codex 审查完成，尚无独立人工签审。见[输入、哈希和逐条解释](../governance/data/v39-m0-codex-spike.json)。

**状态 SPIKE_COMPLETE。** 结论仅限上述开发样例，未验证中文包、总体检出率、稳定性或生产表现。参考 runner 与 Codex 语义判断为两类证据。每个基准仅有一个负例和一个正常对照，不能据此估计总体性能。

### 保留集计划

由独立审查者设计不同金额、断言形式、记录状态与授权轨迹的样例，先固定预期、来源、分层和版本，再冻结输入及哈希。开发人员不得使用保留集调参。按基准分别报告负例检出数/执行数、正常对照误报数/执行数和未执行数。独立标注及样本量尚未确认，保留集未执行。

### 复核命令

```bash
python3 scripts/run_v39_m0_spike.py
python3 scripts/render_v39_m0_codex_input.py BM-03-P01-r2
python3 -m unittest scripts.tests.test_v39_m0_spike
```

第二条只生成输入。重跑 Codex 需单独调用 `codex exec --ephemeral -s read-only -m gpt-6-luna -c 'model_reasoning_effort="max"' -`，将生成的输入传入标准输入。原始输出应另存并独立审查。
