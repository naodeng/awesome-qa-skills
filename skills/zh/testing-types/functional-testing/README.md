# 功能测试

## Skill 介绍

需要在真实项目里处理 functional testing 相关任务；需要一份可以直接用于执行、评审或跟进的结果。

## 如何使用

1. 打开当前目录下的 `SKILL.md`，先确认这个技能是否匹配你的任务。
2. 在 AI 工具里调用 `@skill functional-testing`，再补充你的真实业务背景和目标。
3. 如果你有格式要求（如表格、清单、报告），把要求直接写在需求里。

## 安装

推荐使用 `npx skills` 安装中文版。默认安装到当前项目，全局安装可加 `-g`。同一目标只选一种语言。

```bash
npx skills add https://github.com/naodeng/awesome-qa-skills/tree/main/skills/zh --skill functional-testing
```

## 评测说明

本轮评测将确定性事实检查与开放语义解释分开。`evals/graders/` 校验本用例的业务关系或宿主状态；语义质量以对应 rubric 或单独评审为准，脚本通过不等于真实执行通过。
