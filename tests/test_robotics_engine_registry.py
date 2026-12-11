import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime"))

from robotics_factory.engine_registry import (
    RoboticsEngineError,
    RoboticsEnginePlanner,
    RoboticsEngineRegistry,
)


class RoboticsEngineRegistryTests(unittest.TestCase):
    def test_repository_registry_loads_expected_engine_catalog(self):
        engines = RoboticsEngineRegistry(ROOT).load()
        self.assertEqual(len(engines), 16)
        self.assertIn("rimf.ai.vision-spatial", engines)
        self.assertEqual(engines["rimf.ai.vision-spatial"]["status"], "proposed")
        self.assertEqual(engines["rimf.ai.kinematics-dynamics"]["status"], "registered")

    def test_proposed_engine_is_blocked_even_when_capability_is_granted(self):
        engines = RoboticsEngineRegistry(ROOT).load()
        result = RoboticsEnginePlanner(engines).plan(
            [{"request_id": "vision-1", "engine_id": "rimf.ai.vision-spatial", "capability": "INSPECT"}],
            granted_capabilities={"INSPECT"},
        )
        self.assertEqual(result["requests"][0]["status"], "BLOCKED")
        self.assertIn("engine_status_proposed", result["requests"][0]["block_reasons"])
        self.assertFalse(result["execution_enabled"])

    def test_registered_engine_is_not_executable_yet(self):
        engines = RoboticsEngineRegistry(ROOT).load()
        result = RoboticsEnginePlanner(engines).plan(
            [{"request_id": "fk-1", "engine_id": "rimf.ai.kinematics-dynamics", "capability": "INSPECT"}],
            granted_capabilities={"INSPECT"},
        )
        self.assertEqual(result["requests"][0]["status"], "BLOCKED")
        self.assertIn("engine_status_registered", result["requests"][0]["block_reasons"])

    def test_available_engine_requires_explicit_capability_grant(self):
        planner = RoboticsEnginePlanner({
            "reader": {"status": "available", "capabilities": ["INSPECT"], "outputs": ["report"]}
        })
        result = planner.plan([{"request_id": "r1", "engine_id": "reader", "capability": "INSPECT"}])
        self.assertEqual(result["requests"][0]["status"], "BLOCKED")
        self.assertIn("capability_not_granted", result["requests"][0]["block_reasons"])

    def test_sensitive_operation_requires_explicit_approval(self):
        planner = RoboticsEnginePlanner({
            "robot": {"status": "available", "capabilities": ["ROBOT_MOTION"], "outputs": ["trajectory"]}
        })
        result = planner.plan(
            [{"request_id": "move-1", "engine_id": "robot", "capability": "ROBOT_MOTION"}],
            granted_capabilities={"ROBOT_MOTION"},
        )
        self.assertIn("human_approval_required", result["requests"][0]["block_reasons"])

    def test_duplicate_request_ids_are_rejected(self):
        planner = RoboticsEnginePlanner({})
        with self.assertRaisesRegex(RoboticsEngineError, "duplicate"):
            planner.plan([
                {"request_id": "same", "engine_id": "missing"},
                {"request_id": "same", "engine_id": "missing"},
            ])


if __name__ == "__main__":
    unittest.main()
