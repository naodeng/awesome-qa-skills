# performance-test-jmeter (EN)

## Skill Overview

Design JMeter test plans with Thread Groups, samplers, data sets, assertions, timers, CLI runs, and HTML reports.

## How to Use

1. Open `SKILL.md` in this folder and confirm this skill fits your task.
2. In your AI tool, call `@skill performance-test-jmeter`, then add your real project context and goal.
3. If you need a specific output shape, include it directly in your request.

## Runner

Set TEST_PLAN to the reviewed JMX file and run bash scripts/run-tests.sh. The runner requires JMeter, Java, and Python 3; the JTL validator uses only the standard library. After JMeter exits with code 0, it checks a nonempty supported CSV/XML JTL and rejects failed or indeterminate sample outcomes. Nonzero JMeter exit codes are preserved. This check does not evaluate SLO thresholds.

## Installation

Use `npx skills` to install the English package in the current project. Add `-g` for a global installation. Choose one language per target.

```bash
npx skills add naodeng/awesome-qa-skills --skill performance-test-jmeter
```
