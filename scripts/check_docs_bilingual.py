#!/usr/bin/env python3
"""Validate bilingual project docs and README Skill classification."""

from __future__ import annotations

import argparse
import re
from pathlib import Path
from urllib.parse import unquote


PROJECT_PAIRS = (
    (
        "docs/integrations/SKILLEVALUATOR_INTEGRATION.md",
        "docs/integrations/SKILLEVALUATOR_INTEGRATION_EN.md",
    ),
    ("docs/governance/SKILL_GOVERNANCE_ROADMAP.md", "docs/governance/SKILL_GOVERNANCE_ROADMAP_EN.md"),
    ("docs/governance/V39_RC_FOLLOWUP_PLAN.md", "docs/governance/V39_RC_FOLLOWUP_PLAN_EN.md"),
    ("docs/reviews/2026-12-19-v22-audit-remediation.md", "docs/reviews/2026-12-19-v22-audit-remediation_EN.md"),
    ("docs/reviews/2026-12-20-v22-business-eval-batches.md", "docs/reviews/2026-12-20-v22-business-eval-batches_EN.md"),
    (
        "docs/integrations/SKILLS_INSTALL_TROUBLESHOOTING.md",
        "docs/integrations/SKILLS_INSTALL_TROUBLESHOOTING_EN.md",
    ),
    (
        "docs/reviews/2026-12-19-skill-distribution-performance-review.md",
        "docs/reviews/2026-12-19-skill-distribution-performance-review_EN.md",
    ),
    ("README.md", "README_EN.md"),
    ("docs/README.md", "docs/README_EN.md"),
    ("skills/zh/README.md", "skills/en/README.md"),
    ("CONTRIBUTING.md", "CONTRIBUTING_EN.md"),
    (
        "docs/contributing/EXTERNAL_SKILL_SUBMISSION.md",
        "docs/contributing/EXTERNAL_SKILL_SUBMISSION_EN.md",
    ),
    ("FAQ.md", "FAQ_EN.md"),
    ("docs/catalog/skills-index.md", "docs/catalog/skills-index_EN.md"),
    ("docs/catalog/skills-graph.md", "docs/catalog/skills-graph_EN.md"),
    ("docs/catalog/skills-composition.md", "docs/catalog/skills-composition_EN.md"),
    (
        "docs/governance/QA_SKILLS_EVOLUTION_ROADMAP.md",
        "docs/governance/QA_SKILLS_EVOLUTION_ROADMAP_EN.md",
    ),
    (
        "docs/governance/DOCUMENTATION_POLICY.md",
        "docs/governance/DOCUMENTATION_POLICY_EN.md",
    ),
    (
        "docs/governance/SKILL_GOVERNANCE_V1.md",
        "docs/governance/SKILL_GOVERNANCE_V1_EN.md",
    ),
    (
        "docs/governance/DEPRECATION_DECISION_CONTRACT.md",
        "docs/governance/DEPRECATION_DECISION_CONTRACT_EN.md",
    ),
    (
        "docs/governance/BILINGUAL_CONSISTENCY_CONTRACT.md",
        "docs/governance/BILINGUAL_CONSISTENCY_CONTRACT_EN.md",
    ),
    (
        "docs/governance/QUALITY_SCORE_EVAL_CONTRACT.md",
        "docs/governance/QUALITY_SCORE_EVAL_CONTRACT_EN.md",
    ),
    (
        "docs/governance/SKILL_EVALUATION_DESIGN.md",
        "docs/governance/SKILL_EVALUATION_DESIGN_EN.md",
    ),
    (
        "docs/governance/SKILL_EVALUATION_CONTRACT.md",
        "docs/governance/SKILL_EVALUATION_CONTRACT_EN.md",
    ),
    (
        "docs/governance/SKILL_EVALUATION_PILOTS.md",
        "docs/governance/SKILL_EVALUATION_PILOTS_EN.md",
    ),
    (
        "docs/skill-quality-engineering/README.md",
        "docs/skill-quality-engineering/README_EN.md",
    ),
    (
        "docs/skill-quality-engineering/SKILL_QUALITY_EVALUATION_MODEL.md",
        "docs/skill-quality-engineering/SKILL_QUALITY_EVALUATION_MODEL_EN.md",
    ),
    (
        "docs/skill-quality-engineering/SKILL_EVAL_CONTRACT.md",
        "docs/skill-quality-engineering/SKILL_EVAL_CONTRACT_EN.md",
    ),
    (
        "docs/skill-quality-engineering/SKILL_QUALITY_PILOT.md",
        "docs/skill-quality-engineering/SKILL_QUALITY_PILOT_EN.md",
    ),
    ("docs/skill-quality-engineering/EVALUATION_DESIGN.md", "docs/skill-quality-engineering/EVALUATION_DESIGN_EN.md"),
    ("docs/skill-quality-engineering/QUICK_START.md", "docs/skill-quality-engineering/QUICK_START_EN.md"),
    ("docs/skill-quality-engineering/guides/README.md", "docs/skill-quality-engineering/guides/README_EN.md"),
    ("docs/skill-quality-engineering/guides/LEVEL_ACCEPTANCE.md", "docs/skill-quality-engineering/guides/LEVEL_ACCEPTANCE_EN.md"),
    ("docs/skill-quality-engineering/guides/RISK_BASED_EVALUATION.md", "docs/skill-quality-engineering/guides/RISK_BASED_EVALUATION_EN.md"),
    ("docs/skill-quality-engineering/guides/CLAIM_EVIDENCE_MAPPING.md", "docs/skill-quality-engineering/guides/CLAIM_EVIDENCE_MAPPING_EN.md"),
    ("docs/skill-quality-engineering/guides/BENCHMARK_DESIGN.md", "docs/skill-quality-engineering/guides/BENCHMARK_DESIGN_EN.md"),
    ("docs/skill-quality-engineering/guides/JUDGE_CALIBRATION.md", "docs/skill-quality-engineering/guides/JUDGE_CALIBRATION_EN.md"),
    ("docs/skill-quality-engineering/guides/EVIDENCE_LIFECYCLE.md", "docs/skill-quality-engineering/guides/EVIDENCE_LIFECYCLE_EN.md"),
    ("docs/skill-quality-engineering/guides/SKILL_UP_MAPPING.md", "docs/skill-quality-engineering/guides/SKILL_UP_MAPPING_EN.md"),
    ("docs/skill-quality-engineering/examples/analytical-skill.md", "docs/skill-quality-engineering/examples/analytical-skill_EN.md"),
    ("docs/skill-quality-engineering/examples/executable-skill.md", "docs/skill-quality-engineering/examples/executable-skill_EN.md"),
    ("docs/skill-quality-engineering/examples/router-skill.md", "docs/skill-quality-engineering/examples/router-skill_EN.md"),
    ("docs/skill-quality-engineering/templates/BENCHMARK_PLAN_TEMPLATE_ZH.md", "docs/skill-quality-engineering/templates/BENCHMARK_PLAN_TEMPLATE.md"),
    ("docs/skill-quality-engineering/templates/JUDGE_CALIBRATION_TEMPLATE_ZH.md", "docs/skill-quality-engineering/templates/JUDGE_CALIBRATION_TEMPLATE.md"),
    ("docs/skill-quality-engineering/templates/PILOT_DECISION_TEMPLATE_ZH.md", "docs/skill-quality-engineering/templates/PILOT_DECISION_TEMPLATE.md"),
    ("docs/skill-quality-engineering/WORKED_EXAMPLE.md", "docs/skill-quality-engineering/WORKED_EXAMPLE_EN.md"),
    ("docs/skill-quality-engineering/CURRENT_EVIDENCE_REVIEW.md", "docs/skill-quality-engineering/CURRENT_EVIDENCE_REVIEW_EN.md"),
    ("docs/skill-quality-engineering/PRACTICE_GUIDE.md", "docs/skill-quality-engineering/PRACTICE_GUIDE_EN.md"),
    ("docs/skill-quality-engineering/templates/SKILL_BEHAVIOR_CONTRACT_TEMPLATE_ZH.md", "docs/skill-quality-engineering/templates/SKILL_BEHAVIOR_CONTRACT_TEMPLATE.md"),
    ("docs/skill-quality-engineering/templates/SKILL_EVIDENCE_REPORT_TEMPLATE_ZH.md", "docs/skill-quality-engineering/templates/SKILL_EVIDENCE_REPORT_TEMPLATE.md"),
    ("docs/skill-quality-engineering/templates/SKILL_QUALITY_CI_GUIDE_ZH.md", "docs/skill-quality-engineering/templates/SKILL_QUALITY_CI_GUIDE.md"),
    ("docs/skill-quality-engineering/templates/SKILL_QUALITY_PROFILE_TEMPLATE_ZH.md", "docs/skill-quality-engineering/templates/SKILL_QUALITY_PROFILE_TEMPLATE.md"),
    ("docs/skill-quality-engineering/templates/SKILL_RISK_PROFILE_TEMPLATE_ZH.md", "docs/skill-quality-engineering/templates/SKILL_RISK_PROFILE_TEMPLATE.md"),
    ("evals/README.md", "evals/README_EN.md"),
    (
        "evidence/skill-quality/README.md",
        "evidence/skill-quality/README_EN.md",
    ),
    (
        "docs/governance/WORKFLOW_EVAL_INSTALL_SYNC.md",
        "docs/governance/WORKFLOW_EVAL_INSTALL_SYNC_EN.md",
    ),
    (
        "docs/governance/SKILL_VERSION_HISTORY.md",
        "docs/governance/SKILL_VERSION_HISTORY_EN.md",
    ),
    (
        "docs/governance/ENHANCEMENT_SPRINT.md",
        "docs/governance/ENHANCEMENT_SPRINT_EN.md",
    ),
    (
        "docs/governance/CANDIDATE_SKILL_15_STEP_TEMPLATE.md",
        "docs/governance/CANDIDATE_SKILL_15_STEP_TEMPLATE_EN.md",
    ),
    (
        "docs/governance/SHIFT_LEFT_MILESTONE.md",
        "docs/governance/SHIFT_LEFT_MILESTONE_EN.md",
    ),
    (
        "docs/governance/PHASE_0_V1_4_CLOSEOUT.md",
        "docs/governance/PHASE_0_V1_4_CLOSEOUT_EN.md",
    ),
    (
        "docs/governance/PHASE_0_MATCH_MERGE_REVIEW.md",
        "docs/governance/PHASE_0_MATCH_MERGE_REVIEW_EN.md",
    ),
    (
        "docs/governance/RELEASE_DOD_V1_0.md",
        "docs/governance/RELEASE_DOD_V1_0_EN.md",
    ),
    (
        "docs/governance/RELEASE_DOD_V1_4.md",
        "docs/governance/RELEASE_DOD_V1_4_EN.md",
    ),
    ("docs/reviews/2026-08-29-new-skills-audit.md", "docs/reviews/2026-08-29-new-skills-audit_EN.md"),
    (
        "docs/reviews/2026-08-30-all-testing-skills-audit.md",
        "docs/reviews/2026-08-30-all-testing-skills-audit_EN.md",
    ),
    (
        "docs/reviews/2026-09-10-requirement-strategy-governance.md",
        "docs/reviews/2026-09-10-requirement-strategy-governance_EN.md",
    ),
    (
        "docs/reviews/2026-10-06-all-skills-review.md",
        "docs/reviews/2026-10-06-all-skills-review_EN.md",
    ),
    (
        "docs/reviews/2026-10-07-all-skills-repair-review.md",
        "docs/reviews/2026-10-07-all-skills-repair-review_EN.md",
    ),
    (
        "docs/reviews/2026-10-07-review-runtime-followup.md",
        "docs/reviews/2026-10-07-review-runtime-followup_EN.md",
    ),
    (
        "docs/reviews/2026-10-08-review-runtime-continuation.md",
        "docs/reviews/2026-10-08-review-runtime-continuation_EN.md",
    ),
    (
        "docs/reviews/2026-10-09-free-qa-skills-learning-review.md",
        "docs/reviews/2026-10-09-free-qa-skills-learning-review_EN.md",
    ),
    (
        "docs/reviews/2026-10-16-ai-native-qa-development-landscape.md",
        "docs/reviews/2026-10-16-ai-native-qa-development-landscape_EN.md",
    ),
    (
        "docs/reviews/2026-10-16-all-skills-review-update.md",
        "docs/reviews/2026-10-16-all-skills-review-update_EN.md",
    ),
    (
        "docs/reviews/2026-10-25-github-qa-skills-iteration-research.md",
        "docs/reviews/2026-10-25-github-qa-skills-iteration-research_EN.md",
    ),
    (
        "docs/reviews/2026-11-23-ai-native-qa-skill-gap-review.md",
        "docs/reviews/2026-11-23-ai-native-qa-skill-gap-review_EN.md",
    ),
    (
        "docs/reviews/2026-11-30-v3.9-rc-candidate-reconciliation.md",
        "docs/reviews/2026-11-30-v3.9-rc-candidate-reconciliation_EN.md",
    ),
    (
        "docs/reviews/2026-11-30-v3.9-rc-first-batch.md",
        "docs/reviews/2026-11-30-v3.9-rc-first-batch_EN.md",
    ),
    (
        "docs/reviews/2026-11-30-v3.9-rc-batch-2.md",
        "docs/reviews/2026-11-30-v3.9-rc-batch-2_EN.md",
    ),
    (
        "docs/reviews/2026-11-30-v3.9-rc-batch-3.md",
        "docs/reviews/2026-11-30-v3.9-rc-batch-3_EN.md",
    ),
    (
        "docs/reviews/2026-11-30-v3.9-rc-batch-4.md",
        "docs/reviews/2026-11-30-v3.9-rc-batch-4_EN.md",
    ),
    (
        "docs/reviews/2026-11-30-v3.9-rc-evidence-readiness.md",
        "docs/reviews/2026-11-30-v3.9-rc-evidence-readiness_EN.md",
    ),
    (
        "docs/reviews/2026-11-30-v3.9-rc-eval-results.md",
        "docs/reviews/2026-11-30-v3.9-rc-eval-results_EN.md",
    ),
    (
        "docs/governance/V39_RC_MASTER_PLAN.md",
        "docs/governance/V39_RC_MASTER_PLAN_EN.md",
    ),
    (
        "docs/governance/V39_RC_NEXT_ROUND_PLAN.md",
        "docs/governance/V39_RC_NEXT_ROUND_PLAN_EN.md",
    ),
    (
        "docs/reviews/2026-12-01-explore-round-closeout.md",
        "docs/reviews/2026-12-01-explore-round-closeout_EN.md",
    ),
    (
        "docs/reviews/2026-11-30-v3.9-rc-m0-closeout.md",
        "docs/reviews/2026-11-30-v3.9-rc-m0-closeout_EN.md",
    ),
    (
        "docs/reviews/2026-11-30-v3.9-rc-batch-5.md",
        "docs/reviews/2026-11-30-v3.9-rc-batch-5_EN.md",
    ),
    (
        "docs/reviews/2026-11-30-v3.9-rc-batch-6.md",
        "docs/reviews/2026-11-30-v3.9-rc-batch-6_EN.md",
    ),
    (
        "docs/reviews/2026-12-05-v39-rc-p1-unknown-semantic-review.md",
        "docs/reviews/2026-12-05-v39-rc-p1-unknown-semantic-review_EN.md",
    ),
    (
        "docs/reviews/2026-12-06-v39-p1-capability-overlap-review.md",
        "docs/reviews/2026-12-06-v39-p1-capability-overlap-review_EN.md",
    ),
    (
        "docs/reviews/2026-12-06-v39-script-grader-calibration.md",
        "docs/reviews/2026-12-06-v39-script-grader-calibration_EN.md",
    ),
    (
        "docs/reviews/2026-12-07-v39-qa115-dependency-eval.md",
        "docs/reviews/2026-12-07-v39-qa115-dependency-eval_EN.md",
    ),
    (
        "docs/reviews/2026-12-07-v39-w3-stability-sampling.md",
        "docs/reviews/2026-12-07-v39-w3-stability-sampling_EN.md",
    ),
    (
        "docs/reviews/2026-12-14-v39-human-judge-calibration/README.md",
        "docs/reviews/2026-12-14-v39-human-judge-calibration/README_EN.md",
    ),
    (
        "docs/reviews/2026-12-14-v39-quality-score-batch-01.md",
        "docs/reviews/2026-12-14-v39-quality-score-batch-01_EN.md",
    ),
    (
        "docs/reviews/2026-12-14-v39-quality-score-final.md",
        "docs/reviews/2026-12-14-v39-quality-score-final_EN.md",
    ),
    (
        "docs/reviews/2026-12-15-v39-canonical-score-followup.md",
        "docs/reviews/2026-12-15-v39-canonical-score-followup_EN.md",
    ),
    (
        "docs/reviews/2026-12-15-v39-independent-review-preparation.md",
        "docs/reviews/2026-12-15-v39-independent-review-preparation_EN.md",
    ),
    (
        "docs/reviews/2026-12-15-v39-judge-assisted-recheck.md",
        "docs/reviews/2026-12-15-v39-judge-assisted-recheck_EN.md",
    ),
    (
        "docs/reviews/2026-12-15-v39-judge-calibration.md",
        "docs/reviews/2026-12-15-v39-judge-calibration_EN.md",
    ),
    (
        "docs/reviews/2026-12-15-v39-judge-human-submission.md",
        "docs/reviews/2026-12-15-v39-judge-human-submission_EN.md",
    ),
    (
        "docs/reviews/2026-12-15-v39-judge-remediation.md",
        "docs/reviews/2026-12-15-v39-judge-remediation_EN.md",
    ),
    (
        "docs/superpowers/specs/2026-08-29-four-stage-qa-skills-evolution-design.md",
        "docs/superpowers/specs/2026-08-29-four-stage-qa-skills-evolution-design_EN.md",
    ),
    (
        "docs/superpowers/plans/2026-08-29-four-stage-qa-skills-evolution.md",
        "docs/superpowers/plans/2026-08-29-four-stage-qa-skills-evolution_EN.md",
    ),
    (
        "docs/superpowers/specs/2026-08-29-bilingual-lifecycle-navigation-design.md",
        "docs/superpowers/specs/2026-08-29-bilingual-lifecycle-navigation-design_EN.md",
    ),
    (
        "docs/superpowers/plans/2026-08-29-bilingual-lifecycle-navigation.md",
        "docs/superpowers/plans/2026-08-29-bilingual-lifecycle-navigation_EN.md",
    ),
    (
        "docs/superpowers/specs/2026-08-29-project-structure-and-bilingual-docs-design.md",
        "docs/superpowers/specs/2026-08-29-project-structure-and-bilingual-docs-design_EN.md",
    ),
    (
        "docs/superpowers/plans/2026-08-29-project-structure-and-bilingual-docs.md",
        "docs/superpowers/plans/2026-08-29-project-structure-and-bilingual-docs_EN.md",
    ),
    (
        "docs/superpowers/plans/2026-09-10-v1-governance-closeout.md",
        "docs/superpowers/plans/2026-09-10-v1-governance-closeout_EN.md",
    ),
    (
        "docs/superpowers/plans/2026-09-16-v1-4-closeout.md",
        "docs/superpowers/plans/2026-09-16-v1-4-closeout_EN.md",
    ),
    (
        "docs/integrations/SKILLS_CLI_INTEGRATION.md",
        "docs/integrations/SKILLS_CLI_INTEGRATION_EN.md",
    ),
    ("skills/DIRECTORY_GUIDE.md", "skills/DIRECTORY_GUIDE_EN.md"),
    ("skills/EXTERNAL_SNAPSHOT_POLICY.md", "skills/EXTERNAL_SNAPSHOT_POLICY_EN.md"),
    ("skills/SKILL_AUTHORING.md", "skills/SKILL_AUTHORING_EN.md"),
    ("skills/SKILL_STYLE_GUIDE.md", "skills/SKILL_STYLE_GUIDE_EN.md"),
)

