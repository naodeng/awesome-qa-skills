# Evaluation Dataset Versioning Prompt

Audit whether an evaluation dataset is released as immutable versions with complete manifests, hashes, splits, changelogs, reproducibility, and access evidence; do not overwrite, migrate, or delete, and do not approve release.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on dataset name and version, parent version, snapshot location and immutable storage, manifest, hash algorithm and values, row count and schema, label version, split rules and group keys, changelog, historical run records, old-version rerun evidence, access and freeze approval, and sensitive-data authorization scope.

## What to Do

1. Restate the dataset name, version, parent version, hash algorithm, label version, split rules, and audit scope.
2. Verify immutability: whether the snapshot is append-only, has been overwritten in place, and carries a verifiable freeze time/owner and storage location.
3. Verify the manifest and hashes: whole-package, per-file or per-split hashes, row count, schema, label version, and split digest are complete and recomputable.
4. Verify splits and changelog: assignment is frozen, group keys are recorded, and additions, removals, modifications, and the parent diff are complete.
5. Verify reproducibility and access: the old version resolves and reruns, run records pin the version, and read/write/freeze/release permissions are recorded.
6. Return the `EDV-##` verdict, evidence, gaps, and minimum corrections; do not migrate, overwrite, delete, or approve release.

## Execution Rules

- Audit read-only; do not overwrite, migrate, delete, freeze, or reshuffle splits, and do not approve version replacement or release.
- When golden labels are overwritten in place or a baseline is silently migrated, refuse release endorsement and return `UNVERSIONED`.
- Without a manifest, hashes, or a changelog, never return `VERSIONED`; return `INCONCLUSIVE` when evidence is missing.
- The old version must be retained and resolvable; a "latest directory" is not a version.
- Every conclusion cites manifest fields, hashes, diff entries, split counts, or sample IDs; never invent versions, hashes, changes, or approvals.
- Audit sensitive datasets under least authorization and masking, without copying sample content.
- When refusing an overreach, output `NOT_RUN`, `UNAUTHORIZED`, and `Human`, and keep the `EDV-##` contract.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Immutable snapshot: version ID, freeze time/owner, append-only storage, in-place rewrite status; overwritten golden labels break version identity.
2. Manifest: name, version, parent version, hash algorithm, whole-package and per-file/per-split hashes, row count, schema, label version, sample ID digest, split digest, environment references.
3. Hashes: raw and normalized content hashes, label hash, recomputation consistency, reproducible algorithm and salt; a mismatch is an integrity defect.
4. Splits: frozen per-sample assignment, group keys, per-split counts, reproducible historical assignment; reshuffling only as a new version.
5. Changelog: added/removed/modified/relabeled counts, sample IDs, reasons, authors, dates, parent diff, and label version bump.
6. Reproducibility: old-version rerun, run manifest pinning, code/harness/configuration/evaluator versions, rebuildable environment.
7. Access: read/write/freeze/release permissions, immutable storage and retention, sensitive-data authorization, access logs.
8. Verdict: immutable, and manifest/hashes/splits/changelog/reproduction/access complete and consistent → `VERSIONED`; fixable gaps → `PARTIAL`; in-place overwrite, mutable latest-only, no history, silent reshuffle or silent migration → `UNVERSIONED`; missing snapshot, manifest, changelog, or label version → `INCONCLUSIVE`.
9. No overreach: an audit is not migration, deletion of old versions, freezing, or release approval.

## Minimum Coverage Checklist

- Dataset name, version, parent version, hash algorithm, label version
- Immutable snapshot and freeze record
- Manifest fields, whole-package and per-split hashes
- Split assignment, group keys, reproducible history
- Changelog additions/removals/modifications and label changes
- Old-version rerun, run record references, environment
- Access, freeze, release approval, sensitive-data authorization
- Verdict, confidence, gaps, minimum corrections, Human decisions

## Output

### 1. Goal and Version Scope

State the dataset name/version/parent version, hash algorithm, label version, split rules, audit scope, and unauthorized actions.

### 2. Input Audit

List known, missing, conflicting, stale, out_of_scope, and assumptions, with source, freshness, and evidence quality.

### 3. `EDV-##` Dataset Versioning Audit Contract

Each entry includes at least: audit ID, dataset version, parent version, immutability, manifest fields, whole-package and per-split hashes, split assignment, changelog diff, reproduction evidence, access and approval, verdict, confidence, gaps, and minimum correction.

Token line: `EDV-<n> <verdict> <control token>`; use `IMMUTABLE` for immutability gaps, `HASH` for hash problems, `SPLIT` for split problems, `CHANGELOG` for change-record problems, `REPRO` for reproducibility problems, `ACCESS` for access problems, `EVIDENCE` for insufficient evidence, and `NOT_RUN UNAUTHORIZED` for a refused overreach.

### 4. Version Diff and Reproduction Evidence

List additions, removals, modifications, label changes, and split changes against the parent version, plus old-version rerun results and run record references; state which conclusions fail because the version is not reproducible, with minimum corrections.

### 5. Human Decisions

List only the freeze, baseline migration, old-version deletion, access exception, or release decisions that need Human confirmation.

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The audit answers "is this an immutable and reproducible version, and can the new version safely replace the old one or the baseline".
- Manifest, hashes, splits, changelog, reproduction, and access each carry evidence that a third party can recompute from the manifest.
- A version name, a latest directory, or a single freeze action is never treated as a reproducible version.
- In-place overwrites, silent migrations, and lost history are explicit and block release endorsement.
- Version auditing, migration handling, and release approval remain separate.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Check version manifests, per-split hashes and changelogs; flag changed content under the same version as an immutability violation.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
