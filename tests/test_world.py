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

    def test_retro_game_is_served_as_a_standalone_static_app(self):
        response = self.client.get("/retro-game/")
        self.assertEqual(response.status_code, 200)
        self.assertIn("EKTA WORLD", response.text)
        self.assertIn("getGamepads", response.text)
        self.assertNotIn("https://", response.text)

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

    def test_world_state_is_read_only_projection_of_existing_systems(self):
        response = self.client.get("/api/v1/world/state")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data["status"], "live")
        self.assertEqual(data["source"], "existing_ekta_runtime")
        self.assertGreaterEqual(data["world"]["concepts"], 0)
        self.assertGreaterEqual(data["world"]["graph_edges"], 0)
        system_ids = {item["id"] for item in data["systems"]}
        self.assertTrue({"atlas", "graph", "electronics", "embedded"} <= system_ids)
        self.assertEqual(data["execution_policy"]["physical_io"], "disabled")
        self.assertEqual(data["execution_policy"]["canonical_writes"], "not_permitted")


if __name__ == "__main__":
    unittest.main()
