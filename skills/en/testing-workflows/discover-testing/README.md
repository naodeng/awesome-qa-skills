# Testing Skill Discovery

## Skill Overview

Need to decide which testing skill should be used before execution; The request mixes multiple testing directions or phases.

## How to Use

1. Open `SKILL.md` in this folder and confirm this skill fits your task.
2. In your AI tool, call `@skill discover-testing`, then add your real project context and goal.
3. If you need a specific output format (table, checklist, report), include it directly in your request.

## Installation

Use `npx skills` to install the English package in the current project. Add `-g` for a global installation. Choose one language per target.

```bash
npx skills add naodeng/awesome-qa-skills --skill discover-testing
```

## Evaluation notes

Deterministic facts and open explanations are assessed separately. `evals/graders/` checks fixture business relations or host availability; semantic quality uses the corresponding rubric or independent review. Script success is not runtime success.
