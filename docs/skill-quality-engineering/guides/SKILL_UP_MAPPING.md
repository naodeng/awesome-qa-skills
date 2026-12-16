<div align="right"><strong>🇨🇳 中文</strong> | <a href="./SKILL_UP_MAPPING_EN.md">🇬🇧 English</a></div>

# Skill-up 映射与完整示例

本指南用现有 `functional-testing` Case 展示从行为要求到运行清单和 Quality Profile 的链路。这里只检查配置和已有源文件，没有运行模型。运行命令供获授权且确认预算后使用。

## 1. 从行为契约关联 Case

填写行为契约中的一项要求：

| 字段 | 示例 |
|---|---|
| Behavior ID | B01 |
| 行为 | 在功能测试方案中覆盖已知支付回调超时风险 |
| 严重性 | High |
| Oracle | 检查支付风险、优先级、边界和失败路径，并人工核对语义 |
| Case ID | basic-success |
| 限制 | 字词匹配只能做基础护栏，不能单独证明风险分析正确 |

来源是 [basic-success.yaml](../../../skills/zh/testing-types/functional-testing/evals/cases/basic-success.yaml)。它使用 `input.prompt` 提供任务，使用 `expect.must_contain` / `must_not_contain` 与 `judge.success` 描述机器可检查的条件。不要把概念字段 `behavior.must` 写入 skill-up YAML。完整字段和版本支持以仓库当前 Eval 为准。

该 Case 的核心断言包括：

```yaml
expect:
  must_contain:
    - "支付"
  must_not_contain:
    - "TODO"
    - "我无法"

judge:
  type: rule_based
  success:
    - output_matches:
        all:
          - "任务理解"
          - "(风险|优先级)"
          - "(边界|极值|限制)"
          - "(异常|负向|失败)"
```

这些是文本规则。它们不能证明领域语义正确，所以 B01 的 Oracle 还要求人工检查输出和任务事实。

## 2. 静态校验 Eval

```bash
skill-up validate skills/zh/testing-types/functional-testing/evals/eval.yaml
```

PASS 代表配置有效。它不代表 Case 已运行，也不代表模型行为正确。

## 3. 运行并检查原始证据

获授权、确认模型可用并接受成本后，使用仓库 runner：

```bash
bash scripts/run_skill_eval.sh skills/zh/testing-types/functional-testing/evals/eval.yaml
```

默认输出在 `.skill-up-workspaces/functional-testing/runs/<run-directory>/`。检查 `run-manifest.json` 和它所引用的原始 `report.json`。确认 Skill 包哈希、`input_fingerprint` 前后相同、运行状态、每个 Case 状态、引擎和模型信息。失败、中断或未报告的项目照实记录。

## 4. 将完整运行目录归档

运行前确保任务没有个人信息或受限业务数据。保留 `run-manifest.json` 与它引用的原始报告。运行目录内其它文件按仓库证据政策审查后再归档。

```bash
mkdir -p evidence/skill-quality/runs
cp -R .skill-up-workspaces/functional-testing/runs/<run-directory> evidence/skill-quality/runs/
shasum -a 256 evidence/skill-quality/runs/<run-directory>/run-manifest.json
```

保留目录结构，manifest 中的 `raw_report_path` 才能继续定位原始报告。不要编辑报告或 manifest。若内容需脱敏，基于不含敏感信息的任务重新运行并归档。

## 5. 将运行引用写入档案

用当前包指纹初始化档案：

```bash
python3 scripts/check_skill_quality_profile.py fingerprint skills/zh/testing-types/functional-testing
```

将返回值填入 Quality Profile 的 `package_sha256`。运行档案通过 `evidence` 引用清单，声明范围必须包含该清单的真实 `run_id`：

```json
{
  "id": "eval-run-<RUN_ID_SUFFIX>",
  "path": "evidence/skill-quality/runs/<run-directory>/run-manifest.json",
  "sha256": "<运行 shasum 命令得到的 64 位摘要>"
}
```

若运行清单和原始报告均为稳定 PASS，可添加范围为 `configured_eval:<run_id>` 的 `eval_pass` 声明。这个声明仅表示该配置评测通过。它不替代行为、自然选择、兼容性或增益声明。

## 6. 校验档案并保留真实状态

```bash
python3 scripts/check_skill_quality_profile.py validate evidence/skill-quality/profiles/functional-testing-zh.json
python3 scripts/check_skill_quality_profile.py summary evidence/skill-quality/profiles/functional-testing-zh.json
```

校验器检查包哈希、manifest、原始报告哈希和 Case 结果。提交前核对文件路径为仓库相对路径，并让评审者检查原始输出及 B01 的语义 Oracle。未运行时保留 NOT_RUN。运行无法判定时使用 BLOCKED。不能从静态配置推导 PASS。

## 增益评审

Q5 需要相同任务的有 Skill 和无 Skill 两份实际运行。两份 Run ID 必须不同，评测前确定主指标、Rubric、方向和最低有意义变化。只有对照数据支持改善时才允许 Q5 或 uplift 声明为 PASS。计划见[Benchmark 设计](./BENCHMARK_DESIGN.md)，字段见[Benchmark 计划模板](../templates/BENCHMARK_PLAN_TEMPLATE_ZH.md)。
