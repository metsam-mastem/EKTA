from __future__ import annotations

import json
import subprocess
import tempfile
import unittest
from pathlib import Path

import jsonschema

from tools.engineering_impact import analyze_impact


class EngineeringImpactTests(unittest.TestCase):
    def make_repository(self, root: Path) -> tuple[str, str]:
        files = {
            "orchestration/agents.yml": """agents:
  - agent_id: AGENT-001
    name: Research Agent
    role: researcher
    plugin_dependencies: [PLUGIN-001]
    input_contract: schemas/input.json
    output_contract: schemas/output.json
""",
            "orchestration/plugins.yml": """plugins:
  - plugin_id: PLUGIN-001
    name: Source Reader
    dependencies: []
""",
            "orchestration/processing-engines.yml": "engines: []\n",
            "execution-lab/execution-capabilities.json": json.dumps({"entries": []}),
            "enablement/registry.yml": """schema_version: "1.0.0"
registry_id: YEE-REG-0001
components:
  - id: YEE-CAP-001
    name: Research Capability
    capability: Controlled source research.
    status: PARTIAL
    owner: YEKSOO
    authority: EKTA
    canonical_paths: [docs/research.md]
""",
            "schemas/input.json": "{}\n",
            "schemas/output.json": "{}\n",
            "docs/research.md": "# Research\n",
            "runtime/ekta_runtime/__init__.py": "",
            "runtime/ekta_runtime/base.py": "VALUE = 1\n",
            "runtime/ekta_runtime/service.py": "from .base import VALUE\n",
            "runtime/ekta_runtime/consumer.py": "from .service import VALUE\n",
            "unmapped.txt": "baseline\n",
        }
        for relative, content in files.items():
            path = root / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
        subprocess.run(["git", "init", "-q"], cwd=root, check=True)
        subprocess.run(["git", "config", "user.email", "test@example.invalid"], cwd=root, check=True)
        subprocess.run(["git", "config", "user.name", "EKTA Tests"], cwd=root, check=True)
        subprocess.run(["git", "add", "."], cwd=root, check=True)
        subprocess.run(["git", "commit", "-qm", "baseline"], cwd=root, check=True)
        base = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()

        (root / "runtime/ekta_runtime/base.py").write_text("VALUE = 2\n", encoding="utf-8")
        (root / "docs/research.md").write_text("# Research\nUpdated evidence.\n", encoding="utf-8")
        (root / "unmapped.txt").write_text("changed\n", encoding="utf-8")
        subprocess.run(["git", "add", "."], cwd=root, check=True)
        subprocess.run(["git", "commit", "-qm", "change base and research"], cwd=root, check=True)
        head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()
        return base, head

    def test_change_impact_follows_transitive_python_imports(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            base, head = self.make_repository(root)
            report = analyze_impact(root, base, head)
            impacted = {item["path"] for item in report["impacted_paths"]}
            self.assertIn("runtime/ekta_runtime/base.py", impacted)
            self.assertIn("runtime/ekta_runtime/service.py", impacted)
            self.assertIn("runtime/ekta_runtime/consumer.py", impacted)

    def test_change_impact_follows_canonical_documentation_links(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            base, head = self.make_repository(root)
            report = analyze_impact(root, base, head)
            nodes = {item["id"]: item for item in report["impacted_nodes"]}
            self.assertIn("artifact:docs/research.md", nodes)
            self.assertIn("enablement_capability:YEE-CAP-001", nodes)

    def test_registry_change_impacts_declared_dependent_capabilities(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            base, head = self.make_repository(root)
            plugin_file = root / "orchestration/plugins.yml"
            plugin_file.write_text(plugin_file.read_text(encoding="utf-8") + "# reviewed change\n", encoding="utf-8")
            subprocess.run(["git", "add", "."], cwd=root, check=True)
            subprocess.run(["git", "commit", "-qm", "change plugin registry"], cwd=root, check=True)
            head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()
            report = analyze_impact(root, base, head)
            nodes = {item["id"]: item for item in report["impacted_nodes"]}
            self.assertIn("plugin:PLUGIN-001", nodes)
            self.assertIn("agent:AGENT-001", nodes)
            self.assertEqual(nodes["plugin:PLUGIN-001"]["impact"], "DIRECT")
            self.assertEqual(nodes["agent:AGENT-001"]["impact"], "TRANSITIVE")

    def test_unmapped_changed_paths_remain_visible(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            base, head = self.make_repository(root)
            report = analyze_impact(root, base, head)
            self.assertIn("unmapped.txt", report["unmapped_changed_paths"])

    def test_report_is_revision_bound_and_schema_valid(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            base, head = self.make_repository(root)
            report = analyze_impact(root, base, head)
            self.assertEqual(report["base_revision"], base)
            self.assertEqual(report["head_revision"], head)
            self.assertEqual(report["analysis_scope"], "canonical_capability_edges_and_static_python_imports")
            schema = json.loads((Path(__file__).resolve().parents[1] / "schemas" / "engineering-impact-report.schema.json").read_text(encoding="utf-8"))
            jsonschema.Draft202012Validator.check_schema(schema)
            jsonschema.validate(report, schema)

    def test_rejects_non_ancestor_base_revision(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            base, head = self.make_repository(root)
            with self.assertRaises(ValueError):
                analyze_impact(root, "not-a-revision", head)


if __name__ == "__main__":
    unittest.main()
