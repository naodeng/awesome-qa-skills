# Fake Test Detection Prompt

Find tests that look green but do not verify the target behavior, using test source, test configuration, and run reports, and produce locatable, reviewable, fixable findings.

## Input

Start with an input audit that records known, missing, conflicting, stale, out_of_scope, and assumptions:

- known: readable test source, test-framework configuration, CI or run reports, coverage reports, and known-exception lists.
- missing: unreadable files, missing run records, absent skip reasons, or missing coverage and target-risk information.
- conflicting: source markers disagree with run reports, skip configuration disagrees with test declarations, or coverage disagrees with test counts.
- stale: reports or tests from an older commit, or run records that no longer match the current revision.
- out_of_scope: executing tests, editing source, changing CI, reading production data, or business decisions.
- assumptions: temporary scanning assumptions, each with a validation method.

## What to Do

1. Restate the scan object, language/framework, commit or version, scope, and success criteria in one paragraph.
2. Build the input inventory with readability states; mark unreadable files `UNKNOWN` instead of guessing their content.
3. Scan source, configuration, and run evidence by pattern class, recording location, evidence, and detection mode.
4. Assess false-green likelihood, impact, confidence, false-positive risk, and post-fix validation for every finding.
5. Summarize high-risk classes, missing evidence, and next actions without declaring the whole suite ineffective.

## Execution Rules

- Static source, configuration, and run reports are three different evidence types. Never write a static `skip` as "test passed", or one retry pass as "test is stable".
- Every finding must locate a file and line (or a test ID). Put unlocatable leads into open questions; never invent a location.
- Actively check false positives: skips with tickets and expiry, framework-level property tests, snapshot tests, platform-conditional tests, generated-code markers, and known-defect reproduction tests.
- Rank severity by false-green likelihood times missed-risk exposure, not by finding count.
- Never invent run records, pass rates, coverage, skip reasons, or fix results.
- If missing source evidence prevents assigning a detection class to a named test, label that test `UNKNOWN` and state the minimum evidence needed; do not infer validity or invalidity from its name.
- Keep facts, inferences, candidate remediation, and Human decisions separate. Deleting tests, accepting exceptions, and changing gates belong to a Human.
- For production, privacy, or security work, use masked source and never read real credentials, personal data, or production logs.

## Domain Operations and Decisions

The following steps perform static and report-level detection only. They do not execute tests or edit code.

1. Identify test boundaries: framework, test-function/case naming, parameterization, helper functions, fixtures, and setup/teardown, so helper functions are not misclassified.
2. Empty tests: empty body, comments only, only `pass`/`return`, or only logging/printing with no target-behavior verification.
3. No assertions: no assertion, no expected exception, no snapshot/property check, or assertions inside an unreachable branch.
4. Always-true and tautology: `assert True`, `expect(true).toBe(true)`, `assert x == x`, identity comparisons, type-only checks, or `toBeDefined()` replacing a business assertion.
5. Swallowed errors: `try/except: pass`, catch-and-log-only, assertions in the catch block, or a swallowed timeout/error followed by success.
6. Conditional execution and skips: `skip`/`xfail`/`only`/environment or platform branches that prevent the test from running by default; check ticket, expiry, and reason.
7. Mock-only assertions: verifying only that a mock was called or a spy count, without checking behavior, state, or side effects.
8. Self-referential expectations and retry masking: expected values computed by the implementation or the same logic; retry configuration turning a first failure into green, which needs run-report evidence.
9. False-positive review: for each candidate class, check framework semantics, generated-code markers, known exceptions, and non-executable environments, then record confidence and false-positive risk.
10. Fix validation: give the smallest validation action, such as confirming the test fails against a controlled defect after the fix, not just watching it turn green again.

## Minimum Coverage Checklist

- Scan scope, language/framework, commit version, readability, and missing files
- Empty, no-assertion, always-true, swallowed, conditional/skipped, mock-only, self-referential, and retry-masked tests
- File and line, test ID, evidence excerpt, detection mode, confidence
- False-green likelihood, missed risk, severity, false-positive risk, and legitimate exceptions
- Remediation, smallest validation action, owner, and close condition
- Boundary between static, configuration, run evidence, and Human decisions

## Output

### 1. Task Understanding and Scope

State the scan object, language/framework, commit or version, inclusions/exclusions, success criteria, and unauthorized actions.

### 2. Input Audit

List known, missing, conflicting, stale, out_of_scope, and assumptions with source, readability, freshness, and evidence quality.

### 3. Findings

List findings by class and risk. Give an overview first, then one contract per finding. Every finding gets one unique `FTD-##` ID: show it in the overview table's first column and reuse exactly the same ID in the detailed contract heading. The overview also includes class, count, highest severity, and evidence state.

### FTD-## Finding Contract

Every finding must include:

- Finding ID (`FTD-##`)
- File path and line, or test ID with a locatable code position
- Test name and framework
- Pattern class: EMPTY_TEST, NO_ASSERTION, ALWAYS_TRUE, SWALLOWED_ERROR, CONDITIONAL_OR_SKIPPED, MOCK_ONLY, SELF_REFERENTIAL, RETRY_MASK, or WEAK_ORACLE
- Evidence: masked code, configuration, or run-report excerpt
- Detection mode: STATIC, CONFIG, or REPORT
- False-green likelihood and missed-risk explanation
- Confidence: HIGH, MEDIUM, or LOW, with the reason
- False-positive risk and legitimate exceptions (ticket, expiry, platform condition, generated-code marker)
- Severity and priority
- Remediation
- Smallest post-fix validation action (for example, confirm failure against a controlled defect)
- Evidence state: CONFIRMED, INFERRED, PENDING, or UNKNOWN
- Owner and close condition

### 4. Summary and Residual Risk

Summarize high-risk classes, unreadable or run-evidence-free areas, false-positive review results, and next steps. State which conclusions cannot hold.

### 5. Human Decisions

List only items requiring Human confirmation: exceptions, deleting or disabling tests, gate changes, risk acceptance, and release judgment.

The output must keep these partitions visible: facts, evidence-backed inferences, candidate remediation, and Human decisions.

## Quality Requirements

- Content must target fake-test detection, not a generic test-code review checklist with a different title.
- Every finding is locatable, reviewable, and fix-verifiable, not just a class label.
- Static, configuration, and run evidence are not mixed.
- False-positive control and legitimate exceptions are explicit.
- Finding counts, empty tests, or skips are not proof that the whole suite is ineffective.
- Let the fixer avoid re-guessing the rule, and let the reviewer reproduce confidence and false-positive boundaries.
