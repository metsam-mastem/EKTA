import unittest
from pathlib import Path
import sys
import json

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime"))

from fastapi.testclient import TestClient
from ekta_runtime.api import app


class InventionFactoryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.client = TestClient(app)

    def test_inventions_page_is_served(self):
        response = self.client.get("/inventions")
        self.assertEqual(response.status_code, 200)
        self.assertIn("INVENTION FACTORY", response.text)

    def test_inventions_assets_are_served(self):
        for path, marker in (("/assets/inventions.css", ".product-grid"),
                             ("/assets/inventions.js", "/api/v1/inventions/catalog")):
            response = self.client.get(path)
            self.assertEqual(response.status_code, 200)
            self.assertIn(marker, response.text)

    def test_catalog_is_schema_validated_read_only_projection(self):
        response = self.client.get("/api/v1/inventions/catalog")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data["status"], "PROPOSED")
        expected = json.loads((ROOT / "data/inventions/catalog.json").read_text(encoding="utf-8"))
        self.assertEqual(len(data["records"]), len(expected["records"]))
        self.assertTrue(all(item["id"].startswith("IF-") for item in data["records"]))

    def test_existing_world_and_overview_routes_remain_available(self):
        self.assertEqual(self.client.get("/world").status_code, 200)
        self.assertEqual(self.client.get("/api/v1/world/manifest").status_code, 200)
        self.assertEqual(self.client.get("/api/v1/overview").status_code, 200)


if __name__ == "__main__":
    unittest.main()
