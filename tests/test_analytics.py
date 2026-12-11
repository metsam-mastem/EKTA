import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime"))

from ekta_runtime.analytics import _label_key, _tracked_file_inventory, analyze_repository
from ekta_runtime.processing import ProcessingEngineRegistry


class RepositoryAnalyticsTests(unittest.TestCase):
    def test_repository_analytics_reports_registry_and_projection_counts(self):
        report = analyze_repository(ROOT, "test-revision")
        self.assertEqual(report["source_revision"], "test-revision")
        self.assertEqual(report["taxonomy"]["territory_count"], 26)
        self.assertEqual(report["taxonomy"]["domain_count"], 28)
        self.assertEqual(report["taxonomy"]["layer_count"], 10)
        self.assertEqual(report["taxonomy"]["knowledge_type_count"], 30)
        self.assertEqual(report["taxonomy"]["domains_without_territory"], [])
        self.assertEqual(report["summary"]["unmapped_domain_count"], 0)
        self.assertEqual(
            report["summary"]["graph_node_count"],
            report["summary"]["concept_count"],
        )
        self.assertIn("ambiguous_edge_count", report["graph_integrity"])
        self.assertIn("alias_collisions", report["graph_integrity"])
        self.assertIn("coverage_note", report["document_coverage"])
        self.assertEqual(report["repository_inventory"]["method"], "git_ls_files")
        self.assertGreater(report["repository_inventory"]["file_count"], 0)
        self.assertGreater(report["repository_inventory"]["path_count"], 0)
        self.assertEqual(report["repository_inventory"]["missing_worktree_file_count"], 0)
        self.assertGreaterEqual(report["repository_inventory"]["tracked_directory_path_count"], 1)
        self.assertEqual(
            report["repository_inventory"]["path_count"],
            report["repository_inventory"]["file_count"]
            + report["repository_inventory"]["tracked_directory_path_count"],
        )
        self.assertGreater(report["summary"]["tracked_file_count"], 0)
        self.assertIn("edge_resolution_rate", report["graph_integrity"])
        self.assertIn("concept_domain_classification_rate", report["taxonomy"])
        analytics_engine = ProcessingEngineRegistry(ROOT).get_engine("EKTA-ENG-ANALYTICS")
        self.assertEqual(analytics_engine["implementation"]["status"], "PARTIAL")
        self.assertIn("runtime/ekta_runtime/analytics.py", analytics_engine["implementation"]["modules"])


    def test_inventory_fallback_has_a_stable_unavailable_shape(self):
        with tempfile.TemporaryDirectory() as temporary:
            inventory = _tracked_file_inventory(Path(temporary))
        self.assertEqual(inventory["status"], "UNAVAILABLE")
        self.assertIsNone(inventory["path_count"])
        self.assertIsNone(inventory["tracked_directory_path_count"])
        self.assertIsNone(inventory["missing_worktree_file_count"])

    def test_analytics_alias_key_uses_shared_unicode_identity_policy(self):
        self.assertEqual(_label_key("كيبورد"), _label_key("کیبورد"))
        self.assertEqual(_label_key("  ＥＫＴＡ  "), _label_key("ekta"))


if __name__ == "__main__":
    unittest.main()
