# 功能测试

## Skill 介绍

需要在真实项目里处理 functional testing 相关任务；需要一份可以直接用于执行、评审或跟进的结果。

## 如何使用

1. 打开当前目录下的 `SKILL.md`，先确认这个技能是否匹配你的任务。
2. 在 AI 工具里调用 `@skill functional-testing`，再补充你的真实业务背景和目标。
3. 如果你有格式要求（如表格、清单、报告），把要求直接写在需求里。

## 一键安装脚本

在仓库根目录执行：

### macOS / Linux

```bash
bash ./scripts/install-skills-mac.sh --tool codex --lang zh --skill functional-testing
```

### Windows PowerShell

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\install-skills-windows.ps1 -Tool codex -Lang zh -Skill functional-testing
```

## 评测说明

本轮评测将确定性事实检查与开放语义解释分开。`evals/graders/` 校验本用例的业务关系或宿主状态；语义质量以对应 rubric 或单独评审为准，脚本通过不等于真实执行通过。
