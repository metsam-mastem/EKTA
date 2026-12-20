from pathlib import Path
import unittest

from fastapi import FastAPI
from fastapi.testclient import TestClient

from ekta_runtime.orchestration_catalog_api import create_orchestration_catalog_router


class OrchestrationCatalogApiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        root = Path(__file__).resolve().parents[1]
        app = FastAPI()
        app.include_router(create_orchestration_catalog_router(root))
        cls.client = TestClient(app)

    def test_plugin_catalog_is_read_only(self):
        response = self.client.get("/api/v1/orchestration/plugins")
        self.assertEqual(response.status_code, 200)
        payload = response.json()
        self.assertEqual(payload["mode"], "read_only")
        self.assertFalse(payload["execution_enabled"])
        self.assertGreater(payload["count"], 0)
        self.assertTrue(all("plugin_id" in item for item in payload["items"]))

    def test_agent_catalog_is_read_only_and_plan_only(self):
        response = self.client.get("/api/v1/orchestration/agents")
        self.assertEqual(response.status_code, 200)
        payload = response.json()
        self.assertEqual(payload["mode"], "read_only")
        self.assertFalse(payload["execution_enabled"])
        self.assertGreater(payload["count"], 0)
        self.assertTrue(all(item.get("autonomy_mode") in {"plan_only", "approval_gated"} for item in payload["items"]))

    def test_catalog_filters_are_deterministic(self):
        response = self.client.get("/api/v1/orchestration/plugins", params={"status": "available"})
        self.assertEqual(response.status_code, 200)
        self.assertTrue(all(item["status"] == "available" for item in response.json()["items"]))

    def test_unknown_records_return_404(self):
        self.assertEqual(
            self.client.get("/api/v1/orchestration/plugins/unknown.plugin").status_code, 404
        )
        self.assertEqual(
            self.client.get("/api/v1/orchestration/agents/unknown.agent").status_code, 404
        )


if __name__ == "__main__":
    unittest.main()
