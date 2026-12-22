"""Regression tests for semantic identity and relationship auditing."""
from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "validate_semantic_integrity",
    ROOT / "tools" / "validate_semantic_integrity.py",
)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)


def record(identifier: str, name: str, aliases: tuple[str, ...] = (),
           relations: str = "", path: str = "concept.md") -> SimpleNamespace:
    return SimpleNamespace(
        id=identifier, canonical_name=name, aliases=aliases,
        body="## Relationships\n" + relations,
        source_file=path,
    )


class SemanticIntegrityTests(unittest.TestCase):
    def test_valid_typed_relation_resolves_by_canonical_name(self):
        report = MODULE.audit_records(
            [record("EKTA-CON-000001", "Runtime", relations="- IMPLEMENTS: Scheduler"),
             record("EKTA-CON-000002", "Scheduler")],
            {"IMPLEMENTS"},
        )
        self.assertEqual(report["resolved_edge_count"], 1)
        self.assertEqual(report["errors"], [])


    def test_relation_target_resolves_by_stable_id(self):
        report = MODULE.audit_records(
            [record("EKTA-CON-000001", "Runtime", relations="- DEPENDS_ON: EKTA-CON-000002"),
             record("EKTA-CON-000002", "Scheduler")],
            {"DEPENDS_ON"},
        )
        self.assertEqual(report["resolved_edge_count"], 1)
        self.assertEqual(report["unresolved_edge_count"], 0)

    def test_unknown_predicate_is_an_error(self):
        report = MODULE.audit_records(
            [record("EKTA-CON-000001", "Runtime", relations="- OWNS: Scheduler"),
             record("EKTA-CON-000002", "Scheduler")],
            {"IMPLEMENTS"},
        )
        self.assertEqual(report["invalid_predicate_count"], 1)
        self.assertEqual(report["errors"][0]["code"], "UNKNOWN_RELATION_PREDICATE")

    def test_invalid_predicate_and_unresolved_target_are_reported_independently(self):
        report = MODULE.audit_records(
            [record("EKTA-CON-000001", "Runtime", relations="- UNKNOWN_RELATION: Missing Engine")],
            {"IMPLEMENTS"},
        )
        self.assertEqual(report["invalid_predicate_count"], 1)
        self.assertEqual(report["unresolved_edge_count"], 1)
        codes = {item["code"] for item in report["errors"] + report["warnings"]}
        self.assertIn("UNKNOWN_RELATION_PREDICATE", codes)
        self.assertIn("UNRESOLVED_RELATION_TARGET", codes)

    def test_unresolved_target_is_visible_without_false_promotion(self):
        report = MODULE.audit_records(
            [record("EKTA-CON-000001", "Runtime", relations="- DEPENDS_ON: Missing Engine")],
            {"DEPENDS_ON"},
        )
        self.assertEqual(report["unresolved_edge_count"], 1)
        self.assertEqual(report["result"], "FAIL")

    def test_contextual_dependencies_are_not_graph_edges(self):
        body = "## Contextual dependencies\n- USES: scheduler and resource manager"
        self.assertEqual(MODULE.extract_relationships(body), [])

    def test_ambiguous_alias_is_reported(self):
        report = MODULE.audit_records(
            [record("EKTA-CON-000001", "Runtime", aliases=("Execution Core",)),
             record("EKTA-CON-000002", "Scheduler", aliases=("Execution Core",),
                    relations="- USES: Execution Core")],
            {"USES"},
        )
        self.assertEqual(report["ambiguous_label_count"], 1)
        self.assertEqual(report["ambiguous_edge_count"], 1)
        self.assertEqual(report["result"], "FAIL")

    def test_duplicate_identity_is_an_error(self):
        report = MODULE.audit_records(
            [record("EKTA-CON-000001", "Runtime", path="a.md"),
             record("EKTA-CON-000001", "Scheduler", path="b.md")],
            set(),
        )
        self.assertEqual(report["result"], "FAIL")
        self.assertEqual(report["errors"][0]["code"], "DUPLICATE_OR_EMPTY_CONCEPT_ID")

    def test_unicode_and_whitespace_variants_share_comparison_key(self):
        self.assertEqual(MODULE.semantic_key("  كيان  "), MODULE.semantic_key("کیان"))
        self.assertEqual(MODULE.semantic_key("كِتاب"), MODULE.semantic_key("کتاب"))


if __name__ == "__main__":
    unittest.main()
