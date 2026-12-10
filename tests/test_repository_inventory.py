from __future__ import annotations

import json
import subprocess
import tempfile
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator

from tools.engineering_enablement_inventory import (
    InventoryError,
    build_inventory,
    render_markdown,
)

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]


def git(root: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", *args], cwd=root, check=True, capture_output=True, text=True
    )
    return result.stdout.strip()


def make_repository(root: Path) -> None:
    git(root, "init", "-q")
    git(root, "config", "user.name", "EKTA Inventory Tests")
    git(root, "config", "user.email", "inventory-tests@example.invalid")
    fixtures = {
        "docs/guide.md": b"# Guide\nA tracked guide.\n",
        "encyclopedia/concepts/widget.md": b"# Widget\nCanonical concept.\n",
        "runtime/example.py": b"VALUE = 1\n",
        "tests/test_example.py": b"def test_example():\n    assert True\n",
        "assets/diagram.png": b"\x89PNG\r\n\x1a\nfixture",
        ".env.production": b"NOT_A_SECRET_FIXTURE=1\n",
    }
    for relative, content in fixtures.items():
        target = root / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(content)
    git(root, "add", "-A")
    git(root, "commit", "-m", "fixture baseline")


class RepositoryInventoryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        make_repository(self.root)

    def tearDown(self):
        self.temp.cleanup()

    def test_inventory_reads_committed_git_tree_not_untracked_files(self):
        (self.root / "scratch.md").write_text("# Untracked\n", encoding="utf-8")
        report = build_inventory(self.root)
        paths = {item["path"] for item in report["files"]}
        self.assertIn("docs/guide.md", paths)
        self.assertNotIn("scratch.md", paths)
        self.assertEqual(report["summary"]["total_tracked_paths"], 6)

    def test_search_and_graph_coverage_are_reported_independently(self):
        report = build_inventory(self.root)
        by_path = {item["path"]: item for item in report["files"]}
        self.assertEqual(by_path["docs/guide.md"]["search_status"], "indexed")
        self.assertEqual(by_path["encyclopedia/concepts/widget.md"]["search_status"], "separate_concept_index")
        self.assertEqual(by_path["encyclopedia/concepts/widget.md"]["graph_status"], "concept_graph_source")
        self.assertEqual(by_path["runtime/example.py"]["search_status"], "not_indexed")
        self.assertEqual(by_path["runtime/example.py"]["graph_status"], "outside_current_graph")

    def test_file_categories_and_git_blob_sizes_are_reported(self):
        report = build_inventory(self.root)
        by_path = {item["path"]: item for item in report["files"]}
        self.assertEqual(by_path["docs/guide.md"]["category"], "documentation")
        self.assertEqual(by_path["runtime/example.py"]["category"], "source_code")
        self.assertEqual(by_path["tests/test_example.py"]["category"], "test")
        self.assertEqual(by_path["assets/diagram.png"]["category"], "binary_asset")
        self.assertEqual(by_path["assets/diagram.png"]["size_bytes"], len(b"\x89PNG\r\n\x1a\nfixture"))

    def test_sensitive_path_candidate_is_flagged_without_content_disclosure(self):
        report = build_inventory(self.root)
        by_path = {item["path"]: item for item in report["files"]}
        self.assertTrue(by_path[".env.production"]["sensitive_path_candidate"])
        self.assertFalse(by_path["docs/guide.md"]["sensitive_path_candidate"])
        self.assertFalse(report["content_scanned"])
        self.assertNotIn("NOT_A_SECRET_FIXTURE", json.dumps(report))

    def test_invalid_revision_is_rejected(self):
        with self.assertRaises(InventoryError):
            build_inventory(self.root, revision="not-a-real-commit")

    def test_markdown_report_contains_revision_and_coverage_summary(self):
        report = build_inventory(self.root)
        rendered = render_markdown(report)
        self.assertIn(report["revision"], rendered)
        self.assertIn("Search coverage", rendered)
        self.assertIn("Graph coverage", rendered)

    def test_report_matches_versioned_json_schema(self):
        schema_path = REPOSITORY_ROOT / "schemas" / "repository-inventory.schema.json"
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
        Draft202012Validator(schema).validate(build_inventory(self.root))


if __name__ == "__main__":
    unittest.main()
