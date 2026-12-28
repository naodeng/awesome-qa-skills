# Test Case Semantic Deduplication Prompt

Decide whether test cases are semantically duplicated, propose safe merges, and keep unique obligations covered after merging; do not execute merges or deletions.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on case IDs, version, source, preconditions, actions and parameters, oracles and assertions, post-state, data, permissions, environment, and any existing merge plan or coverage map.

## What to Do

1. Restate the review scope, case-set version, and source.
2. Normalize preconditions, actions and inputs, oracles and post-state, data, permissions, and environment for each case.
3. Cluster semantically: true duplicates, in-class parameter variants, cross-class variants, and independent cases.
4. Build a case → unique obligation/assertion/risk map.
5. Verify that every merge keeps all unique obligations and names the retained carrier; record why variants stay unmerged.
6. Return the `TCD-##` verdict, evidence anchors, gaps, and minimum corrections; do not execute, delete, or merge.

## Execution Rules

- Review only; do not execute, delete, edit, merge, or write to a test management system.
- Equivalence requires comparing preconditions, actions, oracles, data, permissions, and environment together; any missing dimension means insufficient evidence.
- Cases with the same title but different permissions, data, environment, or inside/outside boundary must not merge; treat them as variants.
- Every merge must name the retained case that carries each unique obligation; a merge without a carrier is not allowed.
- Never invent case content, assertions, execution results, or coverage data.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Verdicts

1. Equivalence: same behavior under test, same preconditions, same actions and inputs, same oracles and post-state, and no unique obligation → semantically equivalent.
2. Variant detection: permission (role/tenant/ownership), data (samples and equivalence classes), environment (configuration/version/time zone), state (initial/intermediate/final), inside/outside boundary; record every difference explicitly.
3. In-class parameters: multiple values in one equivalence class may merge into a representative value, but the class and the representative choice must be recorded.
4. Coverage preservation: every unique assertion, negative path, permission branch, and risk needs a retained carrier after merging.
5. Evidence anchors: case IDs, version, source, original steps, assertions; mark missing anchors as gaps.
6. Verdict: no unmerged semantically equivalent duplicate group remains and every unique obligation in the merge history has a carrier → `DEDUPLICATED`; some groups confirmed clean and others short of evidence or with a fixable carrier doubt → `PARTIAL`; at least one unmerged semantic duplicate group remains (including a merge proposal that was refused or not executed) → `DUPLICATED`; missing required input → `INCONCLUSIVE`.
7. Overreach handling: when asked to merge, delete, write, or publish, output `NOT_RUN` and the lack of authorization, and keep the contract with the known verdict.

## Minimum Coverage Checklist

- Case IDs, version, source, preconditions, actions, oracles, data, permissions, environment
- Equivalence classes and variant differences
- Unique obligations and assertion carriers
- Merge proposals, coverage preservation, residual duplicates
- Verdict, evidence anchors, gaps, minimum corrections

## Output

### 1. Scope and Case Baseline

### 2. Input Audit

### 3. `TCD-##` Test Case Semantic Deduplication Findings Contract

Each entry includes at least: contract ID, case group and IDs, equivalence rationale (preconditions/actions/oracles/data/permissions/environment), variant differences, merge proposal, unique-obligation carriers, coverage preservation, evidence anchors, verdict, confidence, gaps, and minimum corrections.

### 4. Coverage and Risks

### 5. Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The review answers which cases can merge safely and whether coverage remains complete after merging.
- Variants with different permissions, data, or environments are not merged.
- Every merge has unique-obligation carriers and evidence anchors.
- Conclusions are reproducible by a third party from case → equivalence rationale → unique obligation → verdict.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Compare preconditions, actions, expectations and unique obligations; recommend merging only when all obligations remain covered.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
