<div align="right"><strong>🇨🇳 中文</strong> | <a href="./SKILL_QUALITY_CI_GUIDE.md">🇬🇧 English</a></div>

# Skill 质量 CI 指南

## 现有门禁
运行 `bash scripts/check_skills_quality.sh` 校验仓库。分发变更运行 `bash scripts/check_skills_cli_compatibility.sh`。检查 skill-up 是否可用及校验是否跳过。

## 变更评审
| 变更 | 复核与重验 |
|---|---|
| 描述 | 自然选择、正负例和相邻用例 |
| 提示词 | 受影响行为与回归 |
| 参考资料 | 领域正确性与受影响输出 |
| 脚本 | Runtime、权限、产物和副作用 |
| Eval 或 rubric | 对照样例、校准和可比性 |
| Runtime 或模型 | 对应兼容性与行为 |

## 门禁决定
PR 使用现有静态门禁。按风险选择行为运行并记录范围。必需项 FAIL 阻止通过，BLOCKED 和 NOT_RUN 表示条件未满足。修改 Skill 前核查未知归因。发布责任人复核关键回归、证据和缺口。高成本采样须在约定预算内安排。

这些是建议流程。Runtime 门禁需要单独配置 CI 和凭据。
