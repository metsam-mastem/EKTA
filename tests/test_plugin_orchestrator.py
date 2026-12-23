import json
import sys
import unittest

from jsonschema import validate
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime"))

from fastapi.testclient import TestClient
from ekta_runtime.api import app
from ekta_runtime.plugin_orchestrator import PluginRegistry, PluginRegistryError, WorkflowPlanner


class PluginOrchestratorTests(unittest.TestCase):
    def test_repository_plugin_registry_loads_and_is_deny_by_default(self):
        plugins = PluginRegistry(ROOT).load()
        self.assertIn("ekta.knowledge.core", plugins)
        self.assertEqual(plugins["altium.designer.adapter"]["status"], "research_only")
        self.assertEqual(plugins["arduino.cli.adapter"]["status"], "research_only")
        self.assertGreaterEqual(len(plugins), 6)

    def test_jaryan_capability_families_are_registered_without_execution_grants(self):
        import yaml

        plugins = PluginRegistry(ROOT).load()
        catalog = yaml.safe_load(
            (ROOT / "docs" / "PLUGIN_ORCHESTRATION" / "JARYAN_CAPABILITY_CATALOG.yml").read_text(encoding="utf-8")
        )
        families = catalog["capability_families"]
        self.assertEqual(len(families), 10)
        for family in families:
            plugin_id = family["id"]
            self.assertIn(plugin_id, plugins)
            manifest = plugins[plugin_id]
            self.assertEqual(manifest["status"], "research_only")
            self.assertEqual(manifest["execution_mode"], "manual_handoff")
            self.assertEqual(manifest["permissions"], [])
            self.assertEqual(set(manifest["capabilities"]), set(family["capabilities"]))

    def test_planner_creates_deterministic_parallel_waves(self):
        planner = WorkflowPlanner({
            "reader": {"status": "available", "capabilities": ["INSPECT"]},
        })
        result = planner.plan([
            {"task_id": "a", "plugin_id": "reader", "capability": "INSPECT"},
            {"task_id": "b", "plugin_id": "reader", "capability": "INSPECT"},
            {"task_id": "c", "plugin_id": "reader", "capability": "INSPECT", "depends_on": ["a", "b"]},
        ], granted_capabilities={"INSPECT"})
        self.assertEqual(result["waves"], [["a", "b"], ["c"]])
        self.assertEqual(result["summary"], {"total": 3, "planned": 3, "blocked": 0})
        self.assertFalse(result["execution_enabled"])

    def test_uapge_website_workflow_is_registered_but_remains_plan_only(self):
        workflow_path = ROOT / "orchestration" / "workflows" / "uapge-website-generation.json"
        workflow_schema = json.loads((ROOT / "schemas" / "plugin-workflow.schema.json").read_text(encoding="utf-8"))
        workflow = json.loads(workflow_path.read_text(encoding="utf-8"))
        validate(instance=workflow, schema=workflow_schema)

        plugins = PluginRegistry(ROOT).load()
        manifest = plugins["uapge.website.generator"]
        self.assertEqual(manifest["status"], "registered")
        self.assertEqual(manifest["execution_mode"], "manual_handoff")
        self.assertIn("filesystem.write", manifest["permissions"])
        context_manifest = plugins["uapge.website.context"]
        self.assertEqual(context_manifest["status"], "registered")
        self.assertEqual(context_manifest["execution_mode"], "manual_handoff")
        self.assertIn("filesystem.read", context_manifest["permissions"])

        plan = WorkflowPlanner(plugins).plan(
            workflow["tasks"],
            granted_capabilities={"INSPECT", "BUILD"},
        )
        self.assertFalse(plan["execution_enabled"])
        self.assertEqual(plan["tasks"][0]["status"], "PLANNED")
        self.assertEqual(plan["tasks"][1]["status"], "BLOCKED")
        self.assertIn("plugin_status_registered", plan["tasks"][1]["block_reasons"])
        self.assertEqual(plan["tasks"][2]["status"], "BLOCKED")
        self.assertIn("plugin_status_registered", plan["tasks"][2]["block_reasons"])

    def test_planner_blocks_unavailable_plugin_and_ungranted_capability(self):
        planner = WorkflowPlanner({
            "external": {"status": "research_only", "capabilities": ["FLASH"]},
        })
        result = planner.plan([
            {"task_id": "flash", "plugin_id": "external", "capability": "FLASH"},
        ])
        self.assertEqual(result["tasks"][0]["status"], "BLOCKED")
        self.assertIn("plugin_status_research_only", result["tasks"][0]["block_reasons"])
        self.assertIn("capability_not_granted", result["tasks"][0]["block_reasons"])
        self.assertIn("human_approval_required", result["tasks"][0]["block_reasons"])

    def test_planner_requires_approval_for_sensitive_capabilities(self):
        planner = WorkflowPlanner({
            "device": {"status": "available", "capabilities": ["DEVICE_CONTROL"]},
        })
        task = [{"task_id": "gpio", "plugin_id": "device", "capability": "DEVICE_CONTROL"}]
        blocked = planner.plan(task, granted_capabilities={"DEVICE_CONTROL"})
        self.assertIn("human_approval_required", blocked["tasks"][0]["block_reasons"])
        approved = planner.plan(task, granted_capabilities={"DEVICE_CONTROL"}, approved_task_ids={"gpio"})
        self.assertEqual(approved["tasks"][0]["status"], "PLANNED")

    def test_planner_rejects_unknown_dependencies_and_cycles(self):
        planner = WorkflowPlanner({})
        with self.assertRaisesRegex(PluginRegistryError, "Unknown dependency"):
            planner.plan([{"task_id": "a", "depends_on": ["missing"]}])
        with self.assertRaisesRegex(PluginRegistryError, "cycle"):
            planner.plan([
                {"task_id": "a", "depends_on": ["b"]},
                {"task_id": "b", "depends_on": ["a"]},
            ])

    def test_planner_rejects_duplicate_dependencies_and_unknown_capabilities(self):
        planner = WorkflowPlanner({"reader": {"status": "available", "capabilities": ["INSPECT"]}})
        with self.assertRaisesRegex(PluginRegistryError, "Duplicate dependency"):
            planner.plan([
                {"task_id": "a"},
                {"task_id": "b", "depends_on": ["a", "a"]},
            ])
        with self.assertRaisesRegex(PluginRegistryError, "Unknown capability"):
            planner.plan([{"task_id": "x", "plugin_id": "reader", "capability": "ROOT"}])

    def test_plugin_registry_api_is_read_only(self):
        response = TestClient(app).get("/api/v1/plugins")
        self.assertEqual(response.status_code, 200)
        payload = response.json()
        self.assertFalse(payload["execution_enabled"])
        self.assertEqual(payload["policy"], "deny_by_default")
        self.assertGreaterEqual(payload["count"], 6)

    def test_plugin_plan_api_cannot_self_grant_capabilities(self):
        response = TestClient(app).post("/api/v1/plugins/plan", json={
            "workflow_id": "hes-readonly-research",
            "version": "0.1.0",
            "tasks": [
                {"task_id": "research-a", "plugin_id": "ekta.knowledge.core", "capability": "INSPECT"},
                {"task_id": "research-b", "plugin_id": "ekta.knowledge.core", "capability": "VIEW"},
                {"task_id": "synthesis", "plugin_id": "ekta.hes.workflow-planner", "capability": "INSPECT", "depends_on": ["research-a", "research-b"]},
            ],
        })
        self.assertEqual(response.status_code, 200)
        payload = response.json()
        self.assertEqual(payload["waves"], [["research-a", "research-b"], ["synthesis"]])
        self.assertFalse(payload["execution_enabled"])
        self.assertEqual(payload["summary"]["planned"], 0)
        self.assertEqual(payload["summary"]["blocked"], 3)
        self.assertTrue(all("capability_not_granted" in task["block_reasons"] for task in payload["tasks"]))

    def test_plugin_plan_api_rejects_caller_supplied_grants(self):
        response = TestClient(app).post("/api/v1/plugins/plan", json={
            "workflow_id": "hes-readonly-research",
            "version": "0.1.0",
            "tasks": [{"task_id": "inspect", "plugin_id": "ekta.knowledge.core", "capability": "INSPECT"}],
            "granted_capabilities": ["INSPECT"],
            "approved_task_ids": ["inspect"],
        })
        self.assertEqual(response.status_code, 400)

    def test_plugin_plan_api_rejects_malformed_payload(self):
        response = TestClient(app).post("/api/v1/plugins/plan", json={
            "workflow_id": "invalid-workflow",
            "version": "0.1.0",
            "tasks": "not-a-list",
        })
        self.assertEqual(response.status_code, 400)


    def test_seven_hes_workstreams_have_a_valid_acyclic_dependency_graph(self):
        import yaml

        registry = yaml.safe_load((ROOT / "orchestration" / "HES_PARALLEL_WORKSTREAMS.yml").read_text(encoding="utf-8"))
        items = registry["workstreams"]
        by_id = {item["id"]: item for item in items}
        self.assertEqual(len(by_id), len(items))
        for item in items:
            self.assertTrue(set(item.get("dependencies", [])) <= set(by_id))
        pending = {key: set(item.get("dependencies", [])) for key, item in by_id.items()}
        completed = set()
        while pending:
            ready = sorted(key for key, deps in pending.items() if deps <= completed)
            self.assertTrue(ready, "HES workstream dependency graph contains a cycle")
            completed.update(ready)
            for key in ready:
                pending.pop(key)

    def test_new_hes_and_plugin_workflow_schemas_are_valid(self):
        import json
        from jsonschema import Draft202012Validator

        for relative in (
            "schemas/hardware-digital-twin.schema.json",
            "schemas/plugin-workflow.schema.json",
            "schemas/plugin-manifest.schema.json",
        ):
            schema = json.loads((ROOT / relative).read_text(encoding="utf-8"))
            Draft202012Validator.check_schema(schema)


if __name__ == "__main__":
    unittest.main()
