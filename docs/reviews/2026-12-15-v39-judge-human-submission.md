<div align="right"><strong>🇨🇳 中文</strong> | <a href="./2026-12-15-v39-judge-human-submission_EN.md">🇬🇧 English</a></div>

# v3.9-RC 人工盲审校准

**按审查者自述和提交表，校准通过。** `naodeng` 声明已在揭盲前独立完成 61 条判断。已核对全部编号、语言、Skill、用例和理由，并复算指标。见[逐条提交记录](2026-12-15-v39-judge-human-submission.json)。

| 指标 | 提交表复算 | 阈值 |
| --- | ---: | ---: |
| 一致率 | 57/61，93.44% | ≥90% |
| Cohen κ | 0.8691 | ≥0.80 |
| 边界一致率 | 20/20，100% | 100% |

## 证据范围

人工声明称初始盲判后才比对答案键。当前本机声明的人工标志为 true，未接触答案键标志为 false。后者没有区分初始判断与事后比对。原本机审查表仍标记为 Agent，提交的 61 条判定和理由与该表完全一致。

本次以用户提供的署名声明和逐条表为人工自述证据。独立盲判的时间顺序未经额外核实。原 Agent 表与 W3 标签保留。该校准只覆盖历史冻结输出。

M6 的人工校准条件按自述达标。当前包运行证据仍需单独评估，Registry 保持 `PARTIALLY_SCORED`。

复算命令如下。该命令使用单独的人工提交记录。

```bash
python3 scripts/v39_independent_judge_review.py score-submission
```
