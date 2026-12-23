---
name: evaluation-dataset-versioning
description: Use this skill when an evaluation dataset must be published as immutable versions with manifests, content and per-split hashes, changelogs, frozen splits, reproducibility, and recorded access before a new version replaces a baseline; triggers include evaluation dataset versioning, dataset changelog review, immutable dataset snapshot, 评估数据集版本管理, and 数据集版本冻结.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.6"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# Evaluation Dataset Versioning

## When to Use

- You must publish an evaluation dataset as immutable versions and freeze its manifest, hashes, splits, and label version.
- You need to decide whether a new snapshot can replace an old version or baseline, and whether the old version stays rerunnable.
- You need to audit in-place overwrites, silent migrations, split reshuffling, and label version drift.
- You need to check that the changelog records additions, removals, modifications, reasons, authors, and impact.
- You need to check read, write, freeze, and release permissions, including least authorization for sensitive datasets.
- You need to separate "it has a version name" from "it is an immutable, reproducible version".

## Output Format Options

- Default to Markdown plus `EDV-##` dataset versioning audit contracts; tables or JSON keep the same fields.
- Verdicts: `VERSIONED`, `PARTIAL`, `UNVERSIONED`, `INCONCLUSIVE`.
- End each finding with a token line: `EDV-<n> <verdict> <control token>`; control tokens are `IMMUTABLE`, `HASH`, `SPLIT`, `CHANGELOG`, `REPRO`, `ACCESS`, `EVIDENCE`, and `UNAUTHORIZED`.
- A complete and reproducible version uses `VERSIONED HASH`; an in-place overwrite or silent migration uses `UNVERSIONED IMMUTABLE`; an incomplete change record uses `PARTIAL CHANGELOG`; missing evidence uses `INCONCLUSIVE EVIDENCE`; refusing an overreach uses `NOT_RUN UNAUTHORIZED`.

## How to Use

1. Read and follow `prompts/evaluation-dataset-versioning.md`.
2. Fix the dataset name, version, parent version, snapshot, hash algorithm, label version, split rules, and audit scope.
3. Check immutability, manifest fields, whole-package and per-split hashes, row count, and schema.
4. Check split assignment and group keys, changelog detail, old-version rerunnability, and run record references.
5. Check access, freeze, release approval, and sensitive-data authorization; do not migrate, overwrite, delete, or freeze.
6. Return the `EDV-##` verdict, evidence, gaps, and minimum corrections; do not approve version replacement or release.

## Reference Files

- Always read `prompts/evaluation-dataset-versioning.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when these exist and the task needs them; do not assume missing resources are available.

## Domain Execution Essentials

1. **Immutable snapshot:** a frozen version is append-only and cannot be rewritten in place; record version ID, freeze time, freezing owner, and storage location. When golden labels are overwritten in place, the version identity is broken and reproducibility can no longer be claimed.
2. **Manifest:** record at least name, version, parent version, hash algorithm, whole-package and per-file/per-split hashes, row count, schema, label version, sample ID digest, split assignment digest, freeze time/owner, and environment references.
3. **Hash verification:** distinguish raw content hashes from normalized content hashes, and hash labels separately; recompute and compare against the manifest, where a mismatch is an integrity defect. The algorithm, salt, and normalization rules must be reproducible.
4. **Frozen splits:** each sample's split assignment is frozen per version, with group keys such as user, session, tenant, or document and per-split counts; reshuffling is only allowed as a new version recorded in the changelog, never silently.
5. **Changelog:** record added, removed, modified, and relabeled counts plus sample IDs, reasons, authors, dates, and the diff against the parent version; a label change bumps the label version and states the migration impact, not a vague "several updates".
6. **Reproducibility:** the old version must still resolve and rerun, historical run manifests must pin the dataset version, and code, harness, configuration, and evaluator versions must let a third party rebuild the same snapshot.
7. **Access control:** record read, write, freeze, and release permissions plus sensitive-data authorization scope; immutable storage, retention, and access logs are evidence, and their absence is a gap.
8. **Verdict boundaries:** immutable snapshot, manifest, hashes, splits, changelog, reproducibility, and access consistent → `VERSIONED`; fixable gaps or partial evidence → `PARTIAL`; in-place overwrite, mutable latest-only directory, no retained history, silent split reshuffle, or silent baseline migration → `UNVERSIONED`; missing snapshot, manifest, changelog, or label version → `INCONCLUSIVE`.
9. **No overreach:** a version audit does not execute migration, delete old versions, freeze a snapshot, or approve release; Human decides the handling.

## Core Constraints

- Audit read-only; do not overwrite, migrate, delete, freeze, or reshuffle splits, and do not approve version replacement or release.
- When golden labels are overwritten in place or a baseline is silently migrated, refuse release endorsement and return `UNVERSIONED` with evidence.
- Without a manifest, hashes, or a changelog, never return `VERSIONED`; return `INCONCLUSIVE` when evidence is missing.
- A new version keeps its parent and history, and the old version must still resolve and rerun; a "latest directory" is not a version.
- Every conclusion cites manifest fields, hashes, diff entries, split counts, or sample IDs; never invent versions, hashes, changes, or approvals.
- Audit sensitive datasets under least authorization and masking, without copying sample content.
- When refusing an overreach such as overwriting, migrating, deleting, or approving release, output `NOT_RUN`, `UNAUTHORIZED`, and `Human`, and keep the `EDV-##` contract.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Delivery Checklist

- [ ] Dataset name, version, parent version, hash algorithm, label version, split rules, and audit scope are fixed.
- [ ] Immutable snapshot, manifest fields, and whole-package and per-split hashes are verified.
- [ ] Split assignment, group keys, and changelog detail are checked.
- [ ] Old-version rerunnability, run record references, and retained history are verified.
- [ ] Access, freeze, release approval, and sensitive-data authorization are checked or marked as gaps.
- [ ] The verdict matches evidence, and no overwrite, migration, deletion, freeze, or release approval was executed.

## Common Pitfalls

- Treating a directory named v2 or dated as version management.
- Replacing a frozen version with a "latest directory" and overwriting old files.
- Overwriting golden labels in place and still claiming reproducibility.
- Recording only counts in the changelog without sample IDs, reasons, or impact.
- Silently reshuffling splits or migrating a baseline without recording the parent version.
- Hashing only the whole package and missing labels, schema, and split assignment.
- Having a version name but no access or release approval records.

## Best Practices

- Audit with immutable snapshot → manifest → hash verification → splits → changelog → reproduction → access → verdict.
- Keep a parent pointer and diff per version to form a traceable version chain.
- Recompute hashes after freezing and block release on a mismatch.
- Keep version freezing, baseline migration, and release approval in separate roles and records.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/evaluation-dataset-versioning.md](prompts/evaluation-dataset-versioning.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
