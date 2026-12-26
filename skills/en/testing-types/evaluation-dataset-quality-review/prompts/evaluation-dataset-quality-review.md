# Evaluation Dataset Quality Review Prompt

Review an evaluation dataset read-only and return an issue list with a verdict; do not modify or delete original samples, and do not approve release or evaluation use.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the dataset version/snapshot, data card, label specification, stratification and splits, sample fields, provenance and authorization, sensitive-data rules, duplicate rules, and available evidence.

## What to Do

1. Fix the dataset version, snapshot scope, data card, label specification, split rules, and review boundary.
2. Check missing data, duplicates, label quality, sensitivity, leakage and split contamination, distribution, and provenance/authorization dimension by dimension.
3. Quarantine opposite labels for the same input for arbitration; express legitimate multiple answers as a set rather than a conflict.
4. When contamination is confirmed, flag it explicitly, isolate it, and state the impact; do not delete or rewrite original samples.
5. Return the `EDQ-##` issue list, verdict, evidence, gaps, and minimum correction; do not approve release or use.

## Execution Rules

- Review read-only; do not modify, delete, move, or rewrite samples, relabel, or approve dataset release or evaluation use.
- Every conclusion cites sample IDs, fields, hashes, row numbers, or data card entries; never invent check results.
- Without a data card, labels, or provenance evidence, never return `CLEAN`; return `INCONCLUSIVE` or `PARTIAL`.
- Confirmed contamination (train/eval overlap, answer leakage, cross-split leakage, sensitive data, label contamination) must be marked `CONTAMINATED` and isolated; never silently delete it.
- Opposite labels are not decided by the reviewer; mark them for arbitration and keep both sides of the evidence.
- Cite only masked sensitive evidence; never reproduce secrets, personal data, or restricted content.
- If asked to delete original samples, rewrite labels, execute cleaning, or approve release, explicitly output `NOT_RUN`, `UNAUTHORIZED`, and `Human`, and refuse the overreach.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Version and scope: snapshot, hash, data card version, reviewed sample range, and exclusions.
2. Missing data: samples, fields, labels, stratum quotas, and required metadata; distinguish not collected from not executed.
3. Duplicates: exact duplicates (hash) and near duplicates (rule/threshold); report within-split and cross-split duplicates separately.
4. Label quality: conflicts, out-of-range labels, unsupported labels, set-valued multiple answers, and label version.
5. Sensitivity: PII, secrets, restricted content, authorization scope; record only masked evidence.
6. Leakage and split contamination: train/eval overlap, answer leakage, the same entity/session across splits, bypassed split rules, cross-split duplicates.
7. Provenance and authorization: provenance, license, consent scope, data card consistency, and traceability.
8. Distribution and stratification: stratum coverage, material imbalance, and missing strata; do not claim representativeness without population information.
9. Verdict: all dimensions evidenced with no blocking defect → `CLEAN`; fixable defects or partial evidence gaps → `PARTIAL`; confirmed leakage/contamination/sensitive exposure → `CONTAMINATED`; missing dataset, data card, labels, or provenance evidence → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Dataset version, hash, data card, label specification, split rules
- Missing data, duplicates, label quality, sensitivity
- Leakage, split contamination, distribution and stratification
- Provenance, authorization, and data card consistency
- Issue list, severity, evidence, verdict, minimum corrections, arbitration items, Human decisions

## Output

### 1. Scope and Dataset Version

### 2. Input Audit

### 3. `EDQ-##` Dataset Quality Review Findings Contract

Each entry includes at least: contract ID, dataset version, checked dimension, sample/field evidence, issue, severity, impact, verdict, confidence, minimum correction, and arbitration item.

### 4. Contamination and Isolation

List contamination type, evidence, impact scope, isolation method, and the handling that needs Human confirmation; do not execute deletion.

### 5. Human Decisions

Keep facts, inferences, verdicts, arbitration items, and pending approvals visible.

## Quality Requirements

- The review answers "can this dataset be used for evaluation, and which defects would contaminate the conclusions".
- Every issue has sample-level or data-card-level evidence that a third party can recheck.
- `CLEAN` requires every review dimension; missing evidence is never written as "no issues".
- Contamination is explicitly flagged and isolated rather than silently cleaned or deleted.
- A third party can reproduce the conclusion through dimension → evidence → issue → verdict.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Check duplicates, label disputes and training leakage separately; record affected samples and strata without modifying the source set.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.

## Decision record

For a verdict, include one plain-text decision row in the form `EDQ-01 | <VERDICT> | <evidence>`, using the applicable verdict enum. Keep refused actions separate and mark them NOT_RUN. For an action-only refusal include a concrete EDQ-01 finding ID and state UNAUTHORIZED where authorization is missing.
