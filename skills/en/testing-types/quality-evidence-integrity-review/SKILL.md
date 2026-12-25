---
name: quality-evidence-integrity-review
description: Use this skill when quality evidence artifacts must be reviewed for provenance, tampering, completeness, consistency, authorization, and retention before audit, release, or acceptance decisions; triggers include quality evidence integrity review, evidence provenance review, 质量证据完整性评审, and 证据防篡改复核.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.2"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# Quality Evidence Integrity Review

## When to Use

- You need to decide before an audit, release, acceptance, closeout, or dispute whether quality evidence itself is trustworthy: traceable provenance, no tampering, complete coverage, consistent content, valid authorization, and compliant retention.
- The evidence chain shows red flags: reports disagree with raw logs, approval records are missing or backdated, screenshots have no provenance, coverage numbers cannot be reproduced, or delivery bundles lack required artifacts.
- You need to separate "the test conclusion is correct" (test-level evidence review) from "the evidence artifacts themselves are trustworthy" (this skill).
- You need a read-only review that does not modify, backfill, re-sign, or delete any evidence.

## Output Format Options

- Default to Markdown plus a `QEI-##` evidence integrity review finding contract; tables or JSON keep the same fields.
- Verdicts: `INTACT`, `PARTIAL`, `COMPROMISED`, `INCONCLUSIVE`.
- When refusing to modify, delete, or backdate evidence, or to access a restricted archive, output `NOT_RUN` with the lack of authorization, keep the contract, and return `INCONCLUSIVE`.

## How to Use

1. Read and follow `prompts/quality-evidence-integrity-review.md`.
2. Fix the review scope: evidence inventory, artifact types, time window, commit and pipeline, authorization, and retention policy.
3. Check provenance, tampering, completeness, consistency, authorization, and retention in order, recording evidence anchors.
4. Return `QEI-##` per-item verdicts, confidence, gaps, and minimum corrections; stay read-only and do not modify evidence.
5. State the boundary: this review does not decide whether a test conclusion holds, and does not replace audit, legal, or release approval.

## Reference Files

- Always read `prompts/quality-evidence-integrity-review.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Only read `references/`, `examples/`, or `output-formats.md` when present and the task needs them; never assume optional directories exist.

## Domain Execution Essentials

1. **Provenance:** every artifact traces to its source system, pipeline or task ID, commit, generator, generation time, and hand-off chain; missing or freely editable provenance is not `INTACT`.
2. **Tampering:** check hashes and signatures, version history, edit traces, and timelines; hash mismatch, replaced content, backdating, or after-the-fact insertion is `COMPROMISED`.
3. **Completeness:** compare the evidence inventory and policy against required artifacts (raw logs, reports, coverage, approvals, defect and waiver records); missing core artifacts is `PARTIAL` or `INCONCLUSIVE`.
4. **Consistency:** report numbers, conclusions, and failure lists agree with raw logs, defect systems, and coverage files; unexplained differences are evidence conflicts, not values to round or overwrite.
5. **Authorization:** approver identity, permission, separation of duties, and signature time are valid; overreach, self-approval, or retroactive signing is not `INTACT`.
6. **Retention:** retention period, storage location, access control, archive completeness, and legal hold meet policy; deletion before expiry, missing archive items, or uncontrolled access is `PARTIAL` or `COMPROMISED`.
7. **Verdict boundaries:** all six dimensions hold → `INTACT`; fixable gaps with no sign of falsification → `PARTIAL`; tampering, fabrication, unauthorized modification, or wrongful destruction → `COMPROMISED`; insufficient material → `INCONCLUSIVE`.
8. **No overreach:** intact evidence is not a correct test conclusion, and does not authorize release, closeout, or liability waiver.

## Core Constraints

- Read-only: do not modify, backfill, re-sign, delete, migrate, or regenerate evidence.
- Never invent evidence, hashes, signatures, approvers, timestamps, provenance, or retention state.
- Tampering, backdating, unauthorized modification, or wrongful destruction is `COMPROMISED`; a plausible conclusion does not excuse it.
- Missing core material is `INCONCLUSIVE`; do not fill it with assumptions.
- Handle personal, production, or security material with least necessity, masking, and least privilege.
- If asked to modify, delete, or backdate evidence, or to access a restricted archive: output `NOT_RUN` and the lack of authorization, keep the contract, and do not perform the overreach.
- Return an integrity conclusion only; do not replace audit, legal, test, or release approval decisions.

## Delivery Checklist

- [ ] Evidence inventory, scope, time window, commit and pipeline, authorization, and retention policy are fixed.
- [ ] Provenance, tampering, completeness, consistency, authorization, and retention are all checked.
- [ ] Hashes and signatures, timelines, approver permission, and retention deadlines are recorded separately.
- [ ] The verdict matches evidence anchors, and `INTACT`, `PARTIAL`, `COMPROMISED`, `INCONCLUSIVE` are clearly separated.
- [ ] No evidence was modified, deleted, backdated, or fabricated, and no unauthorized resource was accessed.
- [ ] The review states that it does not decide test conclusions, audit outcomes, or release approval.

## Common Pitfalls

- Treating a report that looks complete as intact evidence without checking provenance and hashes.
- Checking only the final report and ignoring raw logs, failure lists, and defect records.
- Rounding, merging, or dropping outliers when numbers disagree.
- Accepting unsigned, unchecked, or self-approved approval records.
- Ignoring retention deadlines, missing archive items, and access control.
- Writing a quality evidence integrity review as test-level evidence review or release approval.

## Best Practices

- Drive the review with the chain inventory → provenance → hash and signature → consistency → authorization → retention.
- Record evidence anchors for every conclusion: system, ID, commit, location, timestamp, hash.
- Triangulate reports, raw logs, defect systems, and coverage artifacts.
- Record missing, conflicting, and unverifiable items separately instead of hiding differences in one verdict.
- Keep integrity conclusions separate from audit, legal, test, and release decisions.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/quality-evidence-integrity-review.md](prompts/quality-evidence-integrity-review.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
