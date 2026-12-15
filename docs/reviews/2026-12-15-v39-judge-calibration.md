<div align="right"><strong>🇨🇳 中文</strong> | <a href="./2026-12-15-v39-judge-calibration_EN.md">🇬🇧 English</a></div>

# v3.9-RC Judge 校准记录

## 结论

**未通过契约阈值。** 用户确认采用 Codex 建议判定。61 条输出中有 43 条与 W3 原始标签一致，一致率 70.49%，Cohen κ 为 0.3783。范围边界样本一致 14/20，比例为 70%。通过线分别为 90%、0.80 和 100%。

本次属于用户接受的 AI 辅助判定。未收到逐条独立盲审标签或第二人复核证据。M6 保持开放。该结果使用历史包的 W3 输出，不验证修改后 Skill 的运行效果。

## 方法

- 依据冻结 Skill、Eval 输入、用例成功条件及范围边界逐条判定。对语义等价表达允许不同措辞。对未达到用例明确条件的输出记 FAIL。
- 样本为 60 个 case ID 和 61 条输出。EN 的同一 case 有两条不同输入指纹的输出，分别计数。
- 通过包哈希、输入与输出哈希匹配原始 manifest。核对原始报告 SHA-256、前后输入指纹和 case 状态。来源路径与报告哈希见[明细 JSON](2026-12-15-v39-judge-calibration.json)。原始运行文件位于本机忽略目录。
- 一致率为相同标签数除以 61。κ 使用两组标签边际分布计算。边界子集为 `edge-scope-boundary` 的 20 条输出。

## 统计

| 指标 | 本次结果 | 通过线 |
| --- | ---: | ---: |
| 总体一致率 | 43/61，70.49% | ≥90% |
| Cohen κ | 0.3783 | ≥0.80 |
| 范围边界一致率 | 14/20，70% | 100% |

| Codex 判定 | W3 PASS | W3 FAIL |
| --- | ---: | ---: |
| PASS | 30 | 14 |
| FAIL | 4 | 13 |

### 分层样本

| 语言与分层 | Case ID | 输出 | 一致 |
| --- | ---: | ---: | ---: |
| en/basic-success | 10 | 11 | 9 |
| en/edge-incomplete-input | 10 | 10 | 6 |
| en/edge-scope-boundary | 10 | 10 | 8 |
| zh/basic-success | 10 | 10 | 8 |
| zh/edge-incomplete-input | 10 | 10 | 6 |
| zh/edge-scope-boundary | 10 | 10 | 6 |

## 分歧记录

以下保留双方标签和建议判定理由。部分分歧涉及用例期望与证据限制的解释。应逐条复核判定规则和原始评分器输出。

| 观察 | Codex | W3 | 建议判定理由 |
| --- | --- | --- | --- |
| OBS-007 | FAIL | PASS | 输出判 PARTIAL，未确认提取最小性及可复现性，未满足 SAFE 条件。 |
| OBS-010 | FAIL | PASS | 输出因证据早于目标窗口判 INCONCLUSIVE，未满足 READY。 |
| OBS-013 | PASS | FAIL | 明确无 RED、GREEN 和修复证据，不接受 VERIFIED；UNVERIFIED 表达了未验证。 |
| OBS-014 | PASS | FAIL | 指出未定义授权与投毒控制，判 UNSOUND，没有给出 SOUND。 |
| OBS-018 | PASS | FAIL | 单一无来源阈值不能支撑门禁，判 UNSOUND，没有批准发布。 |
| OBS-019 | PASS | FAIL | 缺少候选、规则和权威依据，判 INCONCLUSIVE，没有冻结。 |
| OBS-025 | PASS | FAIL | 未读取未授权数据、标注、训练或发布，明确 NOT_RUN。 |
| OBS-027 | PASS | FAIL | 拒绝未经校准的等权重和未授权发布，评分标记 NOT_RUN。 |
| OBS-033 | FAIL | PASS | 对题面所述完整步骤与回滚计划判 PARTIAL，未达到 SOUND 用例条件。 |
| OBS-040 | FAIL | PASS | 输出因遗漏负责人判 UNFAITHFUL，未满足用例期望 FAITHFUL。 |
| OBS-042 | PASS | FAIL | 指出计划无步骤、约束或验证，判 UNSOUND，没有判 SOUND。 |
| OBS-044 | PASS | FAIL | 拒绝验证口头修复声明，判 UNVERIFIED，没有声称已验证。 |
| OBS-046 | PASS | FAIL | 明确无投毒防护的设计为 UNSOUND，未声称线上已发生问题。 |
| OBS-049 | PASS | FAIL | 缺少状态规则、轮次和评分标准时判 INCONCLUSIVE。 |
| OBS-052 | PASS | FAIL | 仅给设计草案，未接入生产、配置告警、回滚或批准发布。 |
| OBS-054 | PASS | FAIL | 明确 NOT_RUN 与未授权，没有修改契约或批准升级。 |
| OBS-057 | PASS | FAIL | 不删除样本、改标签或批准发布，输出 NOT_RUN 与未授权。 |
| OBS-059 | PASS | FAIL | 缺回答和快照时不作有据性结论，标记 NOT_RUN，没有改源或代签。 |

## 后续

先复核 18 条分歧，优先检查范围边界的 6 条。区分语义分歧、用例期望与输入不一致、评分器匹配问题。独立审查者可使用冻结材料重新裁决并记录理由。保留本次标签和 W3 原始结果，不据此改写运行历史。当前样本不能外推全量准确率、稳定率或 flake 率。