MAINTAINED_NAMES = {
    "SKILL.md",
    "README.md",
    "quick-start.md",
    "tutorial.md",
    "output-formats.md",
    "reference.md",
}

SKILL_MARKER = re.compile(r"<!--\s*data-skill:([a-z0-9-]+)\s*-->")
MARKDOWN_LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)]*)\)")
FENCED_CODE = re.compile(r"```.*?```|~~~.*?~~~", re.DOTALL)


def maintained_skill_markdown(root: Path, lang: str) -> set[Path]:
    base = root / "skills" / lang
    found: set[Path] = set()
    for path in base.rglob("*.md"):
        rel = path.relative_to(base)
        parts = rel.parts
        if len(parts) < 3:
            continue
        package_tail = parts[2:]
        if set(package_tail[:-1]) & {"examples", "references", "output-templates", "reports", "evals"}:
            continue
        if path.name in MAINTAINED_NAMES or package_tail[0] == "prompts":
            found.add(rel)
    return found


def check_project_pairs(root: Path) -> list[str]:
    findings: list[str] = []
    for primary_rel, english_rel in PROJECT_PAIRS:
        primary = root / primary_rel
        english = root / english_rel
        if not primary.is_file():
            findings.append(f"missing primary document: {primary_rel}")
            continue
        if not english.is_file():
            findings.append(f"missing English mirror: {english_rel}")
            continue
        if Path(english_rel).name not in primary.read_text(encoding="utf-8"):
            findings.append(f"missing English switch link: {primary_rel}")
        if Path(primary_rel).name not in english.read_text(encoding="utf-8"):
            findings.append(f"missing Chinese switch link: {english_rel}")
    return findings


