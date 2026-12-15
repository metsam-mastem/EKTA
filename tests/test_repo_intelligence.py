from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from tools.repo_intelligence import build, _python_import_graph


class RepositoryIntelligenceTests(unittest.TestCase):
    def make_repo(self, root: Path) -> None:
        (root / "runtime" / "ekta_runtime").mkdir(parents=True)
        (root / "docs").mkdir()
        (root / "README.md").write_text("# Sample\n", encoding="utf-8")
        (root / "AGENTS.md").write_text("Rules\n", encoding="utf-8")
        (root / "pyproject.toml").write_text("[project]\nname='sample'\n", encoding="utf-8")
        (root / "docs" / "UNIFIED_ARCHITECTURE.md").write_text("# Architecture\n", encoding="utf-8")
        (root / "runtime" / "ekta_runtime" / "__init__.py").write_text("", encoding="utf-8")
        (root / "runtime" / "ekta_runtime" / "core.py").write_text("VALUE = 1\n", encoding="utf-8")
        (root / "runtime" / "ekta_runtime" / "service.py").write_text("from .core import VALUE\n", encoding="utf-8")
        (root / "image.png").write_bytes(b"\x89PNG\r\n\x1a\n")

    def test_quick_profile_is_bounded_and_excludes_binary_files(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self.make_repo(root)
            output = root / "build" / "repo-intelligence"
            summary = build(root, output, "quick", 4096, 10000, 2048, 20)
            manifest = json.loads((output / "manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(summary["profile"], "quick")
            self.assertIn("README.md", [item["path"] for item in manifest["included_files"]])
            self.assertNotIn("image.png", [item["path"] for item in manifest["included_files"]])
            self.assertTrue((output / "diagrams" / "repository-structure.mmd").is_file())
            self.assertTrue((output / "dependency-graph.json").is_file())

    def test_architecture_profile_includes_runtime_and_architecture_docs(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self.make_repo(root)
            output = root / "build" / "repo-intelligence"
            build(root, output, "architecture", 4096, 10000, 2048, 20)
            manifest = json.loads((output / "manifest.json").read_text(encoding="utf-8"))
            included = {item["path"] for item in manifest["included_files"]}
            self.assertIn("runtime/ekta_runtime/service.py", included)
            self.assertIn("docs/UNIFIED_ARCHITECTURE.md", included)

    def test_python_import_graph_resolves_relative_local_imports(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self.make_repo(root)
            graph = _python_import_graph(root, ["runtime/ekta_runtime/__init__.py", "runtime/ekta_runtime/core.py", "runtime/ekta_runtime/service.py"])
            self.assertEqual(graph["edge_count"], 1)
            self.assertEqual(graph["edges"][0]["source"], "runtime/ekta_runtime/service.py")
            self.assertEqual(graph["edges"][0]["target"], "runtime/ekta_runtime/core.py")

    def test_full_profile_splits_large_bundle_at_file_boundaries(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self.make_repo(root)
            (root / "large.md").write_text("x" * 3000, encoding="utf-8")
            output = root / "build" / "repo-intelligence"
            summary = build(root, output, "full", 4096, 10000, 1024, 20)
            self.assertGreater(summary["bundle_parts"], 1)


if __name__ == "__main__":
    unittest.main()
