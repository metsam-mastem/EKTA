import unittest
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime"))

from fastapi.testclient import TestClient
from ekta_runtime.api import app


class EKTAWorldTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.client = TestClient(app)

    def test_world_page_is_served(self):
        response = self.client.get("/world")
        self.assertEqual(response.status_code, 200)
        self.assertIn("EKTA WORLD", response.text)

    def test_world_assets_are_served(self):
        for path, marker in (("/assets/world.css", ".scene-frame"),
                             ("/assets/world.js", "api/v1/world/manifest")):
            response = self.client.get(path)
            self.assertEqual(response.status_code, 200)
            self.assertIn(marker, response.text)

    def test_world_manifest_is_read_only_projection(self):
        response = self.client.get("/api/v1/world/manifest")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data["projection"], "isometric-2d")
        self.assertEqual(len(data["regions"]), 12)
        self.assertEqual(data["regions"][0]["id"], "nexus")

    def test_world_does_not_replace_existing_overview(self):
        response = self.client.get("/api/v1/overview")
        self.assertEqual(response.status_code, 200)
        self.assertIn("concept_count", response.json())


if __name__ == "__main__":
    unittest.main()
