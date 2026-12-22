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

    def test_failed_edge_disconnects_downstream_from_original_sources(self):
        graph = {
            "nodes": [{"id": "A"}, {"id": "B"}],
            "edges": [{"id": "E1", "from": "A", "to": "B"}],
        }
        result = simulate_failure_scenario(
            graph, {"scenario_id": "single-link-loss", "failed_edges": ["E1"]}
        )
        self.assertEqual(result["newly_unreachable_nodes"], ["B"])
        self.assertEqual(result["surviving_sources"], ["A"])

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


    def _join_graph(self):
        return {
            "nodes": [{"id": "SOURCE_A"}, {"id": "SOURCE_B"}, {"id": "SOURCE_C"}, {"id": "JOIN"}],
            "edges": [
                {"id": "IN_A", "from": "SOURCE_A", "to": "JOIN"},
                {"id": "IN_B", "from": "SOURCE_B", "to": "JOIN"},
                {"id": "IN_C", "from": "SOURCE_C", "to": "JOIN"},
            ],
        }

    def test_all_join_blocks_when_any_required_input_is_lost(self):
        result = simulate_failure_scenario(
            self._join_graph(),
            {
                "failed_edges": ["IN_C"],
                "join_policies": {"JOIN": {"mode": "ALL", "required_edge_ids": ["IN_A", "IN_B", "IN_C"]}},
            },
        )
        join = result["join_analysis"][0]
        self.assertEqual(join["status"], "BLOCKED")
        self.assertEqual(join["available_input_count"], 2)

    def test_any_join_is_degraded_when_one_of_multiple_inputs_survives(self):
        result = simulate_failure_scenario(
            self._join_graph(),
            {
                "failed_edges": ["IN_B", "IN_C"],
                "join_policies": {"JOIN": {"mode": "ANY", "required_edge_ids": ["IN_A", "IN_B", "IN_C"]}},
            },
        )
        self.assertEqual(result["join_analysis"][0]["status"], "DEGRADED")
        self.assertEqual(result["join_analysis"][0]["available_edge_ids"], ["IN_A"])

    def test_quorum_join_is_satisfied_at_threshold_and_degraded_when_not_all_inputs_survive(self):
        result = simulate_failure_scenario(
            self._join_graph(),
            {
                "failed_edges": ["IN_C"],
                "join_policies": {"JOIN": {"mode": "QUORUM", "required_edge_ids": ["IN_A", "IN_B", "IN_C"], "quorum": 2}},
            },
        )
        self.assertEqual(result["join_analysis"][0]["status"], "DEGRADED")
        self.assertEqual(result["join_analysis"][0]["threshold"], 2)

    def test_quorum_join_blocks_below_threshold(self):
        result = simulate_failure_scenario(
            self._join_graph(),
            {
                "failed_edges": ["IN_B", "IN_C"],
                "join_policies": {"JOIN": {"mode": "QUORUM", "required_edge_ids": ["IN_A", "IN_B", "IN_C"], "quorum": 2}},
            },
        )
        self.assertEqual(result["join_analysis"][0]["status"], "BLOCKED")

    def test_join_policy_rejects_edge_that_targets_another_node(self):
        with self.assertRaisesRegex(ValueError, "targeting another node"):
            simulate_failure_scenario(
                self._join_graph(),
                {"join_policies": {"JOIN": {"mode": "ALL", "required_edge_ids": ["IN_A"]}}},
            )

    def test_join_policy_rejects_invalid_quorum(self):
        with self.assertRaisesRegex(ValueError, "quorum must be between"):
            simulate_failure_scenario(
                self._join_graph(),
                {"join_policies": {"JOIN": {"mode": "QUORUM", "required_edge_ids": ["IN_A", "IN_B"], "quorum": 3}}},
            )



    def test_join_policy_target_failure_is_blocked(self):
        result = simulate_failure_scenario(
            self._join_graph(),
            {
                "failed_nodes": ["JOIN"],
                "join_policies": {"JOIN": {"mode": "ANY", "required_edge_ids": ["IN_A", "IN_B"]}},
            },
        )
        self.assertEqual(result["join_analysis"][0]["status"], "BLOCKED")
        self.assertTrue(result["join_analysis"][0]["target_failed"])

    def test_malformed_edge_endpoint_is_rejected(self):
        graph = {"nodes": [{"id": "A"}, {"id": "B"}], "edges": [{"id": "E", "from": [], "to": "B"}]}
        with self.assertRaisesRegex(ValueError, "endpoints must be strings"):
            simulate_failure_scenario(graph, {})

    def test_join_policy_mode_must_be_a_string(self):
        with self.assertRaisesRegex(ValueError, "invalid mode"):
            simulate_failure_scenario(
                self._join_graph(),
                {"join_policies": {"JOIN": {"mode": [], "required_edge_ids": ["IN_A"]}}},
            )


    def test_join_policy_rejects_unknown_target_node(self):
        with self.assertRaisesRegex(ValueError, "unknown target node"):
            simulate_failure_scenario(
                self._join_graph(),
                {"join_policies": {"MISSING": {"mode": "ALL", "required_edge_ids": ["IN_A"]}}},
            )

    def test_join_policy_rejects_unknown_required_edge(self):
        with self.assertRaisesRegex(ValueError, "unknown edges"):
            simulate_failure_scenario(
                self._join_graph(),
                {"join_policies": {"JOIN": {"mode": "ALL", "required_edge_ids": ["MISSING"]}}},
            )

    def test_join_policy_rejects_duplicate_required_edges(self):
        with self.assertRaisesRegex(ValueError, "duplicate edge references"):
            simulate_failure_scenario(
                self._join_graph(),
                {"join_policies": {"JOIN": {"mode": "ALL", "required_edge_ids": ["IN_A", "IN_A"]}}},
            )

    def test_join_policy_rejects_unsupported_fields(self):
        with self.assertRaisesRegex(ValueError, "unsupported fields"):
            simulate_failure_scenario(
                self._join_graph(),
                {"join_policies": {"JOIN": {"mode": "ALL", "required_edge_ids": ["IN_A"], "fallback": True}}},
            )

    def test_quorum_policy_requires_an_integer_threshold(self):
        with self.assertRaisesRegex(ValueError, "quorum must be between"):
            simulate_failure_scenario(
                self._join_graph(),
                {"join_policies": {"JOIN": {"mode": "QUORUM", "required_edge_ids": ["IN_A", "IN_B"], "quorum": True}}},
            )

    def test_any_join_blocks_when_no_required_input_is_available(self):
        result = simulate_failure_scenario(
            self._join_graph(),
            {
                "failed_edges": ["IN_A", "IN_B", "IN_C"],
                "join_policies": {"JOIN": {"mode": "ANY", "required_edge_ids": ["IN_A", "IN_B", "IN_C"]}},
            },
        )
        self.assertEqual(result["join_analysis"][0]["status"], "BLOCKED")
        self.assertEqual(result["join_analysis"][0]["available_input_count"], 0)

    def test_any_join_is_satisfied_when_all_required_inputs_are_available(self):
        result = simulate_failure_scenario(
            self._join_graph(),
            {"join_policies": {"JOIN": {"mode": "ANY", "required_edge_ids": ["IN_A", "IN_B", "IN_C"]}}},
        )
        self.assertEqual(result["join_analysis"][0]["status"], "SATISFIED")
        self.assertEqual(result["join_analysis"][0]["available_input_count"], 3)


if __name__ == "__main__":
    unittest.main()
