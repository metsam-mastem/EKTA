import hashlib
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime"))

from fastapi.testclient import TestClient
from ekta_runtime.api import app


class ForgeWorkbenchApiTests(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    def test_plan_endpoint_is_read_only_and_returns_dependency_plan(self):
        response = self.client.get("/api/v1/forge/plan?limit=20")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertTrue(data["read_only"])
        self.assertFalse(data["execution_enabled"])
        self.assertEqual(data["execution_boundary"], "PLAN_ONLY_NO_COMMANDS_OR_EXTERNAL_ACTIONS")
        self.assertGreater(data["summary"]["total"], 0)
        self.assertIn("ready_queue", data)
        self.assertIn("blocked_tasks", data)

    def test_task_detail_exposes_human_gate_and_evidence(self):
        response = self.client.get("/api/v1/forge/tasks/AI-002")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertTrue(data["read_only"])
        self.assertFalse(data["execution_enabled"])
        self.assertTrue(data["task"]["requires_human_approval"])
        self.assertIn("evidence", data["task"])

    def test_unknown_task_returns_404(self):
        self.assertEqual(self.client.get("/api/v1/forge/tasks/UNKNOWN-000").status_code, 404)

    def test_plan_limit_is_bounded(self):
        self.assertEqual(self.client.get("/api/v1/forge/plan?limit=0").status_code, 422)
        self.assertEqual(self.client.get("/api/v1/forge/plan?limit=101").status_code, 422)

    def test_read_only_plan_does_not_mutate_registry(self):
        path = ROOT / "config" / "project_control" / "forge-workstreams.json"
        before = hashlib.sha256(path.read_bytes()).hexdigest()
        response = self.client.get("/api/v1/forge/plan")
        self.assertEqual(response.status_code, 200)
        after = hashlib.sha256(path.read_bytes()).hexdigest()
        self.assertEqual(before, after)


if __name__ == "__main__":
    unittest.main()
