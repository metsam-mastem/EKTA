import json
import unittest
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools" / "knot_engineering"))
from topology import analyze_topology


class KnotTopologyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.fixture = json.loads((ROOT / "examples/knot-engineering/parallel-agent-workflow.json").read_text())

    def test_counts_are_deterministic(self):
        result = analyze_topology(self.fixture)
        self.assertEqual(result["node_count"], 7)
        self.assertEqual(result["edge_count"], 8)
        self.assertEqual(result, analyze_topology(self.fixture))

    def test_all_nodes_reachable_from_source(self):
        result = analyze_topology(self.fixture)
        self.assertEqual(result["unreachable_from_sources"], [])
        self.assertEqual(result["reachable_from_sources"], sorted(n["id"] for n in self.fixture["nodes"]))

    def test_branch_has_expected_out_degree(self):
        result = analyze_topology(self.fixture)
        self.assertEqual(result["out_degree"]["DISPATCH"], 3)

    def test_disconnected_component_is_reported(self):
        graph = json.loads(json.dumps(self.fixture))
        graph["nodes"].append({"id": "ISOLATED", "type": "observer", "label": "Isolated"})
        result = analyze_topology(graph)
        self.assertIn(["ISOLATED"], result["weakly_connected_components"])
        self.assertIn("ISOLATED", result["unreachable_from_sources"])

    def test_parallel_edges_are_not_reported_as_bridges(self):
        graph = {
            "nodes": [{"id": "A"}, {"id": "B"}],
            "edges": [
                {"id": "E1", "from": "A", "to": "B"},
                {"id": "E2", "from": "A", "to": "B"},
            ],
        }
        result = analyze_topology(graph)
        self.assertEqual(result["bridge_edges"], [])
        self.assertEqual(result["articulation_points"], [])

    def test_single_edge_is_a_bridge(self):
        graph = {
            "nodes": [{"id": "A"}, {"id": "B"}],
            "edges": [{"id": "E1", "from": "A", "to": "B"}],
        }
        self.assertEqual(analyze_topology(graph)["bridge_edges"], [["A", "B"]])

    def test_metrics_never_authorize_execution(self):
        self.assertFalse(analyze_topology(self.fixture)["execution_authorized"])


if __name__ == "__main__":
    unittest.main()
