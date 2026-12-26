# Test Reporting

## Skill Overview

Summarize test scope, quality status, risks, defects, and next steps. When a report includes AI-effect or model-evaluation claims, record model, prompt, dataset, judge, run, sampling, token cost, evaluator, and execution state; without a model version or run ID, keep the AI-effect conclusion `UNKNOWN`.

## How to Use

1. Open `SKILL.md` in this folder and confirm this skill fits your task.
2. In your AI tool, call `@skill test-reporting`, then add your real project context and goal.
3. If you need a specific output format (table, checklist, report), include it directly in your request.

## Installation

Use `npx skills` to install the English package in the current project. Add `-g` for a global installation. Choose one language per target.

```bash
npx skills add naodeng/awesome-qa-skills --skill test-reporting
```
