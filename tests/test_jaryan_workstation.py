import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime"))

from fastapi.testclient import TestClient
from jsonschema import Draft202012Validator
from ekta_runtime.jaryan_workstation import API_PREFIX, app


class JaryanWorkstationTests(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    def test_health_is_read_only(self):
        response = self.client.get(f"{API_PREFIX}/health")
        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.json()["execution_enabled"])

    def test_capabilities_mark_execution_disabled(self):
        payload = self.client.get(f"{API_PREFIX}/capabilities").json()
        states = {item["id"]: item["state"] for item in payload["capabilities"]}
        self.assertEqual(states["HOST_COMMAND_EXECUTION"], "disabled")
        self.assertEqual(states["DEVICE_MUTATION"], "prohibited")

    def test_action_plan_never_executes(self):
        response = self.client.post(f"{API_PREFIX}/actions/plan", json={
            "request_id": "test-001",
            "action": "inspect_workspace",
            "target": "workspace:active",
            "reason": "read-only inventory",
        })
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["decision"], "DENY")
        self.assertFalse(response.json()["execution_started"])

    def test_caller_cannot_self_grant_authority(self):
        response = self.client.post(f"{API_PREFIX}/actions/plan", json={
            "request_id": "test-002",
            "action": "inspect_workspace",
            "target": "workspace:active",
            "reason": "attempted self approval",
            "grants": ["HOST_COMMAND_EXECUTION"],
            "approved": True,
        })
        self.assertEqual(response.status_code, 400)

    def test_raw_shell_fields_are_rejected(self):
        response = self.client.post(f"{API_PREFIX}/actions/plan", json={
            "request_id": "test-003",
            "action": "build_project",
            "target": "workspace:active",
            "reason": "raw command injection",
            "command": "rm -rf /",
        })
        self.assertEqual(response.status_code, 400)

    def test_unknown_action_is_rejected(self):
        response = self.client.post(f"{API_PREFIX}/actions/plan", json={
            "request_id": "test-004",
            "action": "flash_device",
            "target": "device:garnet",
            "reason": "not permitted",
        })
        self.assertEqual(response.status_code, 400)

    def test_no_destructive_device_routes_exist(self):
        paths = set(app.openapi()["paths"])
        self.assertNotIn(f"{API_PREFIX}/device/flash", paths)
        self.assertNotIn(f"{API_PREFIX}/device/wipe", paths)
        self.assertNotIn(f"{API_PREFIX}/device/unlock", paths)


    def test_product_manifest_matches_approved_configuration(self):
        manifest_path = ROOT / "docs" / "JARYAN_WORKSTATION" / "product-manifest.json"
        schema_path = ROOT / "schemas" / "jaryan-workstation-product.schema.json"
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        Draft202012Validator(schema).validate(manifest)
        self.assertEqual(manifest["delivery"], ["android-app", "web-workbench", "linux-runtime", "os-track"])
        self.assertEqual(manifest["runtime"], "local-first")
        self.assertEqual(manifest["os_track"], "parallel")
        self.assertFalse(any(manifest["safety"].values()))

    def test_cli_default_binding_is_loopback(self):
        source = (ROOT / "runtime" / "ekta_runtime" / "jaryan_workstation.py").read_text(encoding="utf-8")
        self.assertIn('uvicorn.run(app, host="127.0.0.1"', source)


if __name__ == "__main__":
    unittest.main()
