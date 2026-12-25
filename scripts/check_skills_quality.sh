#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$REPO_ROOT"

python3 "$REPO_ROOT/scripts/check_python_version.py"
report_dir="$(mktemp -d "${TMPDIR:-/tmp}/qa-skills-quality.XXXXXXXX")"
# 失败时保留重定向输出和报告，便于定位错误。
cleanup_quality_reports() {
  result_code=$?
  if [[ "$result_code" -eq 0 ]]; then
    rm -rf -- "$report_dir"
  else
    echo "Quality checks failed. Diagnostics retained at $report_dir" >&2
  fi
}
trap cleanup_quality_reports EXIT

echo "[1/11] Validate project directories"
python3 scripts/organize_project_dirs.py --check >"$report_dir/skills-organize-check.out"
cat "$report_dir/skills-organize-check.out"

python3 scripts/generate_skill_inventory.py --check

echo "[2/11] Validate agents metadata"
python3 scripts/validate_agents_metadata.py --report "$report_dir/skills-metadata-check.md" >"$report_dir/skills-metadata-check.out"
cat "$report_dir/skills-metadata-check.out"

echo "[2b/11] Validate Agent Skills CLI compatibility"
python3 scripts/check_skills_cli_compatibility.py --skills-root skills --fail-on-findings --report-md "$report_dir/skills-cli-compatibility-check.md" >"$report_dir/skills-cli-compatibility-check.out"
cat "$report_dir/skills-cli-compatibility-check.out"

echo "[3/11] Check generated governance inventory"
python3 scripts/generate_skill_governance_inventory.py --check

echo "[3b/11] Validate Workflow, Evidence, and Run State contracts"
python3 scripts/validate_workflow_contracts.py --repo-root . --report "$report_dir/workflow-contract-check.json"

echo "[3a/11] Validate Skill Composition manifest and generated views"
python3 scripts/validate_skill_composition.py --repo-root .
python3 scripts/generate_skill_composition_views.py --repo-root . --check

echo "[4/11] Check generated governance matrix"
python3 scripts/generate_skill_governance_matrix.py --check
echo "[4a/11] Check v3.9-RC candidate reconciliation"
python3 scripts/reconcile_v39_candidates.py --check
echo "[4b/11] Check v1.4 governance closeout views"
python3 scripts/generate_v14_closeout.py --check
echo "[4c/11] Check generated Project #4 Skill-card closeout views"
python3 scripts/generate_project_4_skill_card_closeout.py --check

echo "[5/11] Validate skills independence"
python3 scripts/validate_skills_independence.py --skills-root skills --fail-on-findings --report-md "$report_dir/skills-independence-check.md" >"$report_dir/skills-independence-check.out"
cat "$report_dir/skills-independence-check.out"

echo "[6/11] Validate all skills integrity"
python3 scripts/validate_skills_integrity.py --fail-on-findings --report-md "$report_dir/skills-integrity-check.md" >"$report_dir/skills-integrity-check.out"
cat "$report_dir/skills-integrity-check.out"

echo "[7/11] Check external snapshot hygiene"
python3 scripts/check_external_snapshots.py --skills-root skills --max-per-skill 5 >"$report_dir/skills-external-check.out"
cat "$report_dir/skills-external-check.out"

echo "[8/11] Validate skill-up eval YAML"
bash scripts/validate_skill_evals.sh >"$report_dir/skills-eval-validate.out"
cat "$report_dir/skills-eval-validate.out"

echo "[8b/11] Validate Skill Evaluation Quality Loop contract"
python3 scripts/validate_skill_evaluation_contract.py --repo-root .

echo "[9/11] Validate bilingual documentation and Skill catalog"
python3 scripts/check_docs_bilingual.py --repo-root .

echo "[10/11] Validate local Skill eval rule catalog"
python3 scripts/validate_skill_eval_rules.py
python3 scripts/check_skill_quality_profile.py validate-all
python3 -m unittest discover -s scripts/tests -v

if command -v skill-up >/dev/null 2>&1; then
  echo "Skills quality checks passed."
else
  echo "PARTIAL: eval YAML validation SKIPPED (skill-up unavailable)."
fi