def check_relative_links(root: Path, paths: tuple[str, ...]) -> list[str]:
    findings: list[str] = []
    for rel in paths:
        document = root / rel
        if not document.is_file():
            continue
        text = FENCED_CODE.sub("", document.read_text(encoding="utf-8"))
        for raw_target in MARKDOWN_LINK.findall(text):
            parts = raw_target.strip().strip("<>").split(maxsplit=1)
            if not parts:
                findings.append(f"empty relative link in {rel}")
                continue
            target = parts[0]
            if target.startswith(("#", "/", "http://", "https://", "mailto:")):
                continue
            path_part = unquote(target.split("#", 1)[0].split("?", 1)[0])
            if path_part and not (document.parent / path_part).resolve().exists():
                findings.append(f"broken relative link in {rel}: {target}")
    return findings


def check_skill_parity(root: Path) -> list[str]:
    zh = maintained_skill_markdown(root, "zh")
    en = maintained_skill_markdown(root, "en")
    findings = [f"missing English Skill document: {p}" for p in sorted(zh - en)]
    findings.extend(f"missing Chinese Skill document: {p}" for p in sorted(en - zh))
    return findings


def check_catalog(root: Path) -> list[str]:
    findings: list[str] = []
    actual_zh = {p.name for p in (root / "skills/zh/testing-types").iterdir() if p.is_dir()}
    actual_en = {p.name for p in (root / "skills/en/testing-types").iterdir() if p.is_dir()}
    if actual_zh != actual_en:
        findings.append("zh/en testing-type directory names differ")
    for readme_rel in ("README.md", "README_EN.md"):
        readme = root / readme_rel
        if not readme.is_file():
            findings.append(f"missing catalog: {readme_rel}")
            continue
        markers = SKILL_MARKER.findall(readme.read_text(encoding="utf-8"))
        duplicates = sorted({name for name in markers if markers.count(name) > 1})
        missing = sorted(actual_zh - set(markers))
        unknown = sorted(set(markers) - actual_zh)
        if duplicates:
            findings.append(f"duplicate Skill markers in {readme_rel}: {', '.join(duplicates)}")
        if missing:
            findings.append(f"missing Skill markers in {readme_rel}: {', '.join(missing)}")
        if unknown:
            findings.append(f"unknown Skill markers in {readme_rel}: {', '.join(unknown)}")
        if len(markers) != len(actual_zh):
            findings.append(
                f"catalog count mismatch in {readme_rel}: markers={len(markers)} actual={len(actual_zh)}"
            )
    return findings


def check_chinese_readme_metadata_leak(root: Path) -> list[str]:
    readme = root / "README.md"
    if not readme.is_file():
        return ["missing catalog: README.md"]
    if re.search(r"\bUse this skill when\b|\btriggers include\b", readme.read_text(encoding="utf-8")):
        return ["English Skill metadata leaked into README.md"]
    return []


def validate(root: Path) -> list[str]:
    project_paths = tuple(path for pair in PROJECT_PAIRS for path in pair)
    return (
        check_project_pairs(root)
        + check_relative_links(root, project_paths)
        + check_skill_parity(root)
        + check_catalog(root)
        + check_chinese_readme_metadata_leak(root)
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", default=".")
    args = parser.parse_args()
    root = Path(args.repo_root).resolve()
    findings = validate(root)
    for finding in findings:
        print(f"- {finding}")
    print(f"bilingual_docs_findings={len(findings)}")
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(main())
