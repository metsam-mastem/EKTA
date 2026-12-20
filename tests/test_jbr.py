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

    def test_repository_platform_is_served_by_runtime(self):
        response = self.client.get("/platform/")
        self.assertEqual(response.status_code, 200)
        self.assertIn("EKTA Repository Platform", response.text)
        self.assertIn('id="runtimeStatus"', response.text)

    def test_repository_platform_assets_are_served(self):
        for asset in ("app.js", "manifest.webmanifest", "sw.js", "icon.svg"):
            response = self.client.get(f"/platform/{asset}")
            self.assertEqual(response.status_code, 200, asset)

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

    def test_jbr_workflow_preview_uses_real_registry_and_never_executes(self):
        response = self.client.post(
            "/api/v1/plugins/plan",
            json={
                "workflow_id": "jbr.preview",
                "version": "0.1.0",
                "description": "JBR read-only integration contract test",
                "tasks": [
                    {
                        "task_id": "inspect.ekta",
                        "plugin_id": "ekta.knowledge.core",
                        "capability": "INSPECT",
                    }
                ],
            },
        )
        self.assertEqual(response.status_code, 200)
        result = response.json()
        self.assertFalse(result["execution_enabled"])
        self.assertEqual(result["mode"], "plan_only")
        self.assertEqual(result["summary"]["total"], 1)
        self.assertEqual(result["tasks"][0]["status"], "BLOCKED")
        self.assertIn("capability_not_granted", result["tasks"][0]["block_reasons"])

    def test_jbr_workflow_preview_rejects_invalid_workflow(self):
        response = self.client.post(
            "/api/v1/plugins/plan",
            json={"workflow_id": "INVALID ID", "version": "0.1.0", "tasks": []},
        )
        self.assertEqual(response.status_code, 400)

    def test_jbr_does_not_replace_plugin_plan_only_contract(self):
        response = self.client.get("/api/v1/plugins")
        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.json()["execution_enabled"])


if __name__ == "__main__":
    unittest.main()
