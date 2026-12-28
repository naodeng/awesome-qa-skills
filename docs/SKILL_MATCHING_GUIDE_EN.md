<div align="right"><a href="./SKILL_MATCHING_GUIDE.md">🇨🇳 Chinese</a> | <strong>🇬🇧 English</strong></div>

# Skill Capability Matching Guide

Per-candidate decisions live in `governance/skill-governance-registry.yaml`; the Matching Register is a generated view. Regenerate it and run `--check` after changing the registry.

Every candidate must be matched before a directory is created. The only outcomes are `EXISTING`, `ENHANCE`, `MERGE`, `MATCH`, and `NEW`.

Review name, purpose, inputs, outputs, decision logic, and workflow role. `EXISTING` and `MATCH` create no directory; `ENHANCE` improves an existing Skill; `MERGE` adds a mode, rule, or subflow; only `NEW` may create a bilingual standalone Skill. Record evidence in the Matrix and Project. Static review is not runtime proof.

## Limited review state

`REVIEWED_WITH_LIMITATION` means the six evidence fields were located and structurally compared, but project context, semantic equivalence, runtime results, or Eval evidence is still missing. It is not an approval or executable state; `MATCH`, `MERGE`, `ENHANCE`, and `NEW` remain candidate conclusions until Phase 1 review, so the Registry alone must not create, modify, or delete a Skill.

## Typical mappings

The [20-row typical mapping review](./SKILL_MATCHING_REGISTER_EN.md#mappings) is generated from the Registry and covers 13 candidate mappings plus 7 Existing self-reviews. The Matrix `Related / Workflow` column surfaces relationship summaries for target Skills; the candidate six-field evidence remains in the [Matching Register](./SKILL_MATCHING_REGISTER_EN.md).

The review only records navigation and follow-up actions: `EXISTING` / `MATCH` create no duplicate directory, `MERGE` enters mode/rule/subflow evaluation, and `ENHANCE` enters an existing-Skill enhancement review. Every outcome remains `REVIEWED_WITH_LIMITATION`; it does not replace project semantic review, runtime evaluation, or human approval.

Reproduce with `python3 scripts/generate_skill_governance_matrix.py --check`, then run `python3 scripts/check_docs_bilingual.py --repo-root .`.

## Sources and evidence

The Registry is the single source of truth for candidate decisions. Compare names and purposes in the README and prompt at the [pinned prompt baseline](https://github.com/naodeng/awesome-qa-prompt/tree/554178fe9b93d851ec01388597ceb7996d22bd1c). Read required inputs, execution instructions and analysis methods for inputs, outputs and decision logic. Check the workflow role against the delivery stage. Keep upstream trees, variants and cross-repository relative paths out of installed packages.

## Project constraints

The four constraints below come from `naodeng/dsh-qa@6d650cae72be8fc582bc4f47d6ba48e3fc28157d`. The register links each decision to the target Skill and bilingual cases.

- `requirement-change-impact-analysis` covers panel migration, iframe and API boundaries.
- `workload-modeling` covers one active run per project, two globally, 20 previews and queue states.
- `capacity-planning` checks reserved slots and `QUALITY_RUN_CAPACITY_EXCEEDED`.
- `quality-risk-identification` covers lifecycle, isolation and capacity risks.

The historical 32/32 pass preceded stricter assertions. The first stricter replay reached `720s` and returned `ERROR`. Behavior remains `INSUFFICIENT_EVIDENCE` and semantic equivalence remains `UNASSESSED`.
