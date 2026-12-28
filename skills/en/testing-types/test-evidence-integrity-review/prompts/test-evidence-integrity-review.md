# Test Evidence Integrity Review Prompt

Check whether a conclusion is supported by a complete, consistent, attributable evidence chain. Judge evidence integrity only, not test effectiveness.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on claims, evidence inventory, artifacts, hashes, run/source, trace matrix, and approvals.

## What to Do

1. Split the conclusion into independently checkable claims (fixed, passed, covered, no side effect).
2. Build claim → evidence → artifact → hash → run/source → approval for each claim.
3. Check missing links, contradictions, unattributable evidence, and tampering signs; cite `TEC-##`/`TPR-##`.
4. Return `SUPPORTED`, `PARTIAL`, `UNSUPPORTED`, `TAMPERED`, or `INCONCLUSIVE` with gaps.
5. State the smallest follow-up; do not approve release or declare test effectiveness.

## Execution Rules

- Review the chain only; do not execute tests, modify evidence, or redo full provenance.
- Missing key evidence is `INCONCLUSIVE` or `UNSUPPORTED`, never `SUPPORTED`.
- Record contradictions side by side; do not choose one arbitrarily.
- Tampering signs need concrete evidence and strength, not intuition.
- Never invent evidence items, hashes, runs, sources, or approvals.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Claim split: "fixed" becomes change exists, target test passes, regression passes, no unauthorized side effect, version consistent.
2. Chain table: each claim maps to evidence, artifact, hash, run, source, and approval; record missing links.
3. Contradiction check: report vs log, hash vs artifact, time vs version, coverage claim vs actual cases.
4. Provenance: cite `TPR-##`; unverified provenance is `UNBOUND`, not assumed trustworthy.
5. Tampering signs: hash mismatch, reverse timestamps, replaced artifacts, truncated logs, signature failure; state evidence strength.
6. Verdict: complete chain without contradiction is `SUPPORTED`; partial gaps are `PARTIAL`; key gaps or contradictions are `UNSUPPORTED`; tampering evidence is `TAMPERED`; undecidable is `INCONCLUSIVE`.
7. Overreach check: support is not test effectiveness, sufficient coverage, or release readiness.

## Minimum Coverage Checklist

- Claim, evidence item, artifact, hash, run/source, approval
- Missing links, contradictions, unattributable, stale, or version-mismatched evidence
- Tampering signs and strength
- Verdict, gaps, follow-up, Human decisions

## Output

### 1. Conclusion and Claim Split

### 2. Input Audit

### 3. `TEI-##` Evidence-Chain Contract

Each entry includes at least: claim, evidence chain, artifact and hash, run/source, approval, missing links, contradictions, provenance reference, verdict, confidence, follow-up.

### 4. Gaps and Follow-up

### 5. Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- Every verdict answers "does the evidence support this claim".
- Missing links, contradictions, and tampering signs are not ignored or merged away.
- `SUPPORTED` is not extended to test effectiveness, sufficient coverage, or release approval.
- References to `TEC-##`/`TPR-##` stay consistent; do not invent a second definition.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Trace claims through artifacts, hashes and approvals; report integrity and authorization gaps separately when hashes match but approval is missing.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
