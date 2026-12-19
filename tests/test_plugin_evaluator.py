import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime"))

from ekta_runtime.plugin_evaluator import PluginEvaluationError, evaluate_plugin_registry
from ekta_runtime.cli import main as ekta_main


class PluginEvaluatorTests(unittest.TestCase):
    def _fixture(self, root: Path, plugins, policy=None):
        (root / "orchestration").mkdir(parents=True)
        (root / "schemas").mkdir()
        schema = json.loads((ROOT / "schemas" / "plugin-manifest.schema.json").read_text(encoding="utf-8"))
        (root / "schemas" / "plugin-manifest.schema.json").write_text(json.dumps(schema), encoding="utf-8")
        (root / "orchestration" / "plugins.yml").write_text(yaml.safe_dump({
            "policy": policy or {
                "execution_default": "deny",
                "dynamic_code_loading": False,
                "require_explicit_capability_grants": True,
            },
            "plugins": plugins,
        }), encoding="utf-8")

    def _manifest(self, plugin_id="test.reader", **overrides):
        manifest = {
            "plugin_id": plugin_id,
            "version": "0.1.0",
            "name": "Test Reader",
            "kind": "service",
            "status": "available",
            "license": "Internal test fixture",
            "capabilities": ["INSPECT"],
            "permissions": [],
            "dependencies": [],
            "execution_mode": "metadata_only",
        }
        manifest.update(overrides)
        return manifest

    def test_repository_registry_passes_static_checks_and_never_executes(self):
        report = evaluate_plugin_registry(ROOT)
        self.assertEqual(report["status"], "PASS")
        self.assertFalse(report["execution_enabled"])
        self.assertEqual(report["mode"], "static_non_executing")
        self.assertEqual(report["checks"]["runtime_execution"], "NOT RUN")
        self.assertEqual(report["checks"]["external_evidence_verification"], "NOT RUN")

    def test_missing_dependency_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self._fixture(root, [self._manifest(dependencies=["missing.plugin"])])
            report = evaluate_plugin_registry(root)
            self.assertEqual(report["status"], "FAIL")
            self.assertIn("dependency_missing", {item["code"] for item in report["findings"]})

    def test_dependency_cycle_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self._fixture(root, [
                self._manifest("test.alpha", dependencies=["test.beta"]),
                self._manifest("test.beta", dependencies=["test.alpha"]),
            ])
            report = evaluate_plugin_registry(root)
            self.assertEqual(report["status"], "FAIL")
            self.assertIn("dependency_cycle", {item["code"] for item in report["findings"]})

    def test_unsafe_policy_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self._fixture(root, [self._manifest()], policy={
                "execution_default": "allow",
                "dynamic_code_loading": True,
                "require_explicit_capability_grants": False,
            })
            report = evaluate_plugin_registry(root)
            self.assertEqual(report["status"], "FAIL")
            self.assertIn("unsafe_registry_policy", {item["code"] for item in report["findings"]})

    def test_schema_reference_path_traversal_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self._fixture(root, [self._manifest(input_schemas=["../outside.json"])])
            report = evaluate_plugin_registry(root)
            self.assertEqual(report["status"], "FAIL")
            self.assertIn("unsafe_schema_reference", {item["code"] for item in report["findings"]})

    def test_available_manual_handoff_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self._fixture(root, [self._manifest(execution_mode="manual_handoff")])
            report = evaluate_plugin_registry(root)
            self.assertEqual(report["status"], "FAIL")
            self.assertIn("availability_execution_mismatch", {item["code"] for item in report["findings"]})


    def test_invalid_dependency_type_fails_without_crashing(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self._fixture(root, [self._manifest(dependencies=[["not", "an", "id"]])])
            report = evaluate_plugin_registry(root)
            self.assertEqual(report["status"], "FAIL")
            self.assertIn("dependency_invalid", {item["code"] for item in report["findings"]})

    def test_symlinked_schema_reference_cannot_escape_repository(self):
        with tempfile.TemporaryDirectory() as directory, tempfile.TemporaryDirectory() as outside:
            root = Path(directory)
            external_schema = Path(outside) / "external.json"
            external_schema.write_text("{}", encoding="utf-8")
            self._fixture(root, [self._manifest(input_schemas=["schemas/external.json"])])
            (root / "schemas" / "external.json").symlink_to(external_schema)
            report = evaluate_plugin_registry(root)
            self.assertEqual(report["status"], "FAIL")
            self.assertIn("unsafe_schema_reference", {item["code"] for item in report["findings"]})


    def test_cli_writes_pass_report(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self._fixture(root, [self._manifest()])
            output = root / "reports" / "plugin-evaluation.json"
            with patch("sys.argv", ["ekta", "--root", str(root), "plugin-eval", "--output", str(output)]):
                ekta_main()
            report = json.loads(output.read_text(encoding="utf-8"))
            self.assertEqual(report["status"], "PASS")
            self.assertFalse(report["execution_enabled"])

    def test_cli_returns_exit_code_two_for_failed_evaluation(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self._fixture(root, [self._manifest()], policy={
                "execution_default": "allow",
                "dynamic_code_loading": True,
                "require_explicit_capability_grants": False,
            })
            output = root / "plugin-evaluation.json"
            with patch("sys.argv", ["ekta", "--root", str(root), "plugin-eval", "--output", str(output)]):
                with self.assertRaises(SystemExit) as raised:
                    ekta_main()
            self.assertEqual(raised.exception.code, 2)
            self.assertEqual(json.loads(output.read_text(encoding="utf-8"))["status"], "FAIL")

    def test_missing_registry_raises_typed_error(self):
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(PluginEvaluationError):
                evaluate_plugin_registry(Path(directory))


if __name__ == "__main__":
    unittest.main()
