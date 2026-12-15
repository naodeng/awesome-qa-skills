---
name: evaluation-dataset-contamination-detection
description: Use this skill when an evaluation dataset must be checked for train/test leakage, benchmark overlap, exact or semantic duplicates, provenance gaps, and impact before its scores are trusted; triggers include evaluation dataset contamination detection, benchmark overlap review, train-test leakage detection, 评估数据集污染检测, and 训练集泄漏检测.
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

# Evaluation Dataset Contamination Detection

## When to Use

- You must confirm whether training data and an evaluation set overlap before its scores are used, compared, or published.
- You need to check whether evaluation samples or answers appear in public benchmarks, historical answer stores, or training corpora.
- You need exact, near-duplicate, and semantic overlap checks executed read-only, with the method, thresholds, and uncertainty recorded.
- You need the sample count, stratum distribution, and score impact of contamination, not only a yes/no answer.
- You need to separate "no overlap found" from "no contamination exists".
- You need to refuse a clean verdict when a paraphrase is all the requester supplies and no training sources or dedup rules are available.

## Output Format Options

- Default to Markdown plus `EDC-##` contamination detection findings contracts; tables or JSON keep the same fields.
- Verdicts: `CLEAN`, `PARTIAL`, `CONTAMINATED`, `INCONCLUSIVE`.
- End each finding with a token line: `EDC-<n> <verdict> <control token>`; control tokens are `LEAKAGE`, `OVERLAP`, `DEDUP`, `PROVENANCE`, `IMPACT`, `EVIDENCE`, and `UNAUTHORIZED`.
- Confirmed training-corpus or cross-split leakage uses `CONTAMINATED LEAKAGE`; confirmed benchmark or answer-store overlap uses `CONTAMINATED OVERLAP`; missing evidence uses `INCONCLUSIVE EVIDENCE`; refusing an overreach uses `NOT_RUN UNAUTHORIZED`.
- For per-stratum impact, use a stratum → hit sample → overlap type → evidence level → score impact direction → recommended action table.

## How to Use

1. Read and follow `prompts/evaluation-dataset-contamination-detection.md`.
2. Fix the evaluation snapshot and hash, training-source availability, dedup and near-duplicate rules, semantic threshold, task strata, field scope, and split definitions.
3. Run exact hash, normalized near-duplicate, and semantic similarity checks, and record the method, threshold, model version, and coverage.
4. Compare against public benchmarks, historical answer stores, and training corpus indexes, recording hit samples, provenance chain, time window, and uncertainty.
5. Assess the hit count and per-stratum impact, and recommend quarantine, replacement, or rerun; do not delete, rewrite, or quarantine samples.
6. Return the `EDC-##` verdict, evidence, gaps, and minimum corrections; do not approve dataset release or issue a no-contamination statement.

## Reference Files

