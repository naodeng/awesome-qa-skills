---
name: requirement-ambiguity-analysis
description: Use this skill when requirement wording has unclear actors, references, scope, quantities, conditions, timing, states, or acceptance criteria; triggers include 需求歧义分析, requirement ambiguity, and unclear requirements.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.2"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "zh-CN"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# 需求歧义分析

识别需求中无法唯一理解或无法判定的表达，保留原句与来源，说明缺少哪个区分条件，以及如何由责任角色关闭问题。它分析 under-specification，不替用户选择解释。

## 何时使用

- 需求包含“及时”“快速”“必要时”“正常”“支持”等未定义词。
- 角色、对象、范围、数量、条件、时间、状态或验收判定有多种可能解释。
- 需要判断一句话是普通歧义，还是已经构成跨来源冲突。

不适用于已有明确互斥规则的最终裁决、测试执行或凭常识补全业务规则。

## 输出格式选项

- 默认输出 Markdown；用户要求表格、CSV 或 JSON 时，保留相同的证据、状态、影响、责任角色和验证字段。
- 不把结构化格式或静态清单写成执行、通过、批准或发布证据。

## 如何使用

1. 先读取本 Skill 的主 Prompt，并提供目标、范围、材料、环境和已有证据。
2. 按 Prompt 的输入审计和输出合同执行；缺少信息时交付带边界的初版。
3. 对每条发现保留来源、证据状态、影响、责任角色、关闭条件和验证方法。

## 工作方式

1. 阅读并遵循 `prompts/requirement-ambiguity-analysis.md`。
2. 先做输入审计，区分已知、缺失、冲突、过期、范围外和最小假设。
3. 逐条保留含歧义的原句、来源、适用范围和缺失区分项；列出可能理解，但不选择其中一个。
4. 按交付、质量和可测性影响排序，给出可指派、可关闭的问题和验证方式。
5. 若材料明确互斥，标为冲突并建议使用 `requirement-conflict-detection`；只写 Skill 名称，不链接其内部文件。

## 领域执行要点

上述大写判定仅用于逐项决策附表；原RA finding仍使用ambiguous/missing/untestable/conflict/stale/out_of_scope。CLEAR是正确对照，放总览并说明可测，不为满足finding模板制造问题。

1. 保留需求ID、来源、版本和原文；先分清同一句多解AMBIGUOUS、没有规则MISSING_RULE、来源矛盾CONFLICT和明确可测CLEAR，不能为凑发现误报正常简写。
2. 每项歧义并列至少两种合理解释、适用条件、不同业务/测试后果和支持原文；无第二种合理解释时检查是否其实是缺资料。
3. 用最小判别问题区分解释，例如起算事件、比较符、并发提交点或包含范围；提供建议选项，但保留产品负责人最终决定。
4. 明确的标准标CLEAR并给可观察预期；未知结果不补自定时限、阈值或业务规则。按影响与实施阻塞排澄清优先级。

## 核心约束

- 使用 `RA-##` 标识发现；至少区分 `ambiguous`、`missing`、`untestable`、`conflict` 和 `out_of_scope`。
- 不把缺失阈值、角色、格式、时限、状态或权限从常识中补出来。
- 每条重要发现保留 `source`、原句、缺失区分项、可能解释、影响、优先级、问题、责任角色和验证方式。
- 信息不足时仍给最小可用初版，并显式列出假设和 3–5 个高价值问题。
- 不决定哪种解释是最终需求，不代替产品、业务或合规角色裁决。

## 参考文件

- 校准领域结果、正确对照或证据缺口时，读取 [references/domain-decision-example.md](references/domain-decision-example.md) 的脱敏输入、逐项预期与复算依据。

- 每次产出前必须阅读 `prompts/requirement-ambiguity-analysis.md`。
- 需要回归本 Skill 时使用 `evals/eval.yaml` 和 `evals/cases/`；文件结构或规则评测不代表真实项目效果。
- 独立使用无需仓库脚本。维护者可用仓库中的 `$REPO_ROOT/scripts/run_skill_trace_eval.py` 预览本包的 `evals/trigger-prompts.csv` 和 `evals/local-rules.json`。仅在明确授权后添加 `--run`。缺少 `skill.selection` 证据时标记 `BLOCKED`，不能推断触发成功。
- 以上是仓库根目录下的开发验证步骤；独立安装的 Skill 包不包含仓库级 runner，运行时不依赖该脚本。

## 最佳实践

- 优先处理高影响且可验证的缺口，使用最小实验或补证动作降低不确定性。
- 将事实、证据支持的推断、建议和 Human 决策分开，避免把假设升级为结论。

## 交付前自检

- [ ] 已引用歧义原句和来源
- [ ] 已说明缺少的可判定区分项，而不是只说“有歧义”
- [ ] 已把可能理解和最终裁决分开
- [ ] 已对 P0/P1 问题给出责任角色、关闭条件和验证方式
- [ ] 已将明确冲突路由出去，没有静默选边

## 常见误区

- 把“行业通常如此”当成需求事实。
- 只改写句子，不说明不同理解会造成什么影响。
- 把两个版本或不同适用范围的规则强行合并。
- 以“信息不足”为由拒绝输出任何可用初版。
