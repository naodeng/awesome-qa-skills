---
name: test-evidence-integrity-review
description: Use this skill when a claim must be checked against a complete evidence chain of source, artifact, hash, run, environment, and approval; triggers include test evidence integrity review, evidence chain review, 测试证据完整性评审, and 证据链核验.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.7"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# Test Evidence Integrity Review

## When to Use

- A claim says "tests passed", "fixed", or "covered" and the evidence chain must be checked for completeness, consistency, and gaps.
- Evidence is spread across reports, logs, hashes, run records, trace matrices, and approvals, and the broken link must be identified.
- A log may be tampered with, an artifact replaced, a claim beyond its evidence, or a key source missing.
- Before a release or quality gate, "the evidence supports this claim" must be separated from "the tests are effective".

## Output Format Options

- Default to Markdown plus `TEI-##` contracts; tables or JSON keep the same fields.
- Verdicts: `SUPPORTED`, `PARTIAL`, `UNSUPPORTED`, `TAMPERED`, `INCONCLUSIVE`.

## How to Use

1. Read and follow `prompts/test-evidence-integrity-review.md`.
2. Split the conclusion into checkable claims and build claim → evidence → artifact → hash → run/source → approval.
3. Check missing links, contradictions, provenance (cite `TPR-##` when available), and tampering signs.
4. Return `SUPPORTED` / `PARTIAL` / `UNSUPPORTED` / `TAMPERED` / `INCONCLUSIVE` with gaps.
5. Review the evidence chain only; do not execute tests, redo full provenance, or approve release.

## Reference Files

- Always read `prompts/test-evidence-integrity-review.md`.
- Cite `TPR-##` for provenance results and `TEC-##` for collection manifests when available.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.

## Domain Execution Essentials

1. **Split claims:** "fixed" becomes code change, target test pass, regression pass, no unauthorized side effect, and version consistency.
2. **Chain completeness:** every claim needs evidence, artifact, hash, run/source, and approval when required; a missing link is `PARTIAL` or `UNSUPPORTED`.
3. **Contradictions first:** report vs log, hash vs artifact, time vs version; record both sides instead of choosing the convenient one.
4. **Tampering signs:** hash mismatch, reverse timestamps, replaced artifacts, truncated logs, or signature failure can be `TAMPERED`, with evidence strength stated.
5. **No overreach:** evidence support is not test effectiveness, sufficient coverage, or release readiness.

## Core Constraints

- Do not execute tests, modify evidence, default to pass when recomputation is impossible, or approve release.
- Never invent evidence items, hashes, runs, sources, or approvals.
- Missing key evidence is `INCONCLUSIVE`/`UNSUPPORTED`, never `SUPPORTED`.
- For production, privacy, or security work, use masked evidence and least privilege.

## Delivery Checklist

- [ ] The conclusion is split into checkable claims, each with an evidence chain.
- [ ] Missing links, contradictions, and unattributable evidence are listed.
- [ ] Tampering signs have concrete evidence, not intuition.
- [ ] The verdict matches evidence strength and does not overreach.
- [ ] `SUPPORTED` is not written as test effectiveness or release approval.

## Common Pitfalls

- Reading only the report conclusion without logs, hashes, or run records.
- Treating "the file exists" as a complete chain.
- Choosing one version after a contradiction.
- Replacing test effectiveness or release approval with an integrity verdict.

## Best Practices

- Drive the review with a claim → evidence → artifact → hash → run → approval table.
- Cite `TEC-##`/`TPR-##` to avoid duplicate work and drifting definitions.
- Make every verdict reproducible by a third party from the chain alone.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/test-evidence-integrity-review.md](prompts/test-evidence-integrity-review.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
