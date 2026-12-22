import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime"))

from jsonschema import Draft202012Validator
from ekta_runtime.plugin_orchestrator import PluginRegistry, WorkflowPlanner


class OrchestrationAtlasExampleTests(unittest.TestCase):
    def test_readonly_example_matches_canonical_workflow_schema(self):
        schema = json.loads((ROOT / "schemas" / "plugin-workflow.schema.json").read_text(encoding="utf-8"))
        workflow = json.loads((ROOT / "examples" / "orchestration-atlas" / "readonly-research-workflow.json").read_text(encoding="utf-8"))
        Draft202012Validator(schema).validate(workflow)

    def test_readonly_example_uses_existing_planner_without_execution(self):
        workflow = json.loads((ROOT / "examples" / "orchestration-atlas" / "readonly-research-workflow.json").read_text(encoding="utf-8"))
        plugins = PluginRegistry(ROOT).load()
        result = WorkflowPlanner(plugins).plan(workflow["tasks"])
        self.assertEqual(result["waves"], [
            ["inspect-knowledge-core", "view-knowledge-index"],
            ["validate-workflow-plan"],
        ])
        self.assertFalse(result["execution_enabled"])
        self.assertEqual(result["mode"], "plan_only")
        self.assertEqual(result["summary"], {"total": 3, "planned": 0, "blocked": 3})
        self.assertTrue(all("capability_not_granted" in task["block_reasons"] for task in result["tasks"]))


if __name__ == "__main__":
    unittest.main()
