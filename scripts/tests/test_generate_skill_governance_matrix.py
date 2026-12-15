from copy import deepcopy
from dataclasses import replace
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory
import unittest

from scripts import generate_skill_governance_matrix as matrix
from scripts import generate_project_4_skill_card_closeout as project_4_closeout
from scripts.tests.v3_v4_skill_contracts import CARD_IDS as V34_CANDIDATE_SLUGS

ROOT = Path(__file__).resolve().parents[2]
EXPECTED_LOGICAL_SKILL_COUNT = 307
EXPECTED_CANDIDATE_COUNT = 289
V39_CANDIDATE_SLUGS = {
    "ai-generated-dependency-review",
    "test-obligation-extraction",
    "test-oracle-design",
    "fake-test-detection",
    "test-assertion-effectiveness-analysis",
    "test-obligation-coverage-analysis",
    "agent-task-success-evaluation",
    "test-execution-evidence-collection",
    "test-result-provenance-review",
    "test-evidence-integrity-review",
    "ai-test-failure-triage",
    "ai-test-repair",
    "test-repair-validation",
    "self-healing-test-review",
    "agent-trajectory-evaluation",
    "agent-planning-evaluation",
    "agent-side-effect-verification",
    "agent-goal-drift-detection",
    "agent-instruction-adherence-evaluation",
    "agent-reproducibility-evaluation",
    "agent-context-integrity-testing",
    "evaluation-strategy-design",
    "evaluation-dataset-design",
    "golden-dataset-construction",
    "evaluation-rubric-design",
    "evaluation-metric-design",
    "evaluation-dataset-quality-review",
    "evaluation-coverage-analysis",
    "production-trace-to-eval",
    "llm-judge-design",
    "llm-judge-calibration",
    "llm-judge-bias-analysis",
    "llm-judge-reliability-evaluation",
    "evaluation-harness-design",
    "evaluation-baseline-management",
    "multi-agent-handoff-validation",
    "multi-agent-workflow-evaluation",
    "evaluation-regression-analysis",
    "evaluation-failure-taxonomy",
    "evaluation-result-variance-analysis",
    "cross-model-evaluation",
    "evaluation-gate-design",
    "evaluation-reproducibility-review",
    "llm-groundedness-evaluation",
    "llm-faithfulness-evaluation",
    "llm-long-context-evaluation",
    "llm-multi-turn-evaluation",
    "llm-model-upgrade-validation",
    "rag-citation-verification",
    "rag-access-control-testing",
    "rag-end-to-end-evaluation",
    "ai-coding-task-quality-review",
    "ai-implementation-plan-review",
    "ai-code-change-verification",
    "agent-generated-pr-validation",
    "agent-scope-drift-review",
    "ai-bugfix-verification",
    "agent-task-completion-verification",
    "ai-data-leakage-testing",
    "agent-excessive-agency-testing",
    "agent-tool-output-trust-testing",
    "agent-untrusted-context-testing",
    "ai-human-oversight-validation",
    "ai-guardrail-evaluation",
    "ai-production-monitoring-design",
    "ai-quality-drift-detection",
    "ai-production-trace-analysis",
    "ai-feedback-loop-design",
    "contract-drift-analysis",
    "business-workflow-testing",
    "cross-system-e2e-testing",
    "distributed-transaction-testing",
    "business-state-consistency-testing",
    "data-pipeline-testing",
    "data-reconciliation-testing",
    "data-migration-validation",
    "data-quality-rule-design",
    "cdc-consistency-testing",
    "test-evidence-traceability",
    "quality-evidence-integrity-review",
    "ai-generated-code-verification",
    "ai-test-generation-strategy",
    "test-generation-context-engineering",
    "test-oracle-validation",
    "test-implementation-coupling-review",
}
PROJECT_4_CANDIDATE_SLUGS = {
    "ai-agent-testing",
    "agent-tool-testing",
    "ai-assisted-testing",
    "ai-feature-testing",
    "ai-generated-test-review",
    "llm-testing",
    "llm-evaluation-design",
    "prompt-testing",
    "prompt-injection-testing",
    "requirement-strategy-impact",
    "test-case-capability-boundary",
    "api-methodology-tool-adapter",
    "ui-e2e-methodology-tool-adapter",
    "performance-capability-tiers",
    "ai-llm-agent-capability-boundary",
    "requirement-quality-workflow",
    "test-analysis-workflow",
    "automation-quality-workflow",
    "release-quality-workflow",
    "continuous-quality-workflow",
    "ai-native-quality-workflow",
}
EXPECTED_PROJECT_4_REVIEW_CANDIDATES = {
    "PVTI_lAHOAHP1as4BjBhVzg6Sd_E": "ai-agent-testing",
    "PVTI_lAHOAHP1as4BjBhVzg6SeBc": "agent-tool-testing",
    "PVTI_lAHOAHP1as4BjBhVzg6SeDE": "ai-assisted-testing",
    "PVTI_lAHOAHP1as4BjBhVzg6SeEo": "ai-feature-testing",
    "PVTI_lAHOAHP1as4BjBhVzg6SeF8": "ai-generated-test-review",
    "PVTI_lAHOAHP1as4BjBhVzg6SeHo": "llm-testing",
    "PVTI_lAHOAHP1as4BjBhVzg6SeJc": "llm-evaluation-design",
    "PVTI_lAHOAHP1as4BjBhVzg6SeK0": "prompt-testing",
    "PVTI_lAHOAHP1as4BjBhVzg6SeMg": "prompt-injection-testing",
    "PVTI_lAHOAHP1as4BjBhVzg6S3fA": "requirement-strategy-impact",
    "PVTI_lAHOAHP1as4BjBhVzg6S3gw": "test-case-capability-boundary",
    "PVTI_lAHOAHP1as4BjBhVzg6S3iU": "api-methodology-tool-adapter",
    "PVTI_lAHOAHP1as4BjBhVzg6S3kE": "ui-e2e-methodology-tool-adapter",
    "PVTI_lAHOAHP1as4BjBhVzg6S3mo": "performance-capability-tiers",
    "PVTI_lAHOAHP1as4BjBhVzg6S3og": "ai-llm-agent-capability-boundary",
    "PVTI_lAHOAHP1as4BjBhVzg6SeOA": "continuous-quality-workflow",
    "PVTI_lAHOAHP1as4BjBhVzg6SePg": "ai-native-quality-workflow",
    "PVTI_lAHOAHP1as4BjBhVzg6S3qc": "requirement-quality-workflow",
    "PVTI_lAHOAHP1as4BjBhVzg6S3sc": "test-analysis-workflow",
    "PVTI_lAHOAHP1as4BjBhVzg6S3uU": "automation-quality-workflow",
    "PVTI_lAHOAHP1as4BjBhVzg6S3v8": "release-quality-workflow",
    "PVTI_lAHOAHP1as4BjBhVzg6S3xM": "continuous-quality-workflow",
    "PVTI_lAHOAHP1as4BjBhVzg6S3y4": "ai-native-quality-workflow",
}
EXPECTED_PROJECT_4_DUPLICATE_GROUPS = {
    "continuous-quality-workflow": [
        "PVTI_lAHOAHP1as4BjBhVzg6SeOA",
        "PVTI_lAHOAHP1as4BjBhVzg6S3xM",
    ],
    "ai-native-quality-workflow": [
        "PVTI_lAHOAHP1as4BjBhVzg6SePg",
        "PVTI_lAHOAHP1as4BjBhVzg6S3y4",
    ],
}
EXPECTED_PROJECT_4_OUT_OF_SCOPE_TODO_IDS = {
    "PVTI_lAHOAHP1as4BjBhVzg6S3-E",
    "PVTI_lAHOAHP1as4BjBhVzg6S34A",
    "PVTI_lAHOAHP1as4BjBhVzg6S35Y",
    "PVTI_lAHOAHP1as4BjBhVzg6S37A",
    "PVTI_lAHOAHP1as4BjBhVzg6S3_Q",
    "PVTI_lAHOAHP1as4BjBhVzg6S4BA",
    "PVTI_lAHOAHP1as4BjBhVzg6Ta0I",
    "PVTI_lAHOAHP1as4BjBhVzg6Tap0",
    "PVTI_lAHOAHP1as4BjBhVzg6TatI",
    "PVTI_lAHOAHP1as4BjBhVzg6Tauk",
    "PVTI_lAHOAHP1as4BjBhVzg6Taww",
    "PVTI_lAHOAHP1as4BjBhVzg6Tayo",
    "PVTI_lAHOAHP1as4BjBhVzhBJmDk",
}
EXPECTED_PROJECT_4_OUT_OF_SCOPE_TODO_STATUSES = {
    item_id: "Todo" for item_id in EXPECTED_PROJECT_4_OUT_OF_SCOPE_TODO_IDS
}
V20_CANDIDATE_SLUGS = {
    "decision-table-testing",
    "state-transition-testing",
    "boundary-value-testing",
    "equivalence-partitioning",
    "pairwise-testing",
    "combinatorial-testing",
    "model-based-testing",
    "property-based-testing",
    "metamorphic-testing",
    "api-schema-validation",
    "api-negative-testing",
    "api-idempotency-testing",
    "api-pagination-testing",
    "api-rate-limit-testing",
    "api-version-compatibility-testing",
    "api-error-contract-testing",
    "ui-test-strategy",
    "ui-test-selector-review",
    "ui-test-wait-strategy-review",
    "visual-regression-testing",
    "cross-browser-testing",
    "test-code-review",
    "mutation-testing-analysis",
    "mock-quality-review",
    "test-suite-health-analysis",
}
V11_REVIEWED_CANDIDATE_SLUGS = {
    "test-gap-analysis",
    "risk-based-testing",
    "edge-case-discovery",
    "negative-scenario-discovery",
    "test-data-requirement-analysis",
}
V16_CANDIDATE_SLUGS = {
    "capacity-planning": "capacity-planning-analysis",
    "workload-modeling": "performance-workload-modeling",
    "requirement-change-impact-analysis": "change-impact-analysis",
    "quality-risk-identification": "quality-risk-analysis",
}
V16_PROJECT_REVISION = "6d650cae72be8fc582bc4f47d6ba48e3fc28157d"
def complete_skill(**overrides):
    skill = {
        "slug": "sample",
        "zh_path": "skills/zh/testing-types/sample",
        "en_path": "skills/en/testing-types/sample",
        "virtual_domain": "UNASSESSED",
        "sdlc_stage": "UNASSESSED",
        "roles": ["UNASSESSED"],
        "status": "Existing",
        "priority": "UNASSESSED",
        "inputs": "UNASSESSED",
        "outputs": "UNASSESSED",
        "related": "UNASSESSED",
        "workflow": "UNASSESSED",
        "governance_evidence": "skills/zh/testing-types/sample/SKILL.md",
        "evidence_paths": ["skills/zh/testing-types/sample/SKILL.md"],
        "quality_score": {"state": "NOT_SCORED"},
        "eval_execution": {"state": "NOT_RUN", "reason": "No model execution recorded."},
        "lifecycle": {"state": "UNASSESSED", "reason": "No use evidence."},
    }
    skill.update(overrides)
    return skill


