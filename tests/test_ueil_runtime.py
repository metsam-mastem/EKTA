"""Read-only UEIL catalog runtime and API tests."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime"))

from fastapi.testclient import TestClient
from ekta_runtime.api import app


class UEILRuntimeApiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.client = TestClient(app)

    def test_capability_catalog_endpoint_returns_validated_read_only_catalog(self):
        response = self.client.get("/api/v1/ueil/capabilities")
        self.assertEqual(response.status_code, 200)
        payload = response.json()
        self.assertEqual(payload["status"], "PROPOSED")
        self.assertGreater(payload["count"], 0)
        self.assertTrue(any(item["capability_id"] == "compute.gpu_job" for item in payload["items"]))

    def test_capability_detail_endpoint_is_exact_and_unknown_ids_return_404(self):
        response = self.client.get("/api/v1/ueil/capabilities/device.discover")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["risk_class"], "R0_INFORMATIONAL")
        self.assertEqual(self.client.get("/api/v1/ueil/capabilities/not-a-capability").status_code, 404)

    def test_capability_filters_do_not_expand_catalog_authority(self):
        response = self.client.get("/api/v1/ueil/capabilities", params={"risk_class": "R4_PHYSICAL_HAZARD"})
        self.assertEqual(response.status_code, 200)
        items = response.json()["items"]
        self.assertTrue(items)
        self.assertTrue(all(item["risk_class"] == "R4_PHYSICAL_HAZARD" for item in items))
        self.assertTrue(all(item["implementation_status"] == "BLOCKED_PENDING_SAFETY_CASE" for item in items))

    def test_deployment_profiles_are_read_only_and_cloud_disabled_by_default(self):
        response = self.client.get("/api/v1/ueil/deployment-profiles")
        self.assertEqual(response.status_code, 200)
        profiles = response.json()["items"]
        self.assertEqual(response.json()["count"], 5)
        self.assertTrue(all(item["cloud_enabled_by_default"] is False for item in profiles))
        self.assertTrue(all(item["device_actuation_default"] == "DENY" for item in profiles))

    def test_unknown_deployment_profile_returns_404(self):
        response = self.client.get("/api/v1/ueil/deployment-profiles/UNKNOWN")
        self.assertEqual(response.status_code, 404)


if __name__ == "__main__":
    unittest.main()
