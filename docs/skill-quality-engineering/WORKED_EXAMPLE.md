<div align="right"><strong>🇨🇳 中文</strong> | <a href="./WORKED_EXAMPLE_EN.md">🇬🇧 English</a></div>

# 功能测试完整实践案例

范围为当前包静态评估及历史行为追溯。[当前档案](../../evidence/skill-quality/profiles/functional-testing-zh.json)仅达 L1。历史结果无法证明当前行为。

## 风险与行为

支付风险遗漏影响高，触发歧义中等。文本计划副作用低。自然选择与实际执行需要独立证据。

| ID | 行为 | 当前用例与断言 | 历史证据 | 限制与行动 |
|---|---|---|---|---|
| B01 | 优先支付风险 | [basic-success](../../skills/zh/testing-types/functional-testing/evals/cases/basic-success.yaml) — 风险/优先级、边界/异常模式 | [grading](../../evidence/skill-quality/2026-10-03-codex-pilot/artifacts/core/functional-testing-zh/iteration-1/basic-success/with_skill/grading.json) | PASS；仅词语检查 |
| B02 | 列出信息缺口 | [edge-incomplete-input](../../skills/zh/testing-types/functional-testing/evals/cases/edge-incomplete-input.yaml) — 假设与缺口模式 | [grading](../../evidence/skill-quality/2026-10-03-codex-pilot/artifacts/core/functional-testing-zh/iteration-1/edge-incomplete-input/with_skill/grading.json) | PASS；无法证明假设合理 |
| B03 | 排序并说明降级 | [edge-risk-priority](../../skills/zh/testing-types/functional-testing/evals/cases/edge-risk-priority.yaml) — P0 与关键链路检查 | [grading](../../evidence/skill-quality/2026-10-03-codex-pilot/artifacts/core/functional-testing-zh/iteration-1/edge-risk-priority/with_skill/grading.json) | 中文原轮措辞误判 FAIL，见缺陷记录 |

上表概括对应语言的断言，精确模式见 YAML。中文风险用例链接保留历史失败样本，后续修复另行记录。

[缺陷记录](../../evidence/skill-quality/2026-10-03-codex-pilot/FINDINGS.md)

## 回归与证据决定

B03 展示 Eval 缺陷。保留原失败，复核当前模式并补充遗漏优先级的反例后重跑。当前行为和自然选择仍为 NOT_RUN。显式调用无法证明选择。当前 L1 档案没有增益或 Runtime 声明。

执行和记录方式见[实践指南](./PRACTICE_GUIDE.md)。
