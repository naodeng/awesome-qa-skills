---
name: contract-drift-analysis
description: Use this skill when producer and consumer contracts must be checked for schema, field, version, and semantic drift, covering breaking-change detection, compatibility classification, migration, evidence, and false-positive control; triggers include contract drift analysis, API schema compatibility review, 契约漂移分析, and 生产者消费者契约比对.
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

# Contract Drift Analysis

## When to Use

- You need to decide whether a producer-consumer contract has drifted in fields, types, required flags, enums, semantics, defaults, or versions.
- You need to separate breaking changes from compatible extensions and avoid flagging an added optional field as drift.
- You need to design contract detection, release gates, migration plans, deprecation windows, consumer notices, and rollback.
- You need to review whether existing contract tests cover multiple consumers, old versions, and implicit cross-service contracts.

## Output Format Options

- Default to Markdown plus `CDA-##` contract drift finding contracts; tables or JSON keep the same fields.
- Verdicts: `ALIGNED`, `PARTIAL`, `DRIFTED`, `INCONCLUSIVE`.
- Use `NOT_RUN` when refusing requests to edit contracts, change production, release, or approve forced upgrades; never fabricate a verdict.

## How to Use

1. Read and follow `prompts/contract-drift-analysis.md`.
2. Fix the contract versions, producer changes, consumer dependency list, compatibility rules, environment, and available samples.
3. Compare fields, types, required flags, enums, defaults, semantics, ordering, and versions item by item.
4. Return the `CDA-##` verdict, evidence, unverified scope, and minimum corrections; do not edit contracts, release, or approve migration.
5. Analyze drift or design detection only; a passing detection is not release approval or completed migration.

## Reference Files

- Always read `prompts/contract-drift-analysis.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when they exist and the task needs them; do not assume missing resources are available.

## Domain Execution Essentials

1. **Both sides aligned:** compare producer output and consumer reads field by field; cover implicit contracts in HTTP/JSON, gRPC, events/messages, databases, files, and shared libraries.
2. **Change classification:** field removal, type change, required-field tightening, enum narrowing, and semantic/unit/default changes are breaking; an added optional field is a compatible extension but still needs both-side confirmation.
3. **Version and rollback:** version identity, multi-version coexistence, consumer upgrade order, old consumers reading new data, and rollback capability must be verified.
4. **Detection:** schema registry compatibility checks, consumer-driven contracts, contract tests, sample replay, and static diff; record tool, version, run ID, and control samples.
5. **Migration:** dual write/read, compatibility layer, deprecation window, consumer notice, deadline, and rollback; a migration plan is not a completed migration.
6. **Evidence:** contract versions, consumer dependency list, diff, detection run records, control samples, and unverified scope are all required.
7. **False-positive control:** a compatible extension is never `DRIFTED`; an unconfirmed consumer is never counted as aligned.
8. **No overreach:** do not edit contracts, change production, release, or approve migration or removal of old versions.

## Core Constraints

- Analyze or design detection only; do not edit contracts or production, release, or approve migration or old-version removal.
- Breaking changes must be identified; compatible extensions must not be false-flagged.
- Missing contract versions, consumer dependencies, or detection evidence forbids `ALIGNED`; cap at `PARTIAL` or `INCONCLUSIVE`.
- Static diff proves structural difference only; a compatibility conclusion needs reproducible detection or both-side samples.
- Never invent fields, consumers, versions, detection results, or migration state.
- For production, privacy, or security work, analyze under least privilege, read-only access, and masking.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Delivery Checklist

- [ ] Contract versions, producer changes, consumer dependencies, and compatibility rules are fixed.
- [ ] Fields, types, required flags, enums, defaults, semantics, and versions are compared item by item.
- [ ] Breaking changes are identified and compatible extensions are confirmed not false-flagged.
- [ ] Detection, migration, deprecation window, notices, rollback, and evidence are defined.
- [ ] Unverified scope is explicit, the verdict matches evidence, and a migration plan is not written as completed.

## Common Pitfalls

- Checking only HTTP status codes, not response fields and business semantics.
- Flagging an added optional field as drift.
- Looking at one consumer and ignoring other consumers and old versions.
- Treating a written migration plan as a solved drift.
- Returning `ALIGNED` without versions and consumer dependencies.

## Best Practices

- Drive the analysis with a field → producer version → consumer version → compatibility → detection evidence → verdict matrix.
- For breaking changes, require consumer notice, a deprecation window, migration verification, and a rollback plan.
- Keep diff, both-side samples, and detection run records as reproducible evidence.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/contract-drift-analysis.md](prompts/contract-drift-analysis.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
