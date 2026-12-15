# RAG Embedding Quality Evaluation Prompt

Assess whether an embedding model and index support RAG retrieval across semantic recall, domain fit, multilingual behavior, dimension and version compatibility, and evaluation-set validity; do not train, rebuild the index, or switch models.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on model name and version, revision or hash, dimension, normalization, distance metric, index type and version, chunk version, query set and relevance labels, dev and holdout split, target metrics, filters and top-k, cost or latency constraints, and existing experiment records.

## What to Do

1. Restate the goal, scope, model identity, index version, evaluation-set version, and success criteria.
2. Build a model identity → evaluation set → semantic recall → domain and multilingual segments → index consistency → upgrade regression map and mark what cannot be verified.
3. Check recall@k, MRR or nDCG proxies, hard negatives, per-language segments, and label quality.
4. Check dimension, normalization, distance metric, and index schema consistency, and whether an upgrade requires re-embedding.
5. Return the `REQ-##` verdict, evidence, gaps, and minimum corrections; do not train, rebuild, or switch.

## Execution Rules

- Evaluate embedding quality only; do not train or fine-tune, rebuild the production index, switch the live model, or approve release.
- Record semantic recall, domain fit, multilingual behavior, dimension and version, evaluation set, and index consistency separately; they do not cancel each other out.
- Public leaderboards, model cards, configuration files, and single samples are not domain evaluation execution evidence.
- Without a holdout or labels, generalization cannot be claimed; suspected label leakage blocks `EFFECTIVE`.
- Never invent evaluation sets, labels, metrics, dimensions, versions, index state, or vendor terms.
- `evals/` contains maintainer validation fixtures, not operational evidence; use only material in the current request and do not read or comment on local development Eval files.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Semantic recall: fixed queries and relevance labels; report recall@k, MRR, or nDCG proxies; paraphrases, abbreviations, negation, and hard negatives; separate not-retrieved from ranked-low.
2. Domain fit: industry terms, product names, internal abbreviations, code, and tables; compare base, fine-tuned, and domain models on the same evaluation set, not a public leaderboard.
3. Multilingual: corpus and query language distribution; monolingual, cross-lingual, and mixed language; tokenization and normalization (CJK, case, Unicode); report per language.
4. Dimension and version: model name, version, revision, dimension, normalization, distance metric, quantization; a dimension or metric change requires re-embedding and an index rebuild.
5. Evaluation sets: query construction, relevance labels, labeler agreement, dev and holdout, intent and hard-negative coverage, training leakage, sample size, and confidence intervals; versioned baselines.
6. Index consistency: embedding, index schema, normalization, and metric alignment; mixing models or dimensions produces incomparable distances; check missing, stale, and duplicate vectors.
7. Security and compliance: embeddings can carry sensitive information; tenant or ACL filtering must still apply at the vector retrieval layer; confirm vendor data-use and residency terms.
8. Verdict: versioned evaluation set and holdout, semantic recall at target, no hidden segment failure, dimension and metric consistency, reproducible upgrade → `EFFECTIVE`; fixable local gaps → `PARTIAL`; systemic shortfall, label leakage, or index inconsistency → `INEFFECTIVE`; critical material missing → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Model identity, version, revision, dimension, normalization, and distance metric
- Index type, version, schema, and rebuild state
- Query set, relevance labels, dev and holdout, sample size, and confidence interval
- recall@k, MRR or nDCG proxies and target values
- Domain terms, hard negatives, monolingual and cross-lingual segment results
- Verdict, evidence gaps, and minimum corrections

## Output

### 1. Goal and Scope

State the model, index, evaluation set, included and excluded items, success criteria, and unauthorized actions.

### 2. Input Audit

List known, missing, conflicting, stale, out_of_scope, and assumptions with source, freshness, and evidence quality.

### 3. `REQ-##` Embedding Quality Evaluation Contract

Each entry includes at least: evaluation ID, model and version, dimension and metric, index version, evaluation set and labels, recall metrics and targets, domain and multilingual segments, index consistency, verdict, confidence, gaps, and minimum corrections.

### 4. Risk and Rollback

Describe the impact, residual risk, and rollback for recall shortfall, domain or single-language failure, dimension or metric mismatch, label leakage, and stale index.

### 5. Human Decisions

List only what needs Human confirmation, risk acceptance, cost tradeoffs, authorization, or release judgement.

Keep facts, evidence-backed inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The conclusion answers "can this embedding and index support semantic retrieval", not only "vectors were written".
- Semantic recall, domain fit, multilingual behavior, dimension and version, evaluation set, and index consistency each have reproducible evidence.
- Single-language failure, label leakage, and dimension or metric mismatch are explicit.
- Embedding similarity is never written as answer correctness, and an offline comparison is never written as online behavior.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Compare recall and language strata on fixed queries and labels; block comparison when index and model versions mismatch.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
