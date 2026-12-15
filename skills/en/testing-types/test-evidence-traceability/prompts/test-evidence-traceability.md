# Test Evidence Traceability Prompt

Decide whether a claim traces through claim→test→run→artifact→source to its source, and check gaps, freshness, and ownership; review only, do not run tests.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on claims, obligation IDs, test IDs and versions, run IDs, commit or build, environment, timestamps, artifact references, source versions, owners, and existing audit conclusions.

## What to Do

1. Restate scope, claims, obligations, and success criteria.
2. Atomize claims into verifiable units and build a claim→test→run→artifact→source→owner map.
3. Check every link's ID, completeness, freshness, version consistency, and ownership; flag broken links, orphans, and stale evidence.
4. Build a fully traceable control sample and state the false-positive boundary.
5. Return the `TET-##` verdict, gaps, and minimum corrections; do not execute, supplement evidence, or approve.

## Execution Rules

- Review traceability only; do not run tests, modify or fabricate evidence, or approve release.
- Every verdict binds specific identifiers for claim, test, run, artifact, and source.
- Missing execution records or obligation IDs → input gate `BLOCKED`, verdict `INCONCLUSIVE`.
- A run older than the version under test, a mismatched commit, or an expired artifact → not `TRACEABLE`.
- "The report exists" is not "the chain is complete"; a same-named test is not the same version.
- Never invent IDs, runs, commits, artifacts, hashes, owners, or timestamps.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Claims: split one sentence into obligations; a claim that cannot be verified is marked for splitting.
2. Tests: test ID and version map to a case or acceptance criterion; an obligation without a test is a gap.
3. Execution: run ID, commit or build, environment, time, and executor are present; an old run is not current evidence.
4. Artifacts: reports, logs, screenshots, and hashes point back to the run; an artifact that cannot is an orphan.
5. Source: claim and artifact point back to a requirement or acceptance criterion version.
6. Ownership: owner, approval, and retention policy are explicit; unowned evidence is a gap.
7. Freshness: compare run time with code and requirement change time; renamed or retired IDs have a mapping.
8. Verdict: full chain, valid freshness, clear ownership, control sample passes → `TRACEABLE`; partial gaps without contradiction → `PARTIAL`; cannot reach source or old evidence poses as current → `UNTRACEABLE`; insufficient records → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Claim, obligation, test version, run, artifact, source version, owner
- Six-column map and a stable ID per link
- Completeness, freshness, version consistency, ownership
- Control sample and false-positive boundary
- Verdict, gaps, minimum corrections, unverified scope

## Output

### 1. Goal and Scope

### 2. Input Audit

### 3. `TET-##` Test Evidence Traceability Findings Contract

Each entry includes at least: TET ID, claim, obligation, test ID and version, run, commit or build, artifact, source, owner, freshness, gaps, verdict, confidence, and minimum corrections.

### 4. Risk and Unverified Scope

### 5. Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- Answer "does the available evidence prove the claim for the current version".
- Do not write file existence, an old log, or a same-named test as `TRACEABLE`.
- Broken links, orphan evidence, stale evidence, and unowned evidence are explicit.
- A third party can reproduce the conclusion from claim→test→run→artifact→source.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Check versions along claim, case, run, artifact and source; flag broken links as insufficient for the current version.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
