<div align="right"><a href="./EVIDENCE_LIFECYCLE.md">🇨🇳 中文</a> | <strong>🇬🇧 English</strong></div>

# Evidence Lifecycle

Bind evidence to a package hash, scope, language, run configuration and source-file hashes. Retain raw runs, reports, failures and interruptions. Summaries and review records do not replace source facts.

## When to revalidate

- When Skill content or Evals change, behavior conclusions for the old package do not automatically apply to the new package.
- When the model, host or run configuration changes, reassess compatibility and behavior evidence scope.
- When an oracle or Judge rubric changes, identify affected conclusions and review the necessary cases.
- Static conclusions unaffected by a change may be inherited when linked to their old source, with unchanged areas and revalidation scope explained.

## How to inherit evidence

Create a new review record for the new package. In `inheritance`, include the old package hash, old source, changed areas, rationale and revalidation scope. Keep the old record unchanged. The validator checks package identity and source hashes. The reviewer decides whether inheritance is justified.

## How to report states

Use NOT_RUN, BLOCKED, UNASSESSED or INSUFFICIENT_EVIDENCE when evidence is missing. Retain stale or incomparable results as historical records. They cannot support a PASS claim for the current package. A hash proves that a file has not changed. It does not prove that the content is correct.

See the [model's evidence boundaries](../SKILL_QUALITY_EVALUATION_MODEL_EN.md#6-evidence-levels) and the [Quality Profile guide](./CLAIM_EVIDENCE_MAPPING_EN.md).
