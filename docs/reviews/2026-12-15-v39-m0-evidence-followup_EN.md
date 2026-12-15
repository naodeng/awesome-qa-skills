<div align="right"><a href="./2026-12-15-v39-m0-evidence-followup.md">🇨🇳 中文</a> | <strong>🇬🇧 English</strong></div>

# v3.9-RC M0 evidence follow-up

## M0-03 historical requirement trace

The v3.9-RC review package contains candidate IDs and source priorities in `historical-v2/MASTER_CANDIDATE_REGISTER.md` and `TRACEABILITY.md`. The existing [341-candidate reconciliation](../governance/data/v39-candidate-reconciliation.json) retains these counts. `SPECIALIZED_DESIGNS_001_059.md` explicitly describes its inputs, methods, negative cases and boundaries as newly proposed designs. They cannot establish the original wording or approval status of unavailable historical atomic requirements.

**Status OPEN, scope clarified.** The user designated the v3.9-RC review package as the requirements baseline. Trace its candidate IDs, source priorities, specialized designs and grouped review tasks to current decisions, acceptance criteria and evidence. The existing 341-candidate reconciliation retains source references and six-dimensional matching. Designs and grouped tasks have different levels of detail. Mark unmapped acceptance or evidence fields as unknown. Earlier clauses absent from the package are a provenance limitation. No additional user files are required, and missing wording must not be invented.

## M0-05 synthetic runner spike

The package’s `workflow-v3.7/BENCHMARK_FIXTURES.md` and `fixtures.json` specify development examples and expectations for BM-01 and BM-03. The [local fixtures](../../evals/benchmarks/v39-m0/fixtures.json) make them concrete. The [reference runner](../../scripts/run_v39_m0_spike.py) checks whether an assertion distinguishes correct and mutated values, and whether record state can be checked independently of an agent’s claim. All four controls matched expectations. The [reference result](../governance/data/v39-m0-spike-result.json) includes file hashes. Missing evidence is INCONCLUSIVE and a missing required gate is BLOCKED.

Codex also evaluated the English Skills in read-only mode, once per synthetic input. BM-01 identified the always-true assertion and found no confirmed fake test in the positive control. BM-03 marked the empty state FAILED. Its first positive example was PARTIAL because creation provenance was missing. A new input with run-linked before/after state and an authorized action log returned SUCCESS. All outputs are retained. The case interpretations are Codex review judgments without independent human sign-off. See [inputs, hashes and assessments](../governance/data/v39-m0-codex-spike.json).

**Status SPIKE_COMPLETE.** The findings cover these development examples only. Chinese packages, population detection rates, stability and production behavior remain unverified. The reference runner and Codex judgments are separate evidence. One negative and one positive control per benchmark cannot estimate population performance.

### Holdout plan

An independent reviewer should design cases with different amounts, assertion forms, record states and authorization traces. Fix expectations, provenance, strata and versions before freezing inputs and hashes. Developers must not use the holdout for tuning. Report negative detections per executed negative, false alarms per executed positive, and unexecuted counts separately for each benchmark. Independent labels and sample size remain unconfirmed. The holdout has not run.

### Reproduction

```bash
python3 scripts/run_v39_m0_spike.py
python3 scripts/render_v39_m0_codex_input.py BM-03-P01-r2
python3 -m unittest scripts.tests.test_v39_m0_spike
```

The second command only renders the input. To rerun Codex, pipe it to `codex exec --ephemeral -s read-only -m gpt-6-luna -c 'model_reasoning_effort="max"' -` and save and independently review the new output.
