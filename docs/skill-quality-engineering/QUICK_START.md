<div align="right"><strong>🇨🇳 中文</strong> | <a href="./QUICK_START_EN.md">🇬🇧 English</a></div>

# SQET Quick Start

用一次 `functional-testing` 评审走完风险、行为、运行证据和质量档案。实际模型运行会产生费用，本指南只给出命令，不代表已运行。

## 1. 定义范围和风险

复制[风险档案模板](./templates/SKILL_RISK_PROFILE_TEMPLATE_ZH.md)，记录语言包、包版本、评审范围和七项风险。按[风险评测指南](./guides/RISK_BASED_EVALUATION.md)选取检查，并说明排除项。

## 2. 连接行为和现有 Case

从 `SKILL.md` 与主 prompt 提炼可观察行为，复制[行为契约模板](./templates/SKILL_BEHAVIOR_CONTRACT_TEMPLATE_ZH.md)。标记 Behavior ID、严重性、Oracle 和 Case ID。先检查现有 Eval，避免维护重复用例。

## 3. 先执行静态门禁

```bash
bash scripts/check_skills_quality.sh
```

使用[等级验收指南](./guides/LEVEL_ACCEPTANCE.md)确认可支持的等级。配置通过只证明结构和断言有效。

## 4. 有授权时运行并保留证据

```bash
SKILL_UP_WORKSPACE_ROOT=evidence/skill-quality/runs \
  bash scripts/run_skill_eval.sh skills/zh/testing-types/functional-testing/evals/eval.yaml
```

命令会调用 Eval 配置指定的模型，可能产生费用。运行目录会写入 `evidence/skill-quality/runs/`。检查 `run-manifest.json`、原始报告、Case 状态和包指纹，再按[Skill-up 映射指南](./guides/SKILL_UP_MAPPING.md)登记报告和档案引用。不得把未运行的案例标成 PASS。

## 5. 生成并复核质量档案

复制[机器可读质量档案起始文件](./templates/SKILL_QUALITY_PROFILE_STARTER.json)，生成当前包指纹并编辑 JSON：

```bash
cp docs/skill-quality-engineering/templates/SKILL_QUALITY_PROFILE_STARTER.json \
  evidence/skill-quality/profiles/functional-testing-zh.json
python3 scripts/check_skill_quality_profile.py fingerprint \
  skills/zh/testing-types/functional-testing
```

将输出填入 `package_sha256`，并确认 `skill_dir` 与 `language`。Markdown [质量档案模板](./templates/SKILL_QUALITY_PROFILE_TEMPLATE_ZH.md)是评审工作表，不是 JSON 输入文件。只在有对应已复核证据时填写域状态、逐域证据等级、声明和引用；没有证据的域保持 `UNASSESSED` 并使用 `null`。

保存并填写后运行：

```bash
python3 scripts/check_skill_quality_profile.py validate evidence/skill-quality/profiles/functional-testing-zh.json
python3 scripts/check_skill_quality_profile.py summary evidence/skill-quality/profiles/functional-testing-zh.json
```

`validate` 检查结构与来源。评审者仍需核对原始产物和结论。Benchmark、Judge 与证据继承详见[指南目录](./guides/README.md)。
