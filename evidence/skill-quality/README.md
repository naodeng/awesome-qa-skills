<div align="right"><strong>🇨🇳 中文</strong> | <a href="./README_EN.md">🇬🇧 English</a></div>

# Skill Quality Evidence

本目录用于存放经过审阅或由 runner 生成的 Skill 质量证据说明和报告资产。每份报告的运行范围、模型、版本、未执行项和可支持声明必须单独明确，不能从一个 Pilot 推断全仓库通过。

## 可复核证据

- [资源迁移](2026-12-22-content-migration.json)、[流程覆盖](workflow-template-coverage.json)与[历史回显回归](2026-12-22-ev01-final.json)记录确定性检查的范围。
- [业务选例](2026-12-20-v22-business-batches/luna-max/index.json)和[产物验证](artifact-cost-batch1/validation.json)分别记录历史模型结果与本地验证。失败、包哈希和未验证项按原记录解释。
- [十月试验与复测](https://github.com/naodeng/awesome-qa-skills/tree/ef49d0da844cbb2f1f7e20964896e59d4872c1bc/evidence/skill-quality)仅保留在 Git。五个 Skill 的十个语言包在[快照复核](https://github.com/naodeng/awesome-qa-skills/blob/ef49d0da844cbb2f1f7e20964896e59d4872c1bc/docs/skill-quality-engineering/CURRENT_EVIDENCE_REVIEW.md)时均已变化。三个中文任务的重复采样不能证明当前效果或统计增益。

原始输出、运行日志和重复采样留在本地或 CI 产物中。只有仍被引用的可复核结论、必要输入与失败证据进入仓库。

## 最低记录字段

可复核的证据至少应记录：

- Skill commit 或 version；
- Eval version 与 case id；
- engine、provider、requested/observed model；
- judge 类型与 judge model（如适用）；
- environment 与 timestamp；
- result、failure classification、trace/artifact 位置；
- limitations；
- 证据支持和不支持的质量声明。

未知值写 `unknown`，不得猜测；凭据、Cookie、Bearer token 和不必要的敏感内容不得写入证据。

## 证据状态与声明边界

证据报告应使用仓库已有的 `PASS`、`FAIL`、`BLOCKED`、`NOT_RUN`、`NOT_SCORED`、`UNASSESSED` 和 `INSUFFICIENT_EVIDENCE` 语义。没有真实 Agent、目标环境、跨模型或业务验收证据时，结果保持 `NOT_RUN`、`BLOCKED` 或 `INSUFFICIENT_EVIDENCE`；静态门禁和 `skill-up validate` 不能升级为运行时质量、兼容性、业务效果或 release approval 结论。

证据只能支持与其层级相称的质量声明，遵循：

```text
Quality Claim <= Available Evidence
```

方法论入口见 [SQET](../../docs/skill-quality-engineering/README.md)，状态与报告结构见 [Skill Evaluation Contract](../../docs/governance/SKILL_EVALUATION_CONTRACT.md)。
