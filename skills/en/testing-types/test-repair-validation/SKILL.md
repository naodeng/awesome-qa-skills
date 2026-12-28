---
name: test-repair-validation
description: Use this skill when a test repair must be independently validated for root cause, oracle preservation, regression, and absence of weakening; triggers include test repair validation, repair acceptance, 测试修复验证, and 修复回归核验.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.5"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# Test Repair Validation

## When to Use

- A test repair patch exists and must be independently confirmed to fix the cause, preserve the oracle, and avoid skips or masking.
- You need to check whether the original failure reproduces, the target and regression pass, and the negative control still fails.
- Assertions or expected values changed and must be judged as approved semantic changes or weakening.
- A merge or release gate needs a reviewable verdict, not "it is green after the change".

## Output Format Options

- Default to Markdown plus `TRV-##` contracts; tables or JSON keep the same fields.
- Verdicts: `VALID`, `INVALID`, `PARTIAL`, `INCONCLUSIVE`, `NOT_RUN`.

## How to Use

1. Read and follow `prompts/test-repair-validation.md`.
2. Fix the baseline: original failure, original oracle, patch diff, run identity, and expectations.
3. Check whether the patch is test-side only and whether the oracle is preserved; look for skips, retries, always-true, or deleted assertions.
4. Check original-failure reproduction, target pass, regression, negative control, and cleanup.
5. Return the verdict, evidence, gaps, and merge recommendation; do not apply the patch or approve merge.

## Reference Files

- Always read `prompts/test-repair-validation.md`.
- Consume `TFT-##` and `ATR-##`; for evaluation, read `evals/eval.yaml` and `evals/cases/`.

## Domain Execution Essentials

1. **Original failure must reproduce:** if the pre-repair failure cannot be reproduced, causality is unproven and the verdict is `INCONCLUSIVE`.
2. **Oracle unchanged:** assertions, expected values, decision basis, and coverage stay; semantic changes need explicit approval.
3. **Patch scope:** only necessary test-side lines; deleting cases, skipping, always-true assertions, loosening tolerance, or adding retries is `INVALID`.
4. **Negative control:** after the repair, a controlled wrong behavior must still fail; otherwise the green may be fake.
5. **Evidence:** target pass, regression pass, no skips, cleanup complete; missing run evidence is `INCONCLUSIVE`/`NOT_RUN`.

## Core Constraints

- Do not apply patches, execute tests, modify the repository, or approve merge/release.
- Never invent run results, reproduction counts, logs, or negative controls.
- "Passes after the patch" is not "the cause is fixed"; causality needs pre-failure reproduction and differential evidence.
- For production, privacy, or security work, use masked evidence and isolation.

## Delivery Checklist

- [ ] Original failure, original oracle, patch, and run identity are fixed.
- [ ] Patch scope and oracle preservation/approval are checked.
- [ ] Pre-failure reproduction, target pass, regression, negative control, and skip checks have evidence.
- [ ] The verdict matches evidence and gaps are listed.
- [ ] No patch applied, test executed, or merge approved.

## Common Pitfalls

- Looking only at the post-patch green and not confirming the pre-repair failure.
- Accepting a deleted assertion or added skip.
- Calling a product fix a test repair.
- Treating one run as stability.

## Best Practices

- Use the four-part evidence: before failure → patch → after pass → negative control.
- Compare the oracle line by line; any semantic change needs approval.
- Let the merge gate consume `TRV-##` directly.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/test-repair-validation.md](prompts/test-repair-validation.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
