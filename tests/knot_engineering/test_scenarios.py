import json
import unittest
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools" / "knot_engineering"))
from scenarios import simulate_failure_scenario


class KnotFailureScenarioTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.fixture = json.loads(
            (ROOT / "examples/knot-engineering/parallel-agent-workflow.json").read_text()
        )

    def test_failed_branch_reports_lost_join_input_without_inventing_join_semantics(self):
        result = simulate_failure_scenario(
            self.fixture,
            {"scenario_id": "branch-failure", "failed_nodes": ["RESEARCH"], "failed_edges": []},
        )
        self.assertIn("RESEARCH", result["unavailable_nodes"])
        self.assertIn("REVIEW", result["newly_unreachable_nodes"])
        self.assertEqual(result["newly_unreachable_nodes"], [])
        self.assertIn("REVIEW", result["nodes_with_lost_inputs"])
        self.assertFalse(result["execution_authorized"])

    def test_alternate_path_preserves_reachability(self):
        graph = {
            "nodes": [{"id": "A"}, {"id": "B"}, {"id": "C"}],
            "edges": [
                {"id": "E1", "from": "A", "to": "B"},
                {"id": "E2", "from": "A", "to": "C"},
                {"id": "E3", "from": "C", "to": "B"},
            ],
        }
        result = simulate_failure_scenario(
            graph, {"scenario_id": "direct-link-loss", "failed_edges": ["E1"]}
        )
        self.assertEqual(result["unavailable_nodes"], [])
        self.assertEqual(result["reachable_nodes"], ["A", "B", "C"])

    def test_failed_edge_propagates_when_no_alternate_path_exists(self):
        graph = {
            "nodes": [{"id": "A"}, {"id": "B"}],
            "edges": [{"id": "E1", "from": "A", "to": "B"}],
        }
        result = simulate_failure_scenario(
            graph, {"scenario_id": "single-link-loss", "failed_edges": ["E1"]}
        )
        self.assertEqual(result["newly_unreachable_nodes"], ["B"])

    def test_unknown_failure_reference_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "unknown failure references"):
            simulate_failure_scenario(
                self.fixture, {"scenario_id": "invalid", "failed_nodes": ["MISSING"]}
            )

    def test_result_is_deterministic_and_never_authorizes_execution(self):
        scenario = {"scenario_id": "repeat", "failed_nodes": ["RESEARCH"]}
        first = simulate_failure_scenario(self.fixture, scenario)
        self.assertEqual(first, simulate_failure_scenario(self.fixture, scenario))
        self.assertFalse(first["execution_authorized"])
        self.assertFalse(first["probability_model_applied"])


if __name__ == "__main__":
    unittest.main()
