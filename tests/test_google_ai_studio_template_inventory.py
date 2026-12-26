import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INVENTORY_PATH = ROOT / "data" / "google-ai-studio-template-inventory.json"


class GoogleAIStudioTemplateInventoryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.inventory = json.loads(INVENTORY_PATH.read_text(encoding="utf-8"))

    def test_gallery_route_counts_and_unique_ids(self):
        coverage = self.inventory["coverage"]
        self.assertEqual(coverage["category_routes"], 6)
        self.assertEqual(coverage["template_detail_routes"], 25)
        self.assertEqual(coverage["total_routes"], 31)
        urls = [item["url"] for item in self.inventory["templates"]]
        ids = [item["template_id"] for item in self.inventory["templates"]]
        self.assertEqual(len(urls), len(set(urls)))
        self.assertEqual(len(ids), len(set(ids)))
        self.assertTrue(all(url.startswith("https://aistudio.google.com/templates/") for url in urls))

    def test_detail_reviews_are_browser_first_prototypes(self):
        reviews = self.inventory["detail_reviews"]
        self.assertEqual(len(reviews), 5)
        for review in reviews:
            self.assertEqual(review["backend_state"], "BROWSER_ONLY_NO_CONNECTED_BACKEND")
            self.assertIn("browser", review["persistence"])
        self.assertEqual(self.inventory["coverage"]["backend_integrations_verified"], 0)

    def test_source_and_license_states_are_not_overstated(self):
        coverage = self.inventory["coverage"]
        self.assertEqual(coverage["source_archives_acquired"], 0)
        self.assertEqual(coverage["licenses_reviewed"], 0)
        self.assertIn("did not execute a download", self.inventory["capability_evidence"])
        self.assertIn("not production-ready SaaS systems", self.inventory["engineering_boundary"])


if __name__ == "__main__":
    unittest.main()
