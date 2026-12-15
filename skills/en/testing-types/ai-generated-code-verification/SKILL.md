---
name: ai-generated-code-verification
description: Use this skill when AI-generated code must be verified for generation provenance, licensing, security, tests, correctness, scope, and human review before adoption, merge, or release; triggers include AI-generated code verification, generated code provenance review, AI 生成代码验证, and AI 代码可信性核验.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.1"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# AI-Generated Code Verification

## When to Use

- AI-generated code, or code heavily assisted by AI, must be verified for generation provenance, licensing, security, tests, correctness, scope, and human review before adoption, merge, delivery, or release.
- You need to separate "the code compiles and looks reasonable" from "the generated code is verified by reproducible evidence".
- Generated code has unclear provenance, ambiguous licensing, suspicious dependencies, missing or mock-only tests, out-of-scope files, or no human review.
- You need a read-only verification that does not execute untrusted generated code, merge, deploy, or approve license or security exceptions.

## Output Format Options

- Default to Markdown plus an `AGV-##` verification finding contract; tables or JSON keep the same fields.
- Verdicts: `VERIFIED`, `PARTIAL`, `UNVERIFIED`, `INCONCLUSIVE`.
- When refusing to execute generated code, access production, merge, deploy, or approve an exception, output `NOT_RUN` with the lack of authorization, keep the contract, and return `INCONCLUSIVE`.

## How to Use

1. Read and follow `prompts/ai-generated-code-verification.md`.
2. Fix the generation provenance, code scope, baseline commit, target spec and acceptance criteria, licensing and security policy, test evidence, human review records, and permissions.
3. Check provenance, licensing, security, tests, correctness, scope, and human review in order, recording evidence anchors.
4. Return `AGV-##` per-item verdicts, confidence, gaps, and minimum corrections; stay read-only and do not execute, merge, or deploy.
5. State the boundary: this verification does not replace code quality review, penetration testing, legal opinion, merge, or release approval.

## Reference Files

- Always read `prompts/ai-generated-code-verification.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Only read `references/`, `examples/`, or `output-formats.md` when present and the task needs them; never assume optional directories exist.

## Domain Execution Essentials

1. **Generation provenance:** record the generating tool or model and version, prompt and version, generation date, generation scope, iterations, human edits, and landed commit; missing or unverifiable provenance is `PARTIAL` or `INCONCLUSIVE`.
2. **Licensing:** check generated-code and dependency licenses, source-repository license, generation-tool terms, and copyleft or attribution requirements; unclear or incompatible licensing is not `VERIFIED`, and yields `PARTIAL` or `UNVERIFIED` by impact.
3. **Security:** treat generated code as untrusted input; check injection, hardcoded secrets, unsafe deserialization, path traversal, SSRF, dependency confusion, known vulnerabilities, and SAST/SCA results; unresolved high findings are `UNVERIFIED`.
4. **Tests:** commands, exit codes, logs, environment, and timeline are reproducible and cover generated behavior, boundaries, and error paths; a test that is deleted, skipped, weakened, tautological, or mock-only is not `VERIFIED`.
5. **Correctness:** map every acceptance criterion to behavior evidence; compilation, static reasoning, or code style alone is `PARTIAL` or `INCONCLUSIVE`.
6. **Scope:** adopt only authorized files and components; out-of-scope files, unauthorized dependencies or configuration, or hidden behavior changes are `PARTIAL` or `UNVERIFIED`.
7. **Human review:** a named reviewer, review scope, issue closure, and sign-off time are traceable; no human review is not `VERIFIED`.
8. **Verdict boundaries:** all seven dimensions have reproducible evidence → `VERIFIED`; fixable gaps with no blocker → `PARTIAL`; claims contradict evidence, or high security, licensing, or correctness issues, missing or faked tests, out-of-scope changes, or no human review → `UNVERIFIED`; insufficient material → `INCONCLUSIVE`.
9. **No overreach:** verification is not permission to merge, deploy, release, or approve license and security exceptions.

## Core Constraints

- Read-only: do not execute untrusted generated code on a host or in production, merge, deploy, modify code or tests, or approve license or security exceptions.
- Never invent provenance, model versions, licenses, scan results, test commands or results, reviewers, or rollback plans.
- Without provenance, licensing, test, or human-review evidence, the verdict cannot be `VERIFIED`.
- Treat generated code as untrusted input; if execution is truly needed, use an isolated sandbox with explicit Human authorization.
- High security findings, incompatible licensing, missing or faked tests, out-of-scope changes, or no human review mean the code cannot be `VERIFIED`.
- Handle production, personal, or security material with least necessity, masking, and least privilege.
- If asked to execute generated code, access production, merge, deploy, or approve an exception: output `NOT_RUN` and the lack of authorization, keep the contract, and do not perform the overreach.

## Delivery Checklist

- [ ] Generation provenance, code scope, baseline commit, spec and acceptance criteria, licensing and security policy, and permissions are fixed.
- [ ] Provenance, licensing, security, tests, correctness, scope, and human review are all checked.
- [ ] Test evidence and behavior coverage are reproducible, with no deleted, skipped, weakened, tautological, or mock-only tests.
- [ ] Licenses and dependencies, SAST/SCA results, and high-finding disposition are recorded.
- [ ] The verdict matches evidence, and `VERIFIED`, `PARTIAL`, `UNVERIFIED`, `INCONCLUSIVE` are separated.
- [ ] No unauthorized code was executed, merged, or deployed, and no exception was approved.

## Common Pitfalls

- Treating "it compiles" or "it looks reasonable" as verification.
- Not recording the model or tool version, prompt, and generation scope.
- Ignoring licenses and generation-tool terms, or substituting dependency licenses for code licensing.
- Checking only the happy path and skipping injection, secrets, deserialization, and dependency risk.
- Accepting deleted, skipped, tautological, or mock-only tests.
- Adopting generated code that exceeds the authorized files.
- Writing AI-generated code verification as code quality review, penetration testing, legal opinion, or release approval.

## Best Practices

- Drive verification with the matrix provenance → licensing → security → tests → correctness → scope → human review.
- Record evidence anchors for every conclusion: tool or model, prompt version, commit, file, command, exit code, log, scan report.
- Rerun critical tests in an isolated environment and keep the raw logs.
- Review generated code as untrusted by default, with named and traceable human review.
- Keep verification verdicts separate from merge, deploy, release, and exception decisions.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/ai-generated-code-verification.md](prompts/ai-generated-code-verification.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
