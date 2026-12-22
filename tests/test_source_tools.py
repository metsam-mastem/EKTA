from __future__ import annotations

import json
import subprocess
import tempfile
import unittest
import zipfile
from datetime import datetime, timezone
from pathlib import Path

from ekta_runtime.source_tools import (
    SourceToolError,
    curate_text_records,
    inspect_archive,
    inspect_repository,
    safe_project_path,
    split_instruction_pairs,
)


class SourceToolsTests(unittest.TestCase):
    def test_archive_inspection_is_non_extracting_and_hashes_source(self):
        with tempfile.TemporaryDirectory() as temp:
            archive = Path(temp) / "sample.zip"
            with zipfile.ZipFile(archive, "w") as bundle:
                bundle.writestr("sample/README.md", "# sample")
                bundle.writestr("sample/LICENSE", "MIT")
                bundle.writestr("sample/.env.local", "TOKEN=not-a-real-secret")
                bundle.writestr("../escape.txt", "unsafe")
            result = inspect_archive(archive)
            self.assertEqual(result["file_count"], 4)
            self.assertEqual(len(result["sha256"]), 64)
            self.assertFalse(result["extraction_performed"])
            self.assertIn("sample/.env.local", result["possible_secret_files"])
            self.assertIn("../escape.txt", result["unsafe_paths"])

    def test_curator_preserves_first_occurrence_and_reports_duplicates(self):
        result = curate_text_records(
            ["Alpha beta gamma", "alpha beta gamma", "Different record"],
            similarity_threshold=1.0,
        )
        self.assertEqual(result["records"], ["Alpha beta gamma", "Different record"])
        self.assertEqual(result["duplicate_indexes"], [1])

    def test_curator_rejects_excessive_or_invalid_threshold(self):
        with self.assertRaises(SourceToolError):
            curate_text_records(["x"], similarity_threshold=0.2)
        with self.assertRaises(SourceToolError):
            curate_text_records(["x"] * 5001)

    def test_instruction_split_is_reproducible(self):
        records = ["one\tfirst", "two\tsecond", "three\tthird", "invalid"]
        first = split_instruction_pairs(records, validation_ratio=0.34, seed=7)
        second = split_instruction_pairs(records, validation_ratio=0.34, seed=7)
        self.assertEqual(first, second)
        self.assertEqual(len(first["train"]) + len(first["validation"]), 3)

    def test_project_path_rejects_traversal_and_accepts_child(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "src").mkdir()
            self.assertEqual(safe_project_path(root, "src/main.py"), root / "src" / "main.py")
            with self.assertRaises(SourceToolError):
                safe_project_path(root, "../outside.txt")
            with self.assertRaises(SourceToolError):
                safe_project_path(root, r"C:\outside.txt")
            with self.assertRaises(SourceToolError):
                safe_project_path(root, r"..\outside.txt")

    def test_repository_activity_is_local_and_non_mutating(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            subprocess.run(["git", "init", "-q", str(root)], check=True)
            subprocess.run(["git", "-C", str(root), "config", "user.email", "test@example.invalid"], check=True)
            subprocess.run(["git", "-C", str(root), "config", "user.name", "EKTA Test"], check=True)
            (root / "sample.py").write_text("print('ok')\n", encoding="utf-8")
            subprocess.run(["git", "-C", str(root), "add", "sample.py"], check=True)
            subprocess.run(["git", "-C", str(root), "commit", "-qm", "initial"], check=True)
            result = inspect_repository(root, now=datetime.now(timezone.utc))
            self.assertEqual(result["tracked_file_count"], 1)
            self.assertEqual(result["commit_count_30d"], 1)
            self.assertFalse(result["remote_access"])
            self.assertFalse(result["mutated"])


if __name__ == "__main__":
    unittest.main()
