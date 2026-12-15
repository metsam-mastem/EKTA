from __future__ import annotations

import json
import re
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

    def test_rejects_output_outside_ignored_build_directory(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self.make_repo(root)
            output = root / "docs" / "generated"
            with self.assertRaisesRegex(ValueError, "inside the ignored build"):
                build(root, output, "quick", 4096, 10000, 2048, 20)
            self.assertFalse(output.exists())

    def test_rejects_symlinked_build_root(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self.make_repo(root)
            external = root / "generated"
            external.mkdir()
            try:
                (root / "build").symlink_to(external, target_is_directory=True)
            except OSError:
                self.skipTest("directory symlinks are unavailable on this platform")
            with self.assertRaisesRegex(ValueError, "must not be a symlink"):
                build(root, root / "build" / "repo-intelligence", "quick", 4096, 10000, 2048, 20)
            self.assertFalse((external / "repo-intelligence").exists())

    def test_rejects_output_path_traversal_from_build_directory(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self.make_repo(root)
            output = root / "build" / ".." / "docs" / "generated"
            with self.assertRaisesRegex(ValueError, "inside the ignored build"):
                build(root, output, "quick", 4096, 10000, 2048, 20)
            self.assertFalse((root / "docs" / "generated").exists())

    def test_rejects_too_small_chunk_limit(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self.make_repo(root)
            with self.assertRaisesRegex(ValueError, "at least 256"):
                build(root, root / "build" / "repo-intelligence", "quick", 4096, 10000, 128, 20)

    def test_full_profile_splits_large_files_without_truncating_content(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self.make_repo(root)
            source = "x" * 3000
            (root / "large.md").write_text(source, encoding="utf-8")
            output = root / "build" / "repo-intelligence"
            summary = build(root, output, "full", 4096, 10000, 1024, 20)
            self.assertGreater(summary["bundle_parts"], 1)

            parts = sorted((output / "gitingest" / "full").glob("part-*.txt"))
            self.assertTrue(all(len(part.read_text(encoding="utf-8")) <= 1024 for part in parts))
            segments = []
            pattern = re.compile(
                r"===== FILE: large\.md \[chars (\d+)-(\d+)/(\d+)\] =====\n(.*?)(?=\n\n===== FILE:|\Z)",
                re.DOTALL,
            )
            for part in parts:
                text = part.read_text(encoding="utf-8")
                for match in pattern.finditer(text):
                    start, end = int(match.group(1)), int(match.group(2))
                    payload = match.group(4)
                    if payload.endswith("\n"):
                        payload = payload[:-1]
                    segments.append((start, end, payload))
            segments.sort(key=lambda item: item[0])
            self.assertEqual("".join(item[2] for item in segments), source)
            self.assertEqual(segments[0][0], 1)
            self.assertEqual(segments[-1][1], len(source))


if __name__ == "__main__":
    unittest.main()
