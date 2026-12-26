import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INVENTORY_PATH = ROOT / "data" / "lovable-template-inventory.json"


class LovableTemplateInventoryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.inventory = json.loads(INVENTORY_PATH.read_text(encoding="utf-8"))

    def test_sitemap_coverage_counts_match_inventory(self):
        coverage = self.inventory["coverage"]
        self.assertEqual(coverage["sitemap_entries"], 250)
        self.assertEqual(coverage["template_detail_routes"], 227)
        self.assertEqual(coverage["category_routes"], 23)
        self.assertEqual(coverage["unique_paths"], 250)
        self.assertEqual(len(self.inventory["templates"]), 227)
        self.assertEqual(len(self.inventory["categories"]), 23)

    def test_template_ids_and_paths_are_unique(self):
        templates = self.inventory["templates"]
        ids = [item["template_id"] for item in templates]
        paths = [item["path"] for item in templates]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(len(paths), len(set(paths)))

    def test_template_route_metadata_is_consistent(self):
        for item in self.inventory["templates"]:
            parts = item["path"].strip("/").split("/")
            self.assertEqual(len(parts), 4, item["path"])
            self.assertEqual(parts[0], "templates", item["path"])
            self.assertIn(parts[1], ("apps", "websites"), item["path"])
            self.assertEqual(item["area"], parts[1])
            self.assertEqual(item["subcategory"], parts[2])
            self.assertEqual(item["template_id"], parts[3])
            self.assertEqual(item["template_type"], "app" if parts[1] == "apps" else "website")
            self.assertEqual(item["url"], "https://lovable.dev" + item["path"])
            self.assertEqual(item["source_state"], "SITEMAP_ENTRY_CAPTURED")
            self.assertEqual(item["source_code_state"], "NOT_VERIFIED")
            self.assertEqual(item["license_state"], "NOT_REVIEWED")

    def test_detail_audits_reference_templates_and_keep_unverified_states(self):
        audits = self.inventory["detail_audits"]
        template_ids = {item["template_id"] for item in self.inventory["templates"]}
        self.assertEqual(len(audits), 20)
        audited_ids = [item["template_id"] for item in audits]
        self.assertEqual(len(audited_ids), len(set(audited_ids)))
        for audit in audits:
            self.assertIn(audit["template_id"], template_ids)
            self.assertEqual(audit["review_state"], "DESCRIPTION_REVIEWED")
            self.assertEqual(audit["source_code_state"], "NOT_VERIFIED")
            self.assertEqual(audit["license_state"], "NOT_REVIEWED")
            self.assertEqual(audit["runtime_test_state"], "NOT_RUN")
            self.assertTrue(audit["detail_url"].startswith("https://lovable.dev/templates/"))

    def test_category_routes_are_unique_and_distinct_from_template_routes(self):
        categories = self.inventory["categories"]
        paths = [item["path"] for item in categories]
        template_paths = {item["path"] for item in self.inventory["templates"]}
        self.assertEqual(len(paths), len(set(paths)))
        self.assertFalse(set(paths) & template_paths)
        self.assertEqual(len(paths), 23)


if __name__ == "__main__":
    unittest.main()
