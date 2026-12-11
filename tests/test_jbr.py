import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime"))
sys.path.insert(0, str(ROOT / "tools"))
from validate_frontend import validate_frontend
from fastapi.testclient import TestClient
from ekta_runtime.api import app


class JaryanBrowserRuntimeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.client = TestClient(app)

    def test_jbr_home_is_served(self):
        response = self.client.get("/jbr/")
        self.assertEqual(response.status_code, 200)
        self.assertIn("JARYAN / INTELLIGENT BROWSER", response.text)
        self.assertIn('data-tab="browser"', response.text)

    def test_jbr_manifest_is_served(self):
        response = self.client.get("/jbr/manifest.webmanifest")
        self.assertEqual(response.status_code, 200)
        self.assertIn("application/manifest+json", response.headers.get("content-type", ""))
        self.assertEqual(response.json()["start_url"], "/jbr/")

    def test_jbr_service_worker_is_scoped(self):
        response = self.client.get("/jbr/sw.js")
        self.assertEqual(response.status_code, 200)
        self.assertIn("jbr-shell-v0.1.0", response.text)
        self.assertTrue(response.headers.get("content-type", "").startswith("text/javascript") or "javascript" in response.headers.get("content-type", ""))

    def test_jbr_frontend_structure_and_javascript(self):
        errors = validate_frontend(
            ROOT / "runtime" / "web" / "jbr" / "index.html",
            require_node=False,
            required_ids={"address", "navigate", "repoUrl", "connectRepo", "aiBase", "aiModel", "sendChat", "pluginList", "planWorkflow"},
        )
        self.assertEqual(errors, [])

    def test_jbr_does_not_replace_plugin_plan_only_contract(self):
        response = self.client.get("/api/v1/plugins")
        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.json()["execution_enabled"])


if __name__ == "__main__":
    unittest.main()
