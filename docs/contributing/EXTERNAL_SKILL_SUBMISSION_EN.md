<div align="right"><a href="./EXTERNAL_SKILL_SUBMISSION.md">🇨🇳 中文</a> | <strong>🇬🇧 English</strong></div>

# External Skill Submission Guide

Use this guide to recommend an upstream-maintained Skill in the community external Skills tables. Listings are for discovery and do not enter this repository's Skill catalog, installation inventory, or counts. To include Skill files in this repository, follow the [contribution guide](../../CONTRIBUTING_EN.md) and [Skill authoring guide](../../skills/SKILL_AUTHORING_EN.md).

## Before submitting

1. Search existing issues, PRs, and both README tables for duplicates. You may open an issue first with the source and QA use case.
2. Describe the QA scenario, inputs, outputs, and limitations. Match claims to the linked Skill and scripts at the checked version.
3. Link the upstream repository, `SKILL.md`, directory, and applicable plugin or package manifest. Prefer a checked release tag or commit. Verify the license, version, distribution channel, and check date. Mark unpublished information as unknown.
4. Describe the runtime and dependencies, including CLI, MCP, accounts, API keys, costs, and differences between free and paid features. Disclose hooks, telemetry and opt-out settings, external requests, permissions, file writes, and test execution boundaries. Distinguish standalone Skill behavior from the full plugin.
5. Disclose your relationship with the upstream project, including any role as author, maintainer, or commercial representative. Do not include real secrets or personal data in examples.

## Changes and verification

- Add a row to both the [Chinese table](../../README.md#community-recommended-external-skills) and [English table](../../README_EN.md#community-recommended-external-skills). Keep the Skill, type, submitter, source, version, limitations, and check date aligned with the existing table format.
- External listings usually change only the two READMEs. If copying upstream files or changing a repository Skill, explain the reason and follow the repository's Skill requirements.
- State the verification scope in the PR. Mark runtime evaluation as not run when only source and metadata were checked. For runtime checks, include the environment, commands, results, and sanitized evidence.
- Run `bash scripts/check_skills_quality.sh` from the repository root. For distribution compatibility changes, run `SKILLS_CLI_PACKAGE="$PWD" bash scripts/check_skills_cli_compatibility.sh`. Record PASS, FAIL, SKIPPED, or NOT_RUN and explain skipped or unrun checks. Do not report skipped checks as passed.
- Check the diff against current `main` and resolve conflicts while preserving existing entries. If CI needs maintainer approval, state that and update the PR description when checks on the current commit finish.

## PR template

Use the [external Skill PR template](../../.github/PULL_REQUEST_TEMPLATE/external-skill.md). When opening a GitHub PR, select it with the URL parameter `?template=external-skill.md`. Suggested title `docs(readme): add <skill-name> to community external Skills`.
