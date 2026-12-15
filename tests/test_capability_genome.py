from __future__ import annotations

import json
import subprocess
import tempfile
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator

from tools.capability_genome import GenomeError, build_genome, render_markdown

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]


def git(root: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", *args], cwd=root, check=True, capture_output=True, text=True
    )
    return result.stdout.strip()


def make_repository(root: Path) -> None:
    git(root, "init", "-q")
    git(root, "config", "user.name", "EKTA Genome Tests")
    git(root, "config", "user.email", "genome-tests@example.invalid")
    fixtures = {
        "orchestration/agents.yml": """
agents:
  - agent_id: ekta.builder
    name: Builder
    version: 1.0.0
    role: implementation
    status: registered
    capabilities: [BUILD, TEST]
    plugin_dependencies: [plugin.good, plugin.missing]
    input_contract: schemas/task.json
    output_contract: schemas/result.json
""",
        "orchestration/plugins.yml": """
plugins:
  - plugin_id: plugin.good
    name: Good plugin
    version: 1.0.0
    status: available
    capabilities: [BUILD]
    permissions: [filesystem.read]
    dependencies: []
""",
        "orchestration/processing-engines.yml": json.dumps({
            "engines": [{
                "engine_id": "engine.test",
                "name": "Test engine",
                "version": "1.0.0",
                "maturity": "PARTIAL",
                "implementation": {"status": "PARTIAL", "modules": ["runtime/module.py"]},
                "dependencies": [],
            }]
        }),
        "execution-lab/execution-capabilities.json": json.dumps({
            "entries": [{
                "id": "EKTA-CAP-TEST",
                "title": "Test capability",
                "status": "IMPLEMENTED",
                "implementation": "runtime/module.py",
                "execution_mode": "read-only",
                "verification": {"status": "NOT RUN"},
            }]
        }),
        "enablement/registry.yml": """
components:
  - id: YEE-CAP-001
    name: Example
    status: PROPOSED
    owner: YEKSOO
    authority: YEKSOO
    canonical_paths: [docs/guide.md]
""",
        "schemas/task.json": "{}",
        "schemas/result.json": "{}",
        "runtime/module.py": "VALUE = 1\n",
        "docs/guide.md": "# Guide\n",
    }
    for relative, content in fixtures.items():
        target = root / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
    git(root, "add", "-A")
    git(root, "commit", "-m", "genome fixture baseline")


class CapabilityGenomeTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        make_repository(self.root)

    def tearDown(self):
        self.temp.cleanup()

    def test_builds_revision_bound_nodes_and_resolved_references(self):
        genome = build_genome(self.root)
        node_ids = {item["id"] for item in genome["nodes"]}
        self.assertIn("agent:ekta.builder", node_ids)
        self.assertIn("role:implementation", node_ids)
        self.assertIn("plugin:plugin.good", node_ids)
        self.assertIn("engine:engine.test", node_ids)
        self.assertIn("execution_capability:EKTA-CAP-TEST", node_ids)
        self.assertIn("enablement_capability:YEE-CAP-001", node_ids)
        self.assertEqual(len(genome["source_revision"]), 40)
        self.assertEqual(genome["summary"]["skill_registry_status"], "NOT_REGISTERED")

    def test_missing_plugin_dependency_is_preserved_as_unresolved(self):
        genome = build_genome(self.root)
        unresolved = genome["unresolved_references"]
        self.assertTrue(any(item["target"] == "plugin:plugin.missing" for item in unresolved))
        self.assertGreaterEqual(genome["summary"]["unresolved_reference_count"], 1)

    def test_file_references_are_resolved_against_exact_git_revision(self):
        genome = build_genome(self.root)
        refs = [edge for edge in genome["edges"] if edge["relation"] == "implemented_by"]
        self.assertTrue(refs)
        self.assertTrue(all(edge["resolution"] == "resolved" for edge in refs))

    def test_output_is_deterministic_for_same_revision(self):
        first = build_genome(self.root)
        second = build_genome(self.root)
        self.assertEqual(first, second)
        self.assertEqual(render_markdown(first), render_markdown(second))

    def test_invalid_revision_is_rejected(self):
        with self.assertRaises(GenomeError):
            build_genome(self.root, "not-a-commit")

    def test_missing_canonical_source_is_reported(self):
        (self.root / "orchestration" / "agents.yml").unlink()
        git(self.root, "add", "-A")
        git(self.root, "commit", "-m", "remove required registry")
        with self.assertRaises(GenomeError):
            build_genome(self.root)

    def test_markdown_report_exposes_unresolved_references_and_limitations(self):
        rendered = render_markdown(build_genome(self.root))
        self.assertIn("Unresolved references", rendered)
        self.assertIn("Skill registry", rendered)
        self.assertIn("not inferred from arbitrary documents", rendered)

    def test_report_matches_versioned_json_schema(self):
        schema_path = REPOSITORY_ROOT / "schemas" / "capability-genome.schema.json"
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
        Draft202012Validator(schema).validate(build_genome(self.root))


if __name__ == "__main__":
    unittest.main()
