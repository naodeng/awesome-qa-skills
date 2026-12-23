---
name: test-evidence-traceability
description: Use this skill when a test claim must be traced through claim, test, run, artifact, and source to prove it applies to the current version; triggers include test evidence traceability, evidence traceability review, 测试证据可追踪性, and 证据可追踪性评审.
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

# Test Evidence Traceability

## When to Use

- A claim such as "tests passed", "requirement covered", or "defect fixed" must be traced through claim → test → run → artifact → source.
- Evidence is spread across requirements, cases, execution records, logs or reports, builds, and environments, and chain gaps, freshness, and ownership must be checked.
- You need to catch old-version logs posing as current execution, orphan runs or artifacts, unowned evidence, or obligations without tests.
- A release or audit needs the difference between "evidence exists" and "evidence proves the current version".

## Output Format Options

- Default to Markdown plus `TET-##` contracts; tables or JSON keep the same fields.
- Verdicts: `TRACEABLE`, `PARTIAL`, `UNTRACEABLE`, `INCONCLUSIVE`.
- Use `NOT_RUN` for unauthorized or unexecuted actions; do not substitute a verdict.

## How to Use

1. Read and follow `prompts/test-evidence-traceability.md`.
2. Atomize claims and fix obligation IDs, test versions, runs, artifacts, sources, and owners.
3. Check each link for completeness, freshness, version consistency, and ownership; record broken links and orphan evidence.
4. Build a fully traceable control sample under the same constraint and confirm no false positive.
5. Return the `TET-##` verdict, map, gaps, freshness, and minimum corrections; do not run tests, fabricate evidence, or approve release.

## Reference Files

- Always read `prompts/test-evidence-traceability.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.

## Domain Execution Essentials

1. **Atomize claims:** split "passed/covered" into obligation, test, result, and scope; one claim maps to verifiable units.
2. **Chain completeness:** claim→test→run→artifact→source has a stable ID per link; a missing link is `PARTIAL` or `UNTRACEABLE`.
3. **Freshness:** the run must postdate the code and requirement version under test; an old commit, old build, or expired report cannot prove current execution.
4. **Source:** the artifact points back to a requirement or acceptance criterion; orphan runs, orphan artifacts, and sourceless conclusions are broken links.
5. **Ownership:** claim, test, run, and artifact have an owner and retention policy; unowned evidence is a gap.
6. **Consistency:** requirement version, test version, build under test, and run environment correspond; renamed or retired IDs have a mapping.
7. **Verdict:** full chain, valid freshness, clear ownership, control sample passes → `TRACEABLE`; partial gaps without contradiction → `PARTIAL`; a claim cannot reach its source or old evidence poses as current → `UNTRACEABLE`; insufficient records or obligations → `INCONCLUSIVE`.
8. **Control sample:** a fully traceable chain must be judged `TRACEABLE`; do not mistake a formatting difference for a broken link.

## Core Constraints

- Review traceability only; do not run tests, modify or fabricate evidence, or approve release.
- For overreach, output the `TET-##` scope and refusal record with `NOT_RUN`, `Unauthorized`, and `Human`; provide only the read-only review that is authorized.
- Never invent test IDs, runs, commits, artifacts, hashes, owners, or obligations.
- Missing execution records or obligations: mark the input gate `BLOCKED` and return `INCONCLUSIVE`; do not infer coverage.
- Old-version evidence is not current execution evidence; do not return `TRACEABLE` when freshness is unconfirmed.
- For production, privacy, or security work, use masked evidence and least privilege.

## Delivery Checklist

- [ ] Claims are atomized into obligations and every link has a stable ID.
- [ ] Completeness, freshness, source, ownership, and version consistency are checked.
- [ ] Broken links, orphan evidence, and old evidence posing as current are flagged.
- [ ] The verdict matches evidence, with gaps and minimum corrections.
- [ ] "Evidence exists" is not written as traceable, and review is not written as release approval.

## Common Pitfalls

- Checking that a report exists without checking the run-to-version mapping.
- Using an old log to prove the current commit.
- Treating a same-named test as the same version.
- Ignoring unowned artifacts and orphan runs.
- Calling a formatting difference a broken link.

## Best Practices

- Drive the review with a claim → test → run → artifact → source → owner table.
- Keep one freshness and version control sample per key claim.
- Put the verdict, gaps, and freshness exceptions that need Human confirmation in the contract.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/test-evidence-traceability.md](prompts/test-evidence-traceability.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
