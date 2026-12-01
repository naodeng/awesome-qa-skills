# Quality Friction Analysis Integration Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Add a discoverable, self-contained Chinese and English `quality-friction-analysis` Skill to the current Awesome QA Skills tree.

**Architecture:** Adapt the supplied leaf packages under `skills/{zh,en}/testing-types`, then update existing catalog, README, history, and generated inventory surfaces without changing unrelated skills.

**Tech Stack:** Markdown, YAML, repository Python/Bash quality scripts, and the `skill-up` evaluation runner.

**Spec:** `docs/superpowers/specs/2026-12-01-quality-friction-analysis-current-baseline-design.md`

## Global Constraints

- Use canonical name `quality-friction-analysis` for both directories, `SKILL.md` frontmatter, `agents/openai.yaml` metadata keys, and Eval paths.
- Set both packages to `1.0.0` and record that initial version in both histories.
- Keep each language leaf package self-contained; do not import articles, toolkit files, previews, or ZIP packages.
- Preserve the current P1 wave packages and all unrelated existing data; do not commit or push.
- Keep facts, hypotheses, unknowns, and evidence states distinct; do not claim quality gains without comparable evidence.

## Review Focus

- Narrative-only or incomplete input must yield a bounded first pass and explicit gaps.
- Overlapping time intervals or multiple work items must not be double-counted as total elapsed time.
- Required controls and no observed defects must not be treated as proof that a control is unnecessary.
- Faster AI generation with unverified or worse quality must not be reported as a quality benefit.
- Ambiguous causes must remain hypotheses with competing explanations and a minimal validation method.

---

### Task 1: Add the bilingual Skill packages

**Files:**
- Create `skills/zh/testing-types/quality-friction-analysis/` with `SKILL.md`, `prompts/quality-friction-analysis.md`, `output-formats.md`, `agents/openai.yaml`, `evals/eval.yaml`, and four Eval cases.
- Create the corresponding nine files under `skills/en/testing-types/quality-friction-analysis/`.

**Interfaces:**
- Consumes the supplied packages under `Downloads/quality-friction-complete-final/skill/skills/{zh,en}/testing-types/quality-friction-analysis/`.
- Produces matching, independently installable language packages.

- [ ] Adapt frontmatter to repository conventions and set both versions to `1.0.0`.
- [ ] Preserve the eight-dimension method, friction categories, evidence rules, safeguards, metrics, and improvement validation.
- [ ] Preserve the four scenarios in each language: basic success, incomplete input, scope boundary, and AI cost/quality equivalence.
- [ ] Confirm corresponding resource names and no cross-Skill internal links.

### Task 2: Update repository discovery surfaces and counts

**Files:**
- Modify `docs/catalog/skills-index.md` and `docs/catalog/skills-index_EN.md`.
- Modify `skills/zh/README.md`, `skills/en/README.md`, root `README.md`, and root `README_EN.md`.
- Modify `docs/governance/SKILL_VERSION_HISTORY.md` and `docs/governance/SKILL_VERSION_HISTORY_EN.md`.
- Modify current counts in both `QA_SKILLS_EVOLUTION_ROADMAP` files and both `BILINGUAL_CONSISTENCY_CONTRACT` files.
- Regenerate `docs/generated/skill-inventory.md` and both generated governance inventories.

**Interfaces:**
- Consumes the Task 1 package paths and canonical ID.
- Produces matching discovery links and current totals of 291 Skills per language, 270 testing types, and 582 directories.

- [ ] Add matching Chinese and English rows using each existing table format.
- [ ] Update the `2026-12-01` version-history tables with a concise matching summary.
- [ ] Update all current count summaries to 291 / 270 / 582 and refresh generated inventories.

### Task 3: Run gates and evaluations

**Files:**
- Check files added or modified by Tasks 1 and 2 only; preserve other work.

**Interfaces:**
- Consumes both packages and repository links.
- Produces PASS, FAIL, NOT_RUN, or BLOCKED for each check, distinguishing structure from behavior.

- [ ] Run `bash scripts/check_skills_quality.sh` and fix failures caused by this integration.
- [ ] Run `bash scripts/check_skills_cli_compatibility.sh`; record any external or environment blocker.
- [ ] Run Chinese and English `scripts/run_skill_eval.sh` commands when the configured runner and engine are available.
- [ ] Review the final diff for bilingual alignment, leaf independence, version history, accurate counts, and preserved P1 work.
