import json
import unittest
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools" / "knot_engineering"))
from validate import validate_graph


class KnotValidatorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.fixture = json.loads((ROOT / "examples/knot-engineering/parallel-agent-workflow.json").read_text())

    def test_example_is_structurally_valid(self):
        self.assertEqual(validate_graph(self.fixture), [])

    def test_duplicate_node_id_rejected(self):
        graph = json.loads(json.dumps(self.fixture))
        graph["nodes"].append(dict(graph["nodes"][0]))
        self.assertTrue(any("duplicate node id" in e for e in validate_graph(graph)))

    def test_unknown_endpoint_rejected(self):
        graph = json.loads(json.dumps(self.fixture))
        graph["edges"][0]["to"] = "MISSING"
        self.assertTrue(any("unknown endpoint" in e for e in validate_graph(graph)))

    def test_unknown_edge_type_rejected(self):
        graph = json.loads(json.dumps(self.fixture))
        graph["edges"][0]["type"] = "magic"
        self.assertTrue(any("type is unknown" in e for e in validate_graph(graph)))

    def test_cycle_rejected(self):
        graph = json.loads(json.dumps(self.fixture))
        graph["edges"].append({"id": "E-009", "type": "dependency", "from": "OUTPUT", "to": "INPUT"})
        self.assertTrue(any("cycle detected" in e for e in validate_graph(graph)))

    def test_execution_mode_cannot_be_enabled(self):
        graph = json.loads(json.dumps(self.fixture))
        graph["execution_mode"] = "EXECUTE"
        self.assertTrue(any("PLAN_ONLY" in e for e in validate_graph(graph)))


if __name__ == "__main__":
    unittest.main()
