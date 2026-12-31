# performance-test-jmeter (ZH)

## Skill 介绍

设计 JMeter 测试计划，覆盖 Thread Group、Sampler、数据集、断言、Timer、CLI 执行和 HTML 报告。

## 如何使用

1. 打开当前目录下的 `SKILL.md`，先确认这个技能是否匹配你的任务。
2. 在 AI 工具里调用 `@skill performance-test-jmeter`，再补充你的真实业务背景和目标。
3. 如果你有格式要求（如表格、清单、报告），把要求直接写在需求里。

## 执行入口

将已审核的 JMX 路径设置到 TEST_PLAN，再运行 bash scripts/run-tests.sh。runner 需要 JMeter、Java 和 Python 3；JTL 校验器仅使用标准库。JMeter 返回 0 后，runner 会检查非空且受支持的 CSV/XML JTL，并拒绝失败或无法判定的样本结果。JMeter 非零退出码会原样返回。此检查不判定 SLO 门槛。

## 安装

推荐使用 `npx skills` 安装中文版。默认安装到当前项目，全局安装可加 `-g`。同一目标只选一种语言。

```bash
npx skills add https://github.com/naodeng/awesome-qa-skills/tree/main/skills/zh --skill performance-test-jmeter
```
