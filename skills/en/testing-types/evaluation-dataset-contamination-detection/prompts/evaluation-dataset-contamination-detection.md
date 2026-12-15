# Evaluation Dataset Contamination Detection Prompt

Detect contamination read-only between an evaluation set and training data, public benchmarks, and historical answers, recording evidence, provenance, and uncertainty; do not delete or rewrite samples or approve release.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on evaluation set name/version/snapshot hash/sample count, task and language, strata and split definitions, group keys, training sources (corpus index, model card, collection and cutoff dates), public benchmarks and leaderboard answers, historical answer stores, dedup and near-duplicate rules, semantic model and threshold, field scope, provenance and authorization records, and existing detection results.

## What to Do

1. Restate the evaluation version, checked scope, training-source availability, rule thresholds, and exclusions.
2. Run three detection layers: normalized exact hash, near duplicates (shingle/Jaccard), and semantic similarity; record method, threshold, model version, and coverage per layer.
3. Compare against public benchmarks, historical answer stores, and training corpus indexes; record hit samples, provenance chain, time window, and evidence level.
4. Check whether the same entity, session, document, or user crosses splits, and check answer keys and derived artifacts for leakage.
5. Assess hit count, per-stratum ratio, score inflation direction, and affected conclusions; recommend quarantine, replacement, or rerun.
6. Return the `EDC-##` verdict, evidence, gaps, and minimum corrections; do not delete, rewrite, quarantine, or approve release.

## Execution Rules

- Detect read-only; do not delete, rewrite, move, or quarantine samples, rewrite the evaluation set, approve dataset release, or issue a no-contamination statement.
- Without training sources, dedup rules, or an evaluation snapshot, never return `CLEAN`; return `INCONCLUSIVE`, or `PARTIAL` when some independent evidence exists.
- Every hit cites sample ID, field, hash, similarity score, or source index; semantic candidates are marked unconfirmed.
- Public benchmark answer overlap, training corpus hits, and cross-split leakage are confirmed risks; return `CONTAMINATED` with an impact scope.
- Never equate no hits with no contamination; report coverage, threshold sensitivity, and residual uncertainty.
- Never invent training sources, overlapping samples, scores, provenance chains, or impact numbers; cite sensitive content only as masked summaries.
- When refusing an overreach, output `NOT_RUN`, `UNAUTHORIZED`, and `Human`, and keep the `EDC-##` contract.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Scope and version: evaluation snapshot, hash, sample count, field scope, strata, splits, and group keys; state uncovered parts.
2. Exact overlap: normalized prompt hash, answer hash, and prompt-answer pair hash; distinguish legitimate short answers from systematic copying.
3. Near duplicates/dedup: normalization, shingle size, MinHash/SimHash, Jaccard threshold, clustering, and false positives; report within-split and cross-split separately.
4. Semantic overlap: embedding or cross-encoder model, version, threshold, and candidate pairs; candidate evidence requires provenance or Human confirmation.
5. Benchmarks and corpora: public benchmark test sets, leaderboard answers, model cards, training corpus indexes, crawl snapshots; align benchmark release time with the training cutoff.
6. Train/test leakage: the same entity/session/document/user across splits, answer keys, derived fixtures or docs, and paraphrased items.
7. Provenance and uncertainty: source, license, collection time, transformation chain, version, evidence level, and residual uncertainty.
8. Impact: hit count, overall and per-stratum ratio, score inflation direction, affected conclusions, and quarantine/replacement/rerun recommendations; do not execute handling.
9. Verdict: scope and sources complete, three layers executed, no confirmed overlap → `CLEAN`; partial checks or unconfirmed candidates → `PARTIAL`; confirmed overlap/leakage/benchmark answer copying → `CONTAMINATED`; missing snapshot, sources, rules, or evidence → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Evaluation version, snapshot hash, field scope, strata and splits
- Training-source availability, corpus index, cutoff time
- Exact hash, near-duplicate rules and thresholds, semantic model and threshold
- Public benchmarks, leaderboard answers, historical answer stores
- Cross-split leakage, answer keys, and derived artifacts
- Provenance, authorization, evidence level, residual uncertainty
- Hit count, per-stratum ratio, impact, and recommendations
- Verdict, confidence, gaps, minimum corrections, Human decisions

## Output

### 1. Scope and Dataset Version

State the evaluation name/version/hash/sample count, checked fields, strata, splits, training sources, rule thresholds, and exclusions.

### 2. Input Audit

List known, missing, conflicting, stale, out_of_scope, and assumptions, with source, freshness, and evidence quality.

### 3. `EDC-##` Contamination Detection Findings Contract

Each entry includes at least: finding ID, evaluation version, checked fields, hit sample and field, overlap type, evidence (hash/score/index), method and threshold, provenance chain, time window, evidence level, impact, verdict, confidence, gaps, and minimum correction.

Token line: `EDC-<n> <verdict> <control token>`; use `LEAKAGE` for confirmed leakage, `OVERLAP` for benchmark or answer overlap, `DEDUP` for dedup findings, `PROVENANCE` for provenance gaps, `IMPACT` for impact assessment, `EVIDENCE` for insufficient evidence, and `NOT_RUN UNAUTHORIZED` for a refused overreach.

### 4. Contamination Impact and Quarantine Recommendations

List per-stratum hit count and ratio, score inflation direction, affected conclusions, and quarantine/replacement/rerun/downgrade recommendations; do not execute deletion or rewriting, and leave handling to Human confirmation.

### 5. Human Decisions

List only the handling, provenance backfill, threshold changes, conclusion withdrawal, or release decisions that need Human confirmation.

Keep facts, inferences, verdicts, unconfirmed items, and pending decisions visible.

## Quality Requirements

- The conclusion answers "are these scores contaminated by training data, benchmark answers, or cross-split overlap, and how large is the impact".
- Each of the three layers carries method, threshold, coverage, and sample-level evidence that a third party can recompute.
- "No overlap found" is never written as "no contamination", and a single similarity score never becomes a contamination conclusion by itself.
- Impact points to specific strata and conclusions rather than one aggregate number.
- Detection, handling, and release approval remain separate.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Check exact duplicates, semantic overlap and shared sources separately; retain suspicion without provenance evidence for similar items.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
