<div align="right"><strong>🇨🇳 中文</strong> | <a href="./analytical-skill_EN.md">🇬🇧 English</a></div>

# 分析型 Skill 案例：functional-testing

## 当前范围

[当前中文质量档案](../../governance/data/skill-quality-profiles/functional-testing-zh.json)绑定当前包哈希，范围是静态检查，尚未确认达成等级。Q1–Q7 均为 `UNASSESSED`，没有已确认的证据等级。它没有当前模型行为、自然选择、增益或业务验收证据。下表中的历史结果只用于说明已知行为和 Eval 限制。

## 行为到 Case 的追溯

| ID | 行为要求 | 现有 Case 与判定限制 |
|---|---|---|
| B01 | 优先覆盖已知支付风险 | [basic-success](../../../skills/zh/testing-types/functional-testing/evals/cases/basic-success.yaml) 有支付、风险排序、边界和异常规则。词语匹配需结合输出语义复核。 |
| B02 | 信息不完整时标注假设与缺口 | [edge-incomplete-input](../../../skills/zh/testing-types/functional-testing/evals/cases/edge-incomplete-input.yaml) 检查假设和缺口表达，不能单独判定假设是否合理。 |
| B03 | 按风险排序并覆盖降级 | [edge-risk-priority](../../../skills/zh/testing-types/functional-testing/evals/cases/edge-risk-priority.yaml) 检查优先级和关键链路。历史中文样本出现过措辞误判，见[缺陷记录](https://github.com/naodeng/awesome-qa-skills/blob/ef49d0da844cbb2f1f7e20964896e59d4872c1bc/evidence/skill-quality/2026-10-03-codex-pilot/FINDINGS.md)。 |

## 历史证据与当前结论

历史 PASS、FAIL 和 Judge 记录不能替代当前包运行。复核时保留原结果，检查当前 Case 和判定规则，再按[Skill-up 映射指南](../guides/SKILL_UP_MAPPING.md)运行获授权的评测并登记新证据。模型行为和自然选择未运行时继续记录为 NOT_RUN。

[Quick Start](../QUICK_START.md)提供从风险档案到质量报告的步骤。[实践指南](../PRACTICE_GUIDE.md)列出所有专题规则。
