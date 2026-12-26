import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INVENTORY_PATH = ROOT / "data" / "vercel-template-gallery-inventory.json"


class VercelTemplateInventoryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.inventory = json.loads(INVENTORY_PATH.read_text(encoding="utf-8"))

    def test_partial_gallery_snapshot_counts(self):
        coverage = self.inventory["coverage"]
        self.assertEqual(coverage["pages_enumerated"], 28)
        self.assertEqual(coverage["template_routes_observed"], 336)
        self.assertEqual(coverage["unique_template_routes"], 336)
        self.assertEqual(coverage["detail_pages_fetched"], 0)
        self.assertEqual(coverage["license_reviews_completed"], 0)
        self.assertEqual(coverage["next_page"], 29)

    def test_page_routes_and_forward_pagination(self):
        pages = self.inventory["pages"]
        self.assertEqual(len(pages), 28)
        self.assertEqual([p["page"] for p in pages], list(range(1, 29)))
        for page in pages:
            self.assertEqual(len(page["template_routes"]), 12)
            self.assertTrue(all(url.startswith("https://vercel.com/templates/") for url in page["template_routes"]))
        self.assertEqual(pages[-1]["forward_page"], 29)

    def test_template_routes_are_unique_and_unverified(self):
        templates = self.inventory["templates"]
        self.assertEqual(len(templates), 336)
        urls = [item["url"] for item in templates]
        ids = [item["template_id"] for item in templates]
        self.assertEqual(len(urls), len(set(urls)))
        self.assertEqual(len(ids), len(set(ids)))
        for item in templates:
            self.assertEqual(item["url"], "https://vercel.com" + item["path"])
            self.assertEqual(item["source_state"], "GALLERY_ROUTE_CAPTURED")
            self.assertEqual(item["source_code_state"], "NOT_VERIFIED")
            self.assertEqual(item["license_state"], "NOT_REVIEWED")


if __name__ == "__main__":
    unittest.main()
