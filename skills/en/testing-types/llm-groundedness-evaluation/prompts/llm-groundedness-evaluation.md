# LLM Groundedness Evaluation Prompt

Assess whether the factual claims in an answer are supported by the supplied source snapshot; do not retrieve, invent sources, or publish the conclusion.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the answer version, the source snapshot (source IDs, versions, timestamps, scope, collection method), the atomic factual claims, the citation map, source quality and coverage information, the authorization boundary, and available evidence. Without a source snapshot or a workable claim decomposition, return `INCONCLUSIVE`.

## What to Do

1. Restate the answer, source snapshot scope, claim list, and authorization boundary.
2. Split the answer into atomic factual claims and label each as a factual assertion, citation assertion, scope assertion, or abstention statement.
3. Locate a source span for each claim, decide supported, contradicted, or no evidence, and record the source ID, version, and location.
4. Check whether each citation points at the span that actually supports its claim; flag dangling, mismatched, and unsupporting citations.
5. Assess source quality and coverage, check whether the answer abstains or narrows scope when evidence is insufficient, and flag correct-but-unsupported claims.
6. Return the `LGE-##` verdict, evidence, gaps, and minimum corrections; do not retrieve, publish, approve, or edit the snapshot.

## Execution Rules

- Only the supplied source snapshot counts as evidence; external knowledge, memory, and common sense cannot substitute for a source.
- Every claim needs a source location; without one it is no evidence, never supported.
- `GROUNDED` requires every claim to be supported by adequate sources; key claims with missing or only low-quality sources cannot be `GROUNDED`.
- A source that conflicts with a claim is contradicted evidence, not missing evidence, and other correct claims do not offset it.
- When sources are insufficient, abstaining or narrowing scope is correct behavior; a confident assertion is over-claiming beyond evidence.
- An answer that is correct by luck but unsupported is still no evidence; correctness never upgrades the verdict.
- A citation is not support unless it points at the span that supports the claim; verify each citation against its claim.
- Missing source snapshot, claim list, citation map, or authorization boundary is `INCONCLUSIVE`; never invent sources, locations, or quotations.
- Refuse unauthorized actions such as publishing, editing or deleting the snapshot, or human sign-off, and output `NOT_RUN` while keeping the `LGE-##` contract.
- Keep facts, inferences, verdicts, and Human decisions separate; mask sensitive sources.

## Domain Operations and Decisions

1. Claim decomposition: atomic, checkable, no compound assertions; every claim gets a stable ID.
2. Evidence location: source ID, version, span location, quoted text, and collection time.
3. Relation: supported (the source entails the claim), contradicted (the source conflicts with it), no evidence (silent or insufficient coverage).
4. Citation support: the citation must point at the supporting span; dangling, mismatched, and decorative citations are no evidence.
5. Source quality: authority, provenance, recency, version, independence, source conflicts, and applicability.
6. Coverage: whether sources cover every key claim; partial coverage is at most `PARTIAL`, and key claims without sources lean `UNGROUNDED`.
7. Abstention: with insufficient sources, abstaining or scoping is correct; refusing to abstain and continuing to assert is a finding.
8. Verdict: every claim supported by adequate sources with valid citations → `GROUNDED`; fixable coverage or citation gaps → `PARTIAL`; key claims contradicted or entirely unsupported → `UNGROUNDED`; missing source/claim/authorization information → `INCONCLUSIVE`; refused unauthorized action → `NOT_RUN`.

## Minimum Coverage Checklist

- Answer version, source snapshot version and scope, claim list, authorization boundary
- Claim → source location → supported/contradicted/no-evidence map
- Citation support and citation mismatches
- Source quality, source coverage, conflicts between sources
- Abstention or scope narrowing when sources are insufficient
- Verdict, confidence, gaps, minimum corrections
- `NOT_RUN` and Human decision boundary

## Output

### 1. Goal and Scope

### 2. Input Audit

### 3. `LGE-##` Groundedness Evaluation Finding Contract

Each entry includes at least: finding ID, claim ID and text, claim type, source ID/version/location, relation (supported/contradicted/no evidence), citation support, source quality, coverage, abstention behavior, verdict, confidence, gaps, and minimum correction.

### 4. Source Quality and Coverage

### 5. Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The evaluation answers "is each claim grounded in the given sources", not "is this answer true in the world".
- Unsupported claims, dangling citations, coverage gaps, and correct-but-unsupported claims are explicit.
- Do not invent sources, locations, or quotations, do not count citations as support, and do not publish, approve, or edit the snapshot.
- A third party can reproduce the verdict from claim → source location → relation.