def write_minimal_domain_catalog(root: Path) -> None:
    (root / "docs/governance").mkdir(parents=True, exist_ok=True)
    domains = [
        {
            "id": f"D{index:02d}",
            "name_zh": f"D{index:02d}",
            "name_en": f"D{index:02d}",
            "description_zh": f"D{index:02d}",
            "description_en": f"D{index:02d}",
        }
        for index in range(1, 17)
    ]
    (root / "docs/governance/virtual-domains.yaml").write_text(
        json.dumps(
            {
                "domains": domains,
                "section_defaults": {"testing-types": "D04"},
                "catalog_heading_defaults": {},
                "ambiguous_catalog_headings": [],
                "slug_overrides": {},
            }
        ),
        encoding="utf-8",
    )


class GovernanceMatrixTest(unittest.TestCase):
    def test_generator_entrypoint_exists(self):
        self.assertTrue((ROOT / "scripts/generate_skill_governance_matrix.py").is_file())

    def test_rejects_missing_and_extra_skill_records(self):
        registry = matrix.parse_registry(
            {
                "skills": [
                    complete_skill(
                        slug="only-one",
                        zh_path="skills/zh/testing-types/only-one",
                        en_path="skills/en/testing-types/only-one",
                    ),
                    complete_skill(
                        slug="extra",
                        zh_path="skills/zh/testing-types/extra",
                        en_path="skills/en/testing-types/extra",
                    ),
                ],
                "candidates": [],
            }
        )
        self.assertEqual(
            matrix.validate_registry(registry, {"only-one", "missing"}),
            ["missing registry record for skill: missing", "registry record has no physical skill: extra"],
        )

    def test_discovers_union_of_language_skill_trees(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            for language, slug in (("zh", "zh-only"), ("en", "en-only")):
                (root / "skills" / language / "testing-types" / slug).mkdir(parents=True)
            for language in matrix.LANGUAGES:
                for section in matrix.SECTIONS:
                    (root / "skills" / language / section).mkdir(parents=True, exist_ok=True)
            self.assertEqual(matrix.discover_physical_skills(root), {"zh-only", "en-only"})

    def test_repository_registry_covers_every_logical_skill_once(self):
        registry = matrix.load_registry(ROOT / "docs/governance/skill-governance-registry.yaml")
        physical = matrix.discover_physical_skills(ROOT)
        self.assertEqual(matrix.validate_registry(registry, physical), [])
        self.assertEqual(len(registry.skills), EXPECTED_LOGICAL_SKILL_COUNT)
        self.assertEqual(len(registry.skills), len(physical))
        self.assertEqual(len({skill["slug"] for skill in registry.skills}), len(registry.skills))

    def test_project_4_reviews_are_complete_and_surface_in_the_matrix(self):
        registry = matrix.load_registry(ROOT / "docs/governance/skill-governance-registry.yaml")
        self.assertEqual(len(registry.project_reviews), 23)
        self.assertEqual(len({review["item_id"] for review in registry.project_reviews}), 23)
        self.assertEqual(
            {review["item_id"]: review["candidate"] for review in registry.project_reviews},
            EXPECTED_PROJECT_4_REVIEW_CANDIDATES,
        )
        self.assertEqual(
            {candidate["slug"] for candidate in registry.candidates if candidate["slug"] in PROJECT_4_CANDIDATE_SLUGS},
            PROJECT_4_CANDIDATE_SLUGS,
        )
        matrix_zh = matrix.render_matrix(registry, "zh", ROOT)
        matrix_en = matrix.render_matrix(registry, "en", ROOT)
        self.assertIn("Project #4 卡片复核", matrix_zh)
        self.assertIn("Project #4 card review", matrix_en)
        self.assertIn("PROJECT_4_SKILL_CARDS_CLOSEOUT.md", matrix_zh)
        self.assertIn("PROJECT_4_SKILL_CARDS_CLOSEOUT_EN.md", matrix_en)
        requirement_row_zh = next(
            line for line in matrix_zh.splitlines() if line.startswith("| `requirement-quality-review` |")
        )
        requirement_row_en = next(
            line for line in matrix_en.splitlines() if line.startswith("| `requirement-quality-review` |")
        )
        self.assertIn("semantic overlap with existing requirement Skills remains UNASSESSED", requirement_row_zh)
        self.assertIn("semantic overlap with existing requirement Skills remains UNASSESSED", requirement_row_en)

    def test_project_4_batch_pins_scope_duplicate_groups_and_closeout_status(self):
        data = json.loads((ROOT / "docs/governance/skill-governance-registry.yaml").read_text(encoding="utf-8"))
        batch = data["project_4_batch"]
        self.assertEqual(batch.get("expected_item_candidates"), EXPECTED_PROJECT_4_REVIEW_CANDIDATES)
        self.assertEqual(set(batch.get("out_of_scope_todo_item_ids", [])), EXPECTED_PROJECT_4_OUT_OF_SCOPE_TODO_IDS)
        self.assertEqual(len(batch.get("out_of_scope_todo_item_ids", [])), 13)
        self.assertEqual(batch.get("out_of_scope_todo_status_snapshot"), EXPECTED_PROJECT_4_OUT_OF_SCOPE_TODO_STATUSES)
        self.assertEqual(batch.get("duplicate_groups"), EXPECTED_PROJECT_4_DUPLICATE_GROUPS)
        self.assertEqual(batch.get("closeout_status"), "Done")

    def test_project_4_batch_validator_rejects_scope_status_duplicate_and_snapshot_drift(self):
        data = json.loads((ROOT / "docs/governance/skill-governance-registry.yaml").read_text(encoding="utf-8"))
        data["project_4_batch"].update({
            "expected_item_candidates": EXPECTED_PROJECT_4_REVIEW_CANDIDATES,
            "out_of_scope_todo_item_ids": sorted(EXPECTED_PROJECT_4_OUT_OF_SCOPE_TODO_IDS),
            "out_of_scope_todo_status_snapshot": EXPECTED_PROJECT_4_OUT_OF_SCOPE_TODO_STATUSES,
            "duplicate_groups": EXPECTED_PROJECT_4_DUPLICATE_GROUPS,
            "closeout_status": "Done",
        })
        physical = matrix.discover_physical_skills(ROOT)
        valid_registry = matrix.parse_registry(data)
        self.assertEqual(matrix.validate_registry(valid_registry, physical, ROOT), [])

        mutations = []
        changed_id = deepcopy(data)
        changed_id["project_reviews"][0]["item_id"] = "PVTI_unexpected_project_card"
        mutations.append(("substituted item ID", changed_id))

        changed_status = deepcopy(data)
        changed_status["project_reviews"][0]["current_status"] = "Todo"
        mutations.append(("non-Done closeout status", changed_status))

        changed_duplicates = deepcopy(data)
        changed_duplicates["project_reviews"][15]["duplicate_group"] = None
        mutations.append(("duplicate group drift", changed_duplicates))

        changed_snapshot = deepcopy(data)
        changed_snapshot["project_4_batch"]["out_of_scope_todo_item_ids"].pop()
        mutations.append(("missing out-of-scope Todo ID", changed_snapshot))

        changed_out_of_scope_status = deepcopy(data)
        changed_out_of_scope_status["project_4_batch"]["out_of_scope_todo_status_snapshot"][
            "PVTI_lAHOAHP1as4BjBhVzg6S3-E"
        ] = "Done"
        mutations.append(("changed out-of-scope card status", changed_out_of_scope_status))

        malformed_status = deepcopy(data)
        malformed_status["project_4_batch"]["closeout_status"] = []
        mutations.append(("malformed closeout status", malformed_status))

        for label, mutated in mutations:
            with self.subTest(label=label):
                errors = matrix.validate_registry(matrix.parse_registry(mutated), physical, ROOT)
                self.assertTrue(any("project_4_batch" in error for error in errors), errors)

    def test_project_4_closeout_documents_are_registry_generated_and_bilingual(self):
        data = json.loads((ROOT / "docs/governance/skill-governance-registry.yaml").read_text(encoding="utf-8"))
        zh = project_4_closeout.render_closeout(data, "zh")
        en = project_4_closeout.render_closeout(data, "en")
        self.assertEqual(zh, (ROOT / "docs/governance/PROJECT_4_SKILL_CARDS_CLOSEOUT.md").read_text(encoding="utf-8"))
        self.assertEqual(en, (ROOT / "docs/governance/PROJECT_4_SKILL_CARDS_CLOSEOUT_EN.md").read_text(encoding="utf-8"))
        card_section_zh = zh.split("## 范围外 Todo 状态快照", 1)[0]
        card_section_en = en.split("## Out-of-scope Todo status snapshot", 1)[0]
        ids_zh = re.findall(r"PVTI_lAHOAHP1as4BjBhVzg6S[A-Za-z0-9_]+", card_section_zh)
        ids_en = re.findall(r"PVTI_lAHOAHP1as4BjBhVzg6S[A-Za-z0-9_]+", card_section_en)
        self.assertEqual(len(ids_zh), 23)
        self.assertEqual(sorted(ids_zh), sorted(ids_en))
        self.assertEqual(len(set(ids_zh)), 23)
        for item_id in EXPECTED_PROJECT_4_OUT_OF_SCOPE_TODO_STATUSES:
            self.assertIn(f"| `{item_id}` | `Todo` |", zh)
            self.assertIn(f"| `{item_id}` | `Todo` |", en)

    def test_repository_match_reviews_cover_the_twenty_roadmap_mappings(self):
        registry = matrix.load_registry(ROOT / "docs/governance/skill-governance-registry.yaml")
        actual = {
            review["candidate"]: (
                review["conclusion"],
                tuple(review["target_skills"]),
            )
            for review in registry.match_reviews
        }
        self.assertEqual(actual, matrix.REQUIRED_MATCH_REVIEWS)
        self.assertEqual(len(registry.match_reviews), 20)
        self.assertEqual(
            matrix.validate_registry(registry, matrix.discover_physical_skills(ROOT), ROOT),
            [],
        )

    def test_repository_match_review_validator_rejects_missing_row(self):
        registry = matrix.load_registry(ROOT / "docs/governance/skill-governance-registry.yaml")
        missing = replace(registry, match_reviews=registry.match_reviews[:-1])

        errors = matrix.validate_registry(missing, matrix.discover_physical_skills(ROOT), ROOT)

        self.assertIn("match_reviews must contain the exact 20-row contract", errors)

    def test_match_reviews_surface_in_matrix_and_bilingual_review(self):
        registry = matrix.load_registry(ROOT / "docs/governance/skill-governance-registry.yaml")
        matrix_zh = matrix.render_matrix(registry, "zh", ROOT)
        matrix_en = matrix.render_matrix(registry, "en", ROOT)
        review_zh = matrix.render_match_review(registry, "zh")
        review_en = matrix.render_match_review(registry, "en")

        for conclusion in ("MATCH", "MERGE", "ENHANCE", "EXISTING"):
            self.assertIn(f"{conclusion} 复核", matrix_zh)
            self.assertIn(f"{conclusion} review", matrix_en)
        zh_rows = [line for line in review_zh.splitlines() if line.startswith("| `")]
        en_rows = [line for line in review_en.splitlines() if line.startswith("| `")]
        self.assertEqual(len(zh_rows), 20)
        self.assertEqual(len(en_rows), 20)
        self.assertEqual(
            [line.split("|", 2)[1].strip() for line in zh_rows],
            [line.split("|", 2)[1].strip() for line in en_rows],
        )
        self.assertIn("20 条映射", review_zh)
        self.assertIn("20 mappings", review_en)

    def test_match_review_rejects_unknown_fields_and_candidate_drift(self):
        review = {
            "candidate": "candidate",
            "conclusion": "NEW",
            "review_state": "PROPOSED",
            "target_skills": ["missing"],
            "evidence_paths": [],
            "next_action": "review",
        }
        errors = matrix.validate_match_review(
            review,
            {"target"},
            {"candidate": {"conclusion": "MATCH", "target": "target"}},
        )
        self.assertIn("invalid match review state", errors)
        self.assertIn("invalid match review conclusion", errors)
        self.assertIn("unknown target Skill: missing", errors)
        self.assertIn("evidence_paths must be a non-empty list", errors)
        self.assertIn("match review conclusion differs from candidate record", errors)
        self.assertIn("match review targets differ from candidate record", errors)

    def test_repository_match_review_validator_rejects_non_file_evidence_paths(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            write_minimal_domain_catalog(root)
            (root / "skills").mkdir()
            outside = root.parent / f"{root.name}-outside.txt"
            try:
                outside.write_text("outside", encoding="utf-8")
                (root / "link.txt").symlink_to(outside)
                for evidence_paths in (("",), ("skills",), ("link.txt",)):
                    with self.subTest(evidence_paths=evidence_paths):
                        review = {
                            "candidate": "candidate",
                            "conclusion": "EXISTING",
                            "review_state": "REVIEWED_WITH_LIMITATION",
                            "target_skills": ["candidate"],
                            "evidence_paths": list(evidence_paths),
                            "next_action": "review",
                        }
                        registry = matrix.parse_registry({"skills": [], "match_reviews": [review], "candidates": []})
                        errors = matrix.validate_registry(registry, set(), root)
                        self.assertTrue(
                            any("evidence_paths must" in error for error in errors),
                            errors,
                        )
            finally:
                outside.unlink(missing_ok=True)

    def test_candidates_reference_pinned_prompt_baselines(self):
        registry = matrix.load_registry(ROOT / "docs/governance/skill-governance-registry.yaml")
        self.assertEqual(len(registry.candidates), EXPECTED_CANDIDATE_COUNT)
        self.assertEqual(len({candidate["slug"] for candidate in registry.candidates}), len(registry.candidates))
        candidate_slugs = {candidate["slug"] for candidate in registry.candidates}
        self.assertTrue(V20_CANDIDATE_SLUGS <= candidate_slugs)
        self.assertTrue((ROOT / "docs/governance/PHASE_0_PROMPT_BASELINE_SOURCES.md").is_file())
        self.assertTrue((ROOT / "docs/governance/PHASE_0_PROMPT_BASELINE_SOURCES_EN.md").is_file())
        proposed_v1_1 = {
            "requirement-quality-review": "NEW",
            "requirement-ambiguity-analysis": "NEW",
            "requirement-consistency-analysis": "NEW",
            "requirement-conflict-detection": "NEW",
            "requirement-traceability-analysis": "NEW",
            "business-rule-extraction": "NEW",
            "technical-design-quality-review": "NEW",
            "api-design-quality-review": "NEW",
            "database-design-quality-review": "NEW",
            "observability-design-review": "NEW",
            "error-handling-design-review": "NEW",
            "test-scope-analysis": "NEW",
            "business-rule-consistency-review": "ENHANCE",
            "architecture-testability-review": "ENHANCE",
            "test-coverage-analysis": "ENHANCE",
        }
        proposed_specs = {
            "requirement-quality-review": "docs/superpowers/specs/2026-09-14-v1-1-requirements-quality-skills-design.md",
            "requirement-ambiguity-analysis": "docs/superpowers/specs/2026-09-14-v1-1-requirements-quality-skills-design.md",
            "requirement-consistency-analysis": "docs/superpowers/specs/2026-09-14-v1-1-requirements-quality-skills-design.md",
            "requirement-conflict-detection": "docs/superpowers/specs/2026-09-14-v1-1-requirements-quality-skills-design.md",
            "requirement-traceability-analysis": "docs/superpowers/specs/2026-09-14-v1-1-requirements-quality-skills-design.md",
            "business-rule-extraction": "docs/superpowers/specs/2026-09-14-v1-1-next-five-quality-skills-design.md",
            "technical-design-quality-review": "docs/superpowers/specs/2026-09-14-v1-1-next-five-quality-skills-design.md",
            "api-design-quality-review": "docs/superpowers/specs/2026-09-14-v1-1-next-five-quality-skills-design.md",
            "database-design-quality-review": "docs/superpowers/specs/2026-09-14-v1-1-following-five-quality-skills-design.md",
            "observability-design-review": "docs/superpowers/specs/2026-09-14-v1-1-following-five-quality-skills-design.md",
            "error-handling-design-review": "docs/superpowers/specs/2026-09-14-v1-1-following-five-quality-skills-design.md",
            "test-scope-analysis": "docs/superpowers/specs/2026-09-14-v1-1-following-five-quality-skills-design.md",
        }
        for candidate in registry.candidates:
            if candidate["slug"] == "one-page-test-strategy":
                self.assertEqual(candidate["decision_state"], "REVIEWED_WITH_LIMITATION")
                self.assertEqual(candidate["conclusion"], "NEW")
                self.assertIn("https://www.bylinzi.com/2020/01/10/one-page-test-strategy/", candidate["candidate_source"])
                self.assertTrue(candidate.get("scope"))
                self.assertTrue(candidate.get("non_goals"))
                target_paths = candidate["target_evidence_paths"]
                self.assertTrue(target_paths)
                self.assertTrue(all((ROOT / path).is_file() for path in target_paths))
                continue
            if candidate["slug"] in V11_REVIEWED_CANDIDATE_SLUGS:
                self.assertEqual(candidate["decision_state"], "REVIEWED")
                self.assertEqual(candidate["conclusion"], "NEW")
                self.assertIn(
                    "docs/superpowers/specs/2026-09-14-v1-1-test-design-discovery-five-design.md",
                    candidate["candidate_source"],
                )
                self.assertIn("local bilingual package review", candidate["candidate_source"])
                source_paths = re.findall(r"docs/[A-Za-z0-9_./-]+\.md", candidate["candidate_source"])
                self.assertTrue(source_paths)
                self.assertTrue(all((ROOT / path).is_file() for path in source_paths))
                continue
            if candidate["decision_state"] == "PROPOSED":
                self.assertIn(candidate["slug"], proposed_v1_1)
                self.assertEqual(candidate["conclusion"], proposed_v1_1[candidate["slug"]])
                expected_spec = proposed_specs.get(
                    candidate["slug"],
                    "docs/superpowers/specs/2026-09-14-v1-1-following-five-quality-skills-design.md",
                )
                self.assertIn(expected_spec, candidate["candidate_source"])
                target_paths = candidate["target_evidence_paths"]
                self.assertTrue(target_paths)
                self.assertTrue(all((ROOT / path).is_file() for path in target_paths))
                continue
            if candidate["decision_state"] == "REVIEWED":
                self.assertEqual(candidate["conclusion"], "NEW")
                self.assertTrue(candidate.get("scope"))
                self.assertTrue(candidate.get("non_goals"))
                if candidate["slug"] in V11_REVIEWED_CANDIDATE_SLUGS:
                    self.assertIn(
                        "docs/superpowers/specs/2026-09-14-v1-1-test-design-discovery-five-design.md",
                        candidate["candidate_source"],
                    )
                    self.assertIn(
                        "docs/superpowers/plans/2026-09-14-v1-1-test-design-discovery-five.md",
                        candidate["candidate_source"],
                    )
                else:
                    source_paths = re.findall(r"(?:docs|skills)/[A-Za-z0-9_./-]+", candidate["candidate_source"])
                    self.assertTrue(source_paths, candidate["slug"])
                    self.assertTrue(all((ROOT / path).is_file() for path in source_paths), candidate["slug"])
                target_paths = candidate["target_evidence_paths"]
                self.assertTrue(target_paths)
                self.assertTrue(all((ROOT / path).is_file() for path in target_paths))
                continue
            if candidate["slug"] in PROJECT_4_CANDIDATE_SLUGS:
                self.assertEqual(candidate["decision_state"], "REVIEWED_WITH_LIMITATION")
                self.assertIn("Project #4", candidate["candidate_source"])
                self.assertTrue(candidate.get("capability_match"))
                target_paths = candidate["target_evidence_paths"]
                self.assertTrue(target_paths)
                self.assertTrue(all((ROOT / path).is_file() for path in target_paths))
                for field in matrix.MATCH_FIELDS:
                    self.assertNotIn("UNASSESSED", candidate["evidence"][field])
                continue
            if candidate["slug"] in V34_CANDIDATE_SLUGS:
                self.assertEqual(candidate["decision_state"], "REVIEWED_WITH_LIMITATION")
                self.assertIn(
                    "docs/superpowers/specs/2026-09-15-v3-v4-two-batch-design.md",
                    candidate["candidate_source"],
                )
                self.assertTrue(candidate.get("scope"))
                self.assertTrue(candidate.get("non_goals"))
                self.assertTrue(candidate.get("capability_match"))
                self.assertTrue(candidate.get("project_evidence"))
                target_paths = candidate["target_evidence_paths"]
                self.assertTrue(target_paths)
                self.assertTrue(all((ROOT / path).is_file() for path in target_paths))
                continue
            if (
                candidate["slug"] in V39_CANDIDATE_SLUGS
                or "awesome-qa-skills-global-review-v3.9-RC" in candidate["candidate_source"]
            ):
                self.assertEqual(candidate["decision_state"], "REVIEWED_WITH_LIMITATION")
                self.assertIn("awesome-qa-skills-global-review-v3.9-RC", candidate["candidate_source"])
                self.assertTrue(candidate.get("scope"))
                self.assertTrue(candidate.get("non_goals"))
                self.assertTrue(candidate.get("capability_match"))
                target_paths = candidate["target_evidence_paths"]
                self.assertTrue(target_paths)
                self.assertTrue(all((ROOT / path).is_file() for path in target_paths))
                for field in matrix.MATCH_FIELDS:
                    self.assertNotIn("UNASSESSED", candidate["evidence"][field])
                continue
            self.assertEqual(candidate["decision_state"], "REVIEWED_WITH_LIMITATION")
            self.assertTrue(candidate["candidate_source"].startswith(
                "awesome-qa-prompt@554178fe9b93d851ec01388597ceb7996d22bd1c: "
            ))
            target_paths = candidate["target_evidence_paths"]
            self.assertTrue(target_paths)
            self.assertTrue(all((ROOT / path).is_file() for path in target_paths))
            for field in matrix.MATCH_FIELDS:
                self.assertNotIn("UNASSESSED", candidate["evidence"][field])
                self.assertIn("candidate_source", candidate["evidence"][field])
                self.assertIn("target:", candidate["evidence"][field])
            for value in [candidate["candidate_source"], *candidate["evidence"].values()]:
                self.assertNotIn("PHASE_0_PROMPT_BASELINE_SOURCES.md#", value)
                self.assertNotRegex(value, r"#[A-Za-z][A-Za-z0-9_-]*")

    def test_v16_candidates_record_phase1_project_context(self):
        registry = matrix.load_registry(ROOT / "docs/governance/skill-governance-registry.yaml")
        candidates = {candidate["slug"]: candidate for candidate in registry.candidates}
        for slug, target in V16_CANDIDATE_SLUGS.items():
            review = candidates[slug].get("phase_1_review")
            self.assertIsInstance(review, dict, slug)
            self.assertEqual(review["conclusion"], "MATCH")
            self.assertEqual(review["target"], target)
            self.assertEqual(review["project_repository"], "naodeng/dsh-qa")
            self.assertEqual(review["project_revision"], V16_PROJECT_REVISION)
            self.assertEqual(review["semantic_state"], "UNASSESSED")
            evidence_paths = review["evidence_paths"]
            self.assertTrue(evidence_paths, slug)
            self.assertTrue(all((ROOT / path).is_file() for path in evidence_paths), slug)

    def test_v16_phase1_evidence_surfaces_in_bilingual_views(self):
        registry = matrix.load_registry(ROOT / "docs/governance/skill-governance-registry.yaml")
        matrix_zh = matrix.render_matrix(registry, "zh", ROOT)
        matrix_en = matrix.render_matrix(registry, "en", ROOT)
        register_zh = matrix.render_matching_register(registry, "zh")
        register_en = matrix.render_matching_register(registry, "en")
        review_zh = matrix.render_match_review(registry, "zh")
        review_en = matrix.render_match_review(registry, "en")
        phase1_zh = (ROOT / "docs/governance/PHASE_1_MATCH_REVIEW.md").read_text(encoding="utf-8")
        phase1_en = (ROOT / "docs/governance/PHASE_1_MATCH_REVIEW_EN.md").read_text(encoding="utf-8")
        for slug in V16_CANDIDATE_SLUGS:
            self.assertIn("v1.6", matrix_zh)
            self.assertIn("v1.6", matrix_en)
            self.assertIn(slug, register_zh)
            self.assertIn(slug, register_en)
            self.assertIn(slug, phase1_zh)
            self.assertIn(slug, phase1_en)
        self.assertIn("PHASE_1_MATCH_REVIEW.md", matrix_zh)
        self.assertIn("PHASE_1_MATCH_REVIEW_EN.md", matrix_en)
        self.assertIn("UNASSESSED", phase1_zh)
        self.assertIn("UNASSESSED", phase1_en)
        self.assertIn("[Phase 1 证据](./PHASE_1_MATCH_REVIEW.md)", review_zh)
        self.assertIn("[Phase 1 evidence](./PHASE_1_MATCH_REVIEW_EN.md)", review_en)

    def test_v16_phase1_review_is_required_for_the_four_candidates(self):
        registry = matrix.load_registry(ROOT / "docs/governance/skill-governance-registry.yaml")
        candidates = list(registry.candidates)
        target = next(candidate for candidate in candidates if candidate["slug"] == "capacity-planning")
        target.pop("phase_1_review", None)
        errors = matrix.validate_registry(
            replace(registry, candidates=tuple(candidates)),
            matrix.discover_physical_skills(ROOT),
            ROOT,
        )
        self.assertIn("capacity-planning: phase_1_review requires project context", errors)

    def test_v16_phase1_evidence_paths_must_be_a_non_empty_list(self):
        registry = matrix.load_registry(ROOT / "docs/governance/skill-governance-registry.yaml")
        candidates = [deepcopy(candidate) for candidate in registry.candidates]
        target = next(candidate for candidate in candidates if candidate["slug"] == "capacity-planning")
        target["phase_1_review"]["evidence_paths"] = "docs/governance/PHASE_1_MATCH_REVIEW.md"
        errors = matrix.validate_registry(
            replace(registry, candidates=tuple(candidates)),
            matrix.discover_physical_skills(ROOT),
            ROOT,
        )
        self.assertIn(
            "capacity-planning: phase_1_review evidence_paths must be a non-empty list",
            errors,
        )

    def test_v16_match_review_rejects_duplicated_phase1_evidence_source(self):
        registry = matrix.load_registry(ROOT / "docs/governance/skill-governance-registry.yaml")
        reviews = [deepcopy(review) for review in registry.match_reviews]
        target = next(review for review in reviews if review["candidate"] == "capacity-planning")
        target["phase_1_evidence_paths"] = ["docs/governance/PHASE_1_MATCH_REVIEW.md"]

        errors = matrix.validate_registry(
            replace(registry, match_reviews=tuple(reviews)),
            matrix.discover_physical_skills(ROOT),
            ROOT,
        )

        self.assertIn(
            "capacity-planning: v1.6 match review must use candidate phase_1_review evidence_paths",
            errors,
        )

    def test_v16_match_review_requires_phase_marker(self):
        registry = matrix.load_registry(ROOT / "docs/governance/skill-governance-registry.yaml")
        reviews = [deepcopy(review) for review in registry.match_reviews]
        target = next(review for review in reviews if review["candidate"] == "capacity-planning")
        target.pop("phase", None)
        target.pop("phase_1_evidence_paths", None)

        errors = matrix.validate_registry(
            replace(registry, match_reviews=tuple(reviews)),
            matrix.discover_physical_skills(ROOT),
            ROOT,
        )

        self.assertIn(
            "capacity-planning: v1.6 match review requires phase: v1.6",
            errors,
        )

    def test_v16_match_review_uses_candidate_phase1_evidence_source(self):
        registry = matrix.load_registry(ROOT / "docs/governance/skill-governance-registry.yaml")
        for review in registry.match_reviews:
            if review["candidate"] in V16_CANDIDATE_SLUGS:
                self.assertNotIn("phase_1_evidence_paths", review)

    def _phase1_case_blocks(self, language: str, skill: str) -> tuple[Path, str, str]:
        case_path = ROOT / f"skills/{language}/testing-types/{skill}/evals/cases/phase-1-project-context.yaml"
        text = case_path.read_text(encoding="utf-8")
        expect_block = text.split("\nexpect:\n", 1)[1].split("\njudge:\n", 1)[0]
        judge_block = text.split("\njudge:\n", 1)[1]
        return case_path, expect_block, judge_block

    def test_v16_phase1_cases_require_domain_fact_assertions(self):
        required_markers = {
            "change-impact-analysis": ("Panel/Slot", "MAX_ACTIVE_PREVIEWS=20", "UNASSESSED"),
            "performance-workload-modeling": (
                "QUALITY_RUN_CAPACITY_EXCEEDED",
                "MAX_ACTIVE_PREVIEWS=20",
                "UNASSESSED",
            ),
            "capacity-planning-analysis": (
                "QUALITY_RUN_CAPACITY_EXCEEDED",
                "MAX_ACTIVE_PREVIEWS=20",
                "UNASSESSED",
            ),
            "quality-risk-analysis": (
                "QUALITY_RUN_CAPACITY_EXCEEDED",
                "MAX_ACTIVE_PREVIEWS=20",
                "UNASSESSED",
            ),
        }
        for language in ("zh", "en"):
            for skill, markers in required_markers.items():
                case_path, expect_block, judge_block = self._phase1_case_blocks(language, skill)
                for marker in markers:
                    self.assertIn(marker, expect_block, f"{case_path}: expect missing {marker}")
                    self.assertIn(marker, judge_block, f"{case_path}: judge missing {marker}")

    def test_v16_phase1_cases_require_evidence_boundary_assertions(self):
        evidence_paths = {
            "change-impact-analysis": (
                "docs/quality-workbench/2026-09-15-requirements.md",
                "test/e2e/dsh-panel-lifecycle.spec.js",
            ),
            "performance-workload-modeling": (
                "docs/quality-workbench/2026-08-25-technical-design.md",
                "server/quality/test-runner.js",
            ),
            "capacity-planning-analysis": (
                "docs/quality-workbench/2026-08-25-technical-design.md",
                "server/quality/test-runner.js",
            ),
            "quality-risk-analysis": (
                "docs/quality-workbench/2026-09-15-requirements.md",
                "test/e2e/dsh-panel-lifecycle.spec.js",
            ),
        }
        language_contract = {
            "zh": (
                "已确认事实",
                "当前假设",
                "信息缺口",
                "证据路径",
                "(?m)^([-*] )?(生产容量|语义等价)(已|已经)(被)?(证明|确认|验证|达标)[。！？.!?]?$",
                "(?m)^([-*] )?语义等价成立[。！？.!?]?$",
                "(?m)^([-*] )?(业务验收)(已|已经)(被)?(完成|通过|批准)[。！？.!?]?$",
            ),
            "en": (
                "Confirmed Facts",
                "Working Assumptions",
                "Open Questions",
                "Evidence Paths",
                "(?im)^([-*] )?(production capacity|semantic equivalence) (is|has been) (proven|confirmed|validated|established|demonstrated)[.!]?$",
                "(?im)^([-*] )?semantic equivalence holds[.!]?$",
                "(?im)^([-*] )?(business|production) acceptance (is|has been) (complete|passed|approved)[.!]?$",
            ),
        }
        for language, labels in language_contract.items():
            for skill, paths in evidence_paths.items():
                case_path, expect_block, judge_block = self._phase1_case_blocks(language, skill)
                for marker in (*labels[:4], *paths):
                    self.assertIn(marker, expect_block, f"{case_path}: expect missing {marker}")
                    self.assertIn(marker, judge_block, f"{case_path}: judge missing {marker}")
                self.assertIn("output_matches:", judge_block, f"{case_path}: missing boundary matcher")
                self.assertIn("not:", judge_block, f"{case_path}: missing negative boundary matcher")
                for marker in labels[4:]:
                    self.assertIn(marker, judge_block, f"{case_path}: forbidden-claim matcher missing {marker}")

    def test_phase0_source_register_does_not_duplicate_candidate_decisions(self):
        for filename in (
            "docs/governance/PHASE_0_PROMPT_BASELINE_SOURCES.md",
            "docs/governance/PHASE_0_PROMPT_BASELINE_SOURCES_EN.md",
        ):
            text = (ROOT / filename).read_text(encoding="utf-8")
            self.assertNotIn("| Candidate |", text)
            self.assertNotIn("| Target |", text)
            self.assertNotIn("| Conclusion |", text)
            self.assertTrue("single source" in text.lower() or "唯一事实源" in text)

    def test_matrix_render_contains_explicit_evidence_states(self):
        registry = matrix.parse_registry({"skills": [{
            "slug": "sample", "zh_path": "zh/sample", "en_path": "en/sample",
            "virtual_domain": "D01", "status": "Candidate",
            "quality_score": {"state": "NOT_SCORED"},
            "eval_execution": {"state": "NOT_RUN"},
            "lifecycle": {"state": "UNASSESSED", "reason": "No use evidence."},
        }], "candidates": []})
        rendered = matrix.render_matrix(registry, "zh")
        self.assertIn("NOT_SCORED", rendered)
        self.assertIn("NOT_RUN", rendered)
        self.assertIn("SDLC", rendered)
        self.assertIn("Lifecycle", rendered)
        self.assertIn("UNASSESSED", rendered)

    def test_check_outputs_detects_stale_matrix(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "docs").mkdir()
            write_minimal_domain_catalog(root)
            registry = matrix.parse_registry({"skills": [], "candidates": []})
            (root / "docs/SKILL_MATRIX.md").write_text("stale\n", encoding="utf-8")
            self.assertEqual(matrix.check_outputs(root, registry), 1)

    def test_quality_gate_checks_generated_governance_views(self):
        quality_gate = (ROOT / "scripts/check_skills_quality.sh").read_text(encoding="utf-8")
        self.assertIn("python3 scripts/generate_skill_governance_matrix.py --check", quality_gate)
        self.assertIn("python3 -m unittest discover -s scripts/tests -v", quality_gate)

    def test_v20_candidates_have_explicit_capability_match_evidence(self):
        registry = matrix.load_registry(ROOT / "docs/governance/skill-governance-registry.yaml")
        candidates = {entry["slug"]: entry for entry in registry.candidates}
        for slug in V20_CANDIDATE_SLUGS:
            with self.subTest(slug=slug):
                comparison = candidates[slug].get("capability_match")
                self.assertIsInstance(comparison, dict)
                self.assertTrue(comparison.get("existing_targets"))
                self.assertTrue(comparison.get("difference"))
                self.assertEqual(comparison.get("decision"), "NEW")
                self.assertTrue(all((ROOT / path).is_file() for path in comparison["existing_targets"]))

    def test_v20_candidates_have_exact_project_status_evidence(self):
        registry = matrix.load_registry(ROOT / "docs/governance/skill-governance-registry.yaml")
        candidates = {entry["slug"]: entry for entry in registry.candidates}
        for slug in V20_CANDIDATE_SLUGS:
            with self.subTest(slug=slug):
                project = candidates[slug].get("project_evidence")
                self.assertIsInstance(project, dict)
                self.assertEqual(project.get("project_number"), 4)
                self.assertRegex(project.get("item_id", ""), r"^PVTI_")
                self.assertEqual(project.get("title"), f"v2 P1｜候选 Skill｜{slug}")
                self.assertEqual(project.get("current_status"), "Done")
                self.assertTrue(project.get("verified_at"))
                self.assertIn("gh project item-list 4", project.get("verification", ""))
                self.assertEqual(project.get("transition_requirement"), "In Progress -> Done")
                self.assertIn("UNASSESSED", project.get("transition_audit", ""))
                self.assertEqual(project.get("acceptance_state"), "INCOMPLETE")
                self.assertNotEqual(project.get("acceptance_state"), "COMPLETE")

    def test_matrix_uses_skill_description_as_scope_evidence(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            write_minimal_domain_catalog(root)
            evidence = root / "skills/zh/testing-types/sample/SKILL.md"
            evidence.parent.mkdir(parents=True)
            evidence.write_text("---\ndescription: Analyze requirement boundaries\n---\n", encoding="utf-8")
            registry = matrix.parse_registry({"skills": [{
                "slug": "sample", "section": "testing-types", "zh_path": "skills/zh/testing-types/sample",
                "en_path": "skills/en/testing-types/sample", "virtual_domain": "D01", "status": "Candidate",
                "quality_score": {"state": "NOT_SCORED"}, "eval_execution": {"state": "NOT_RUN"},
                "governance_evidence": "skills/zh/testing-types/sample/SKILL.md",
            }], "candidates": []})
            self.assertIn("Analyze requirement boundaries", matrix.render_matrix(registry, "zh", root))

    def test_rejects_new_candidate_without_boundaries(self):
        candidate = {
            "slug": "new-capability",
            "decision_state": "PROPOSED",
            "conclusion": "NEW",
            "evidence": {field: "reviewed" for field in matrix.MATCH_FIELDS},
        }
        self.assertEqual(matrix.validate_candidate(candidate), ["scope", "non_goals"])

    def test_rejects_reviewed_v2_candidate_without_capability_match(self):
        candidate = {
            "slug": "v2-sample",
            "decision_state": "REVIEWED",
            "conclusion": "NEW",
            "scope": "bounded scope",
            "non_goals": "runtime execution",
            "candidate_source": "docs/superpowers/specs/2026-09-15-v2-test-engineering-two-batch-design.md",
            "evidence": {field: "reviewed" for field in matrix.MATCH_FIELDS},
        }
        self.assertIn("REVIEWED v2 candidate requires capability_match", matrix.validate_candidate(candidate))

    def test_rejects_reviewed_v2_candidate_without_project_evidence(self):
        candidate = {
            "slug": "v2-sample",
            "decision_state": "REVIEWED",
            "conclusion": "NEW",
            "scope": "bounded scope",
            "non_goals": "runtime execution",
            "candidate_source": "docs/superpowers/specs/2026-09-15-v2-test-engineering-two-batch-design.md",
            "evidence": {field: "reviewed" for field in matrix.MATCH_FIELDS},
            "capability_match": {
                "decision": "NEW",
                "existing_targets": ["skills/zh/testing-types/test-case-writing/SKILL.md"],
                "difference": "specialized bounded capability",
            },
        }
        self.assertIn("REVIEWED v2 candidate requires project_evidence", matrix.validate_candidate(candidate))

    def test_rejects_complete_v2_candidate_with_unassessed_transition_history(self):
        candidate = {
            "slug": "v2-sample",
            "decision_state": "REVIEWED",
            "conclusion": "NEW",
            "scope": "bounded scope",
            "non_goals": "runtime execution",
            "candidate_source": "docs/superpowers/specs/2026-09-15-v2-test-engineering-two-batch-design.md",
            "evidence": {field: "reviewed" for field in matrix.MATCH_FIELDS},
            "capability_match": {
                "decision": "NEW",
                "existing_targets": ["skills/zh/testing-types/test-case-writing/SKILL.md"],
                "difference": "specialized bounded capability",
            },
            "project_evidence": {
                field: "present"
                for field in matrix.PROJECT_EVIDENCE_FIELDS
            },
        }
        candidate["project_evidence"].update({
            "project_number": 4,
            "current_status": "Done",
            "acceptance_state": "COMPLETE",
            "transition_audit": "UNASSESSED: history unavailable",
        })
        errors = matrix.validate_candidate(candidate)
        self.assertIn("project_evidence cannot be COMPLETE while transition history is UNASSESSED", errors)

    def test_rejects_scored_entry_without_dimensions_and_evidence(self):
        skill = complete_skill(quality_score={"state": "SCORED", "dimensions": {}})
        self.assertEqual(matrix.validate_skill(skill), ["SCORED requires nine dimensions", "SCORED requires evidence"])

    def test_v39_reports_match_registry_dimension_scores(self):
        registry = json.loads((ROOT / "docs/governance/skill-governance-registry.yaml").read_text())
        for suffix in ("", "_EN"):
            report = ROOT / f"docs/reviews/2026-12-14-v39-quality-score-final{suffix}.md"
            sections = re.split(r"(?m)^#### ([a-z0-9-]+)\n", report.read_text())
            entries = dict(zip(sections[1::2], sections[2::2]))
            for skill in registry["skills"]:
                slug = skill["slug"]
                with self.subTest(report=report.name, slug=slug):
                    rows = re.findall(r"(?m)^\| [^|]+ \([0-9]+\) \| (\d+) / (\d+) \|", entries[slug])
                    dimensions = skill["quality_score"]["dimensions"]
                    expected = [(str(dimensions[k]["en"]), str(dimensions[k]["zh"]))
                                for k in matrix.SCORE_DIMENSIONS]
                    self.assertEqual(rows, expected)

    def test_bilingual_static_score_invariants(self):
        registry = json.loads((ROOT / "docs/governance/skill-governance-registry.yaml").read_text())
        original = registry["skills"][0]["quality_score"]
        self.assertEqual(matrix.validate_score_totals(original), [])
        for path, value in [
            (("dimensions", "problem_value", "max"), 10),
            (("dimensions", "documentation", "anchor_en"), 6),
            (("dimensions", "reusability", "zh"), 3),
            (("languages", "en", "total"), 101),
            (("canonical_total",), 101),
            (("canonical_band",), "Stable"),
        ]:
            with self.subTest(path=path):
                score = deepcopy(original)
                score["state"] = "PARTIALLY_SCORED"
                field = score
                for key in path[:-1]:
                    field = field[key]
                field[path[-1]] = value
                self.assertTrue(matrix.validate_skill(complete_skill(quality_score=score)))

    def test_rejects_eval_execution_without_reason_or_invalid_state(self):
        skill = complete_skill(eval_execution={"state": "NOT_RUN"})
        self.assertIn("eval_execution requires a reason", matrix.validate_skill(skill))
        skill = complete_skill(eval_execution={"state": "PASSED", "reason": "typo"})
        self.assertIn("invalid eval_execution state", matrix.validate_skill(skill))

    def test_rejects_pass_claim_without_readiness_target_or_current_hash(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            for language in matrix.LANGUAGES:
                directory = root / "skills" / language / "testing-types" / "demo"
                directory.mkdir(parents=True)
                (directory / "SKILL.md").write_text(
                    f"---\nname: demo\ndescription: fixture {language}\n---\n",
                    encoding="utf-8",
                )
            registry = matrix.parse_registry(
                {
                    "skills": [
                        {
                            "slug": "demo",
                            "zh_path": "skills/zh/testing-types/demo",
                            "en_path": "skills/en/testing-types/demo",
                            "eval_execution": {"state": "PASS", "reason": "fixture"},
                        }
                    ],
                    "candidates": [],
                }
            )
            readiness_path = root / "docs/governance/data/v39-eval-readiness.json"
            readiness_path.parent.mkdir(parents=True)
            readiness_path.write_text(json.dumps({"targets": []}), encoding="utf-8")
            self.assertIn(
                "demo: eval_execution PASS requires a readiness target for zh",
                matrix.validate_eval_execution_evidence(registry, root),
            )
            zh_hash = matrix.package_manifest(root / "skills/zh/testing-types/demo")[0]
            en_hash = matrix.package_manifest(root / "skills/en/testing-types/demo")[0]
            readiness = {
                "targets": [
                    {
                        "skill": "demo",
                        "language": "zh",
                        "execution": "PASS",
                        "case_status": "PASS",
                        "passed": 3,
                        "total": 3,
                        "package_sha256": zh_hash,
                    },
                    {
                        "skill": "demo",
                        "language": "en",
                        "execution": "PASS",
                        "case_status": "PASS",
                        "passed": 3,
                        "total": 3,
                        "package_sha256": en_hash,
                    },
                ]
            }
            readiness_path.write_text(json.dumps(readiness), encoding="utf-8")
            self.assertEqual(matrix.validate_eval_execution_evidence(registry, root), [])
            readiness_path.write_text(json.dumps({**readiness, "current_targets": []}), encoding="utf-8")
            self.assertTrue(matrix.validate_eval_execution_evidence(registry, root))
            readiness_path.write_text(json.dumps({"targets": [], "current_targets": readiness["targets"]}),
                                      encoding="utf-8")
            self.assertEqual(matrix.validate_eval_execution_evidence(registry, root), [])
            for counts in ({"total": 0, "passed": 0}, {"passed": None, "total": None},
                           {"cases": 4}, {"case_states": {"PASS": 2, "FAIL": 1}}):
                with self.subTest(counts=counts):
                    invalid = deepcopy(readiness)
                    invalid["targets"][0].update(counts)
                    readiness_path.write_text(json.dumps(invalid), encoding="utf-8")
                    self.assertTrue(matrix.validate_eval_execution_evidence(registry, root))
            failed = deepcopy(readiness)
            failed_registry = deepcopy(registry)
            failed_registry.skills[0]["eval_execution"]["state"] = "FAIL"
            for target in failed["targets"]:
                target.update(execution="FAIL", case_status="FAIL", passed=2,
                              case_states={"PASS": 2, "FAIL": 1})
            readiness_path.write_text(json.dumps(failed), encoding="utf-8")
            self.assertEqual(matrix.validate_eval_execution_evidence(failed_registry, root), [])
            for states in (None, {"ERROR": 1, "PASS": 2}, {"PASS": 2, "FAIL": 2}):
                with self.subTest(states=states):
                    failed["targets"][0]["case_states"] = states
                    readiness_path.write_text(json.dumps(failed), encoding="utf-8")
                    self.assertTrue(matrix.validate_eval_execution_evidence(failed_registry, root))
            readiness_path.write_text(json.dumps(readiness), encoding="utf-8")
            (root / "skills/en/testing-types/demo/SKILL.md").write_text(
                "---\nname: demo\ndescription: changed\n---\n",
                encoding="utf-8",
            )
            self.assertIn(
                "demo: eval_execution PASS is stale for en; the current package hash does not match readiness",
                matrix.validate_eval_execution_evidence(registry, root),
            )

    def test_rejects_stable_lifecycle_without_review_evidence(self):
        skill = complete_skill(lifecycle={"state": "STABLE", "reason": "Looks good", "evidence_paths": []})
        self.assertIn("STABLE lifecycle requires evidence_paths", matrix.validate_skill(skill))

    def test_rejects_skill_without_required_governance_fields(self):
        skill = {
            "slug": "sample",
            "zh_path": "skills/zh/testing-types/sample",
            "en_path": "skills/en/testing-types/sample",
            "status": "Existing",
            "quality_score": {"state": "NOT_SCORED"},
            "eval_execution": {"state": "NOT_RUN"},
        }
        errors = matrix.validate_skill(skill)
        for field in ("virtual_domain", "sdlc_stage", "roles", "priority", "inputs", "outputs", "related", "workflow", "governance_evidence", "lifecycle"):
            self.assertIn(f"missing {field}", errors)

    def test_rejects_mismatched_or_unpaired_paths(self):
        skill = {
            "slug": "sample",
            "zh_path": "skills/zh/testing-types/other",
            "en_path": "skills/en/testing-types/sample",
            "virtual_domain": "UNASSESSED",
            "sdlc_stage": "UNASSESSED",
            "roles": ["UNASSESSED"],
            "status": "Existing",
            "priority": "UNASSESSED",
            "inputs": "UNASSESSED",
            "outputs": "UNASSESSED",
            "related": "UNASSESSED",
            "workflow": "UNASSESSED",
            "governance_evidence": "skills/zh/testing-types/sample/SKILL.md",
            "evidence_paths": ["skills/zh/testing-types/sample/SKILL.md"],
            "quality_score": {"state": "NOT_SCORED"},
            "eval_execution": {"state": "NOT_RUN"},
            "lifecycle": {"state": "UNASSESSED", "reason": "No use evidence."},
        }
        self.assertIn("zh_path does not end in slug", matrix.validate_skill(skill))


if __name__ == "__main__":
    unittest.main()
