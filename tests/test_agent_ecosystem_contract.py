import json
from pathlib import Path
import unittest

import yaml
from jsonschema import Draft202012Validator, ValidationError, validate


ROOT = Path(__file__).resolve().parents[1]


class AgentEcosystemContractTests(unittest.TestCase):
    def setUp(self):
        self.registry = yaml.safe_load(
            (ROOT / "orchestration" / "agents.yml").read_text(encoding="utf-8")
        )
        self.profile_schema = json.loads(
            (ROOT / "schemas" / "agent-profile.schema.json").read_text(encoding="utf-8")
        )
        self.task_schema = json.loads(
            (ROOT / "schemas" / "agent-task.schema.json").read_text(encoding="utf-8")
        )

    def test_agent_profile_schema_is_valid_and_all_profiles_conform(self):
        Draft202012Validator.check_schema(self.profile_schema)
        profiles = self.registry["agents"]
        self.assertGreaterEqual(len(profiles), 10)
        for profile in profiles:
            validate(instance=profile, schema=self.profile_schema)

    def test_agent_ids_are_unique_and_plugin_dependencies_exist(self):
        profiles = self.registry["agents"]
        ids = [profile["agent_id"] for profile in profiles]
        self.assertEqual(len(ids), len(set(ids)))

        plugin_registry = yaml.safe_load(
            (ROOT / "orchestration" / "plugins.yml").read_text(encoding="utf-8")
        )
        plugin_ids = {plugin["plugin_id"] for plugin in plugin_registry["plugins"]}
        for profile in profiles:
            self.assertTrue(set(profile["plugin_dependencies"]) <= plugin_ids)

    def test_initial_agents_are_registered_but_not_runtime_available(self):
        self.assertFalse(self.registry["policy"]["execution_enabled"])
        self.assertTrue(self.registry["policy"]["deny_by_default"])
        self.assertTrue(all(item["status"] == "registered" for item in self.registry["agents"]))

    def test_task_envelope_schema_is_valid_and_accepts_evidence_linked_task(self):
        Draft202012Validator.check_schema(self.task_schema)
        task = {
            "task_id": "research-source-001",
            "objective": "Verify a claim against a primary technical source.",
            "status": "PLANNED",
            "requested_capabilities": ["DISCOVER", "INSPECT"],
            "inputs": [{"kind": "url", "reference": "https://example.org/spec"}],
            "acceptance_criteria": ["The source and exact supporting section are recorded."],
            "evidence": [{"kind": "source_review", "status": "NOT_RUN"}],
            "depends_on": [],
        }
        validate(instance=task, schema=self.task_schema)

    def test_task_envelope_rejects_self_granted_authority(self):
        task = {
            "task_id": "unsafe-task-001",
            "objective": "Attempt to self grant execution.",
            "status": "PLANNED",
            "requested_capabilities": ["EDIT"],
            "inputs": [],
            "acceptance_criteria": ["Task must be rejected."],
            "evidence": [],
            "granted_capabilities": ["EDIT"],
        }
        with self.assertRaises(ValidationError):
            validate(instance=task, schema=self.task_schema)


if __name__ == "__main__":
    unittest.main()
