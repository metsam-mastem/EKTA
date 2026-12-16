import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from tools.forge.forge import build_plan, load_registry, validate_registry

REGISTRY = ROOT / "config" / "project_control" / "forge-workstreams.json"


class ForgeRuntimeTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(REGISTRY.read_text(encoding="utf-8"))

    def test_seed_registry_validates(self):
        tasks = validate_registry(self.data)
        self.assertGreaterEqual(len(tasks), 1)

    def test_plan_is_deterministic_and_exposes_only_dependency_ready_tasks(self):
        first = build_plan(self.data, limit=20)
        second = build_plan(self.data, limit=20)
        self.assertEqual(first, second)
        self.assertEqual(first["execution_boundary"], "PLAN_ONLY_NO_COMMANDS_OR_EXTERNAL_ACTIONS")
        completed_ids = {item["task_id"] for item in first["completed_tasks"]}
        expected_completed = {task["task_id"] for task in self.data["tasks"] if task["status"] == "DONE"}
        self.assertEqual(completed_ids, expected_completed)
        ready_ids = {item["task_id"] for item in first["ready_queue"]}
        expected_ready = {
            task["task_id"] for task in self.data["tasks"]
            if task["status"] in {"BACKLOG", "READY"}
            and all(next(item for item in self.data["tasks"] if item["task_id"] == dep)["status"] == "DONE"
                    for dep in task["depends_on"])
        }
        self.assertEqual(ready_ids, expected_ready)
        blocked_ids = {item["task_id"] for item in first["blocked_tasks"]}
        expected_blocked = {
            task["task_id"] for task in self.data["tasks"]
            if task["status"] == "BLOCKED"
            or any(next(item for item in self.data["tasks"] if item["task_id"] == dep)["status"] != "DONE"
                   for dep in task["depends_on"])
        }
        self.assertEqual(blocked_ids, expected_blocked)

    def test_done_task_requires_referenced_pass_evidence(self):
        self.data["tasks"][0]["status"] = "DONE"
        self.data["tasks"][0]["evidence"] = []
        with self.assertRaisesRegex(ValueError, "PASS evidence"):
            validate_registry(self.data)

    def test_unknown_dependency_is_rejected(self):
        self.data["tasks"][0]["depends_on"] = ["MISSING-001"]
        with self.assertRaisesRegex(ValueError, "unknown dependency"):
            validate_registry(self.data)

    def test_dependency_cycle_is_rejected(self):
        self.data["tasks"][0]["depends_on"] = ["AI-001"]
        with self.assertRaisesRegex(ValueError, "cycle"):
            validate_registry(self.data)

    def test_duplicate_ids_are_rejected(self):
        self.data["tasks"].append(dict(self.data["tasks"][0]))
        with self.assertRaisesRegex(ValueError, "duplicate task_id"):
            validate_registry(self.data)

    def test_cli_validate_and_plan(self):
        validate = subprocess.run(
            [sys.executable, "tools/forge/forge.py", "validate"],
            cwd=ROOT, text=True, capture_output=True, timeout=15,
        )
        self.assertEqual(validate.returncode, 0, validate.stdout + validate.stderr)
        plan = subprocess.run(
            [sys.executable, "tools/forge/forge.py", "plan", "--limit", "3"],
            cwd=ROOT, text=True, capture_output=True, timeout=15,
        )
        self.assertEqual(plan.returncode, 0, plan.stdout + plan.stderr)
        output = json.loads(plan.stdout)
        self.assertEqual(len(output["recommended_batch"]), min(3, len(output["ready_queue"])))
        self.assertEqual(output["recommended_batch"], output["ready_queue"][:3])

    def test_cli_does_not_mutate_registry(self):
        before = REGISTRY.read_bytes()
        result = subprocess.run(
            [sys.executable, "tools/forge/forge.py", "plan"],
            cwd=ROOT, text=True, capture_output=True, timeout=15,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(REGISTRY.read_bytes(), before)

    def test_malformed_root_is_rejected_cleanly(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "registry.json"
            path.write_text("[]", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "root must be a JSON object"):
                load_registry(path)


if __name__ == "__main__":
    unittest.main()