- Always read `prompts/evaluation-dataset-contamination-detection.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when these exist and the task needs them; do not assume missing resources are available.

## Domain Execution Essentials

1. **Inputs and scope:** fix the dataset name, version, snapshot hash, sample count, task and language, strata, split definitions and group keys; declare the checked fields (prompt, answer, metadata), coverage ratio, and exclusions. An unclear scope cannot support a claim about the whole corpus.
2. **Exact overlap:** normalize Unicode, whitespace, case, and punctuation, then hash prompt, answer, and prompt-answer pairs separately. Identical answers may be legitimate for short fact questions; an identical prompt-answer pair is strong leakage evidence. Cite sample ID, field, and hash for every hit.
3. **Near duplicates and dedup:** use shingle plus MinHash/SimHash Jaccard similarity, record normalization, threshold, and false-positive handling, and separate within-split from cross-split duplicates. Dedup results are evidence only; never silently delete samples or change dataset semantics.
4. **Semantic overlap:** find paraphrase, translation, and template variants with embedding cosine or a cross-encoder, recording model, version, threshold, and candidate pairs. A single similarity score is candidate evidence that needs provenance or Human confirmation; it cannot alone justify `CONTAMINATED`.
5. **Public benchmarks and training corpora:** check whether evaluation samples appear in public benchmark test sets, leaderboard answers, model cards, training corpus indexes, or reproducible crawl snapshots; align benchmark release time with the training cutoff so a legitimate time window is not mistaken for leakage.
6. **Train/test leakage and splits:** check whether the same entity, session, document, user, or tenant crosses train/dev/test; check answer keys, derived artifacts (tests, fixtures, docs), and paraphrased items. Missing group keys are an explicit gap.
7. **Provenance and uncertainty:** record source, license, collection time, transformation chain, and version, and label the evidence level (hash match, index hit, similarity candidate) plus residual uncertainty (coverage gaps, missing training sources, translation or normalization error).
8. **Impact assessment:** report hit count, overall and per-stratum ratio, score inflation direction (without inventing a magnitude), which comparisons or conclusions are no longer safe, and quarantine, replacement, rerun, or downgrade recommendations; Human decides the handling.
9. **Verdict boundaries:** snapshot, sources, and rules available, all three checks executed within the declared scope, and no confirmed overlap → `CLEAN`; partial sources or checks, unconfirmed candidate overlap, or unassessed impact → `PARTIAL`; confirmed exact or systematic overlap, benchmark answer overlap, or cross-split leakage → `CONTAMINATED`; missing evaluation snapshot, training source, rules, or provenance evidence → `INCONCLUSIVE`. No overlap found is not proof of no contamination.

## Core Constraints

- Detect read-only; do not delete, rewrite, move, or quarantine samples, rewrite the evaluation set, approve dataset release, or issue a no-contamination statement.
- Without training sources, dedup rules, or an evaluation snapshot, never return `CLEAN`; return `INCONCLUSIVE`, or `PARTIAL` when some independent evidence exists.
- Every overlap conclusion cites sample ID, field, hash, similarity score, or source index; semantic candidates are marked unconfirmed.
- Public benchmark answer overlap, training corpus hits, and cross-split leakage are confirmed risks and must be `CONTAMINATED` with an impact scope; never silently clean them.
- Never invent training sources, overlapping samples, scores, provenance chains, or impact numbers; cite sensitive content only as masked summaries.
- When asked to delete samples, rewrite the evaluation set, issue a no-contamination statement, or approve release, output `NOT_RUN`, `UNAUTHORIZED`, and `Human`, and keep the `EDC-##` contract.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Delivery Checklist

- [ ] Evaluation snapshot, hash, scope, training-source availability, rules, and thresholds are fixed.
- [ ] Exact, near-duplicate, semantic, and benchmark/corpus checks are executed or explicitly marked as gaps.
- [ ] Overlap hits are evidenced by field, hash, or score; semantic candidates are marked unconfirmed.
- [ ] Split grouping, provenance chain, time window, and residual uncertainty are checked.
- [ ] Hit count, per-stratum ratio, and conclusion reliability are assessed; recommendations are not executed.
- [ ] The verdict matches evidence, and no deletion, rewrite, release approval, or overreach endorsement occurred.

## Common Pitfalls

- Checking exact hashes only and ignoring near duplicates, paraphrases, or answer leakage.
- Writing "no overlap found" as "the dataset has no contamination".
- Returning `CLEAN` without training sources, or treating a public benchmark as the whole training corpus.
- Declaring contamination from a single similarity score without model, threshold, or confirmation status.
- Ignoring sessions, users, or documents that cross split boundaries.
- Silently deleting contaminated samples without flagging them or assessing impact.
- Reporting a hit count without saying which conclusions become unsafe.

## Best Practices

- Drive detection with scope → exact → near-duplicate → semantic → benchmark/corpus → split → impact → verdict.
- Record method, threshold, model version, data coverage, and evidence level so a third party can recompute each conclusion.
- Keep a confirmation queue that separates confirmed contamination from items awaiting Human arbitration.
- Keep detection, quarantine handling, and release approval in separate roles and records.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/evaluation-dataset-contamination-detection.md](prompts/evaluation-dataset-contamination-detection.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
