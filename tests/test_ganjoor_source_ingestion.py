from __future__ import annotations

import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT_DIR = ROOT / "sources" / "ganjoor_ingestion" / "scripts"
sys.path.insert(0, str(SCRIPT_DIR))

from parse_zips_to_sources import (  # noqa: E402
    archive_root_prefix,
    extract_archive,
    relative_member,
    safe_relative_member,
)


class GanjoorSourceIngestionTests(unittest.TestCase):
    def test_rejects_posix_and_windows_traversal(self):
        for value in ("../escape.txt", "/absolute.txt", r"..\escape.txt", r"..\\escape.txt", r"\\server\share\file", "C:/escape.txt"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                safe_relative_member(value)

    def test_strips_only_a_single_archive_root(self):
        infos = [
            zipfile.ZipInfo("project-main/README.md"),
            zipfile.ZipInfo("project-main/data/file.json"),
        ]
        root = archive_root_prefix(infos)
        self.assertEqual(root, "project-main")
        self.assertEqual(str(relative_member("project-main/data/file.json", root)),
                         "data/file.json")

    def test_rejects_multi_root_archive(self):
        infos = [zipfile.ZipInfo("one/a.txt"), zipfile.ZipInfo("two/b.txt")]
        with self.assertRaisesRegex(ValueError, "INVALID_ARCHIVE_LAYOUT"):
            archive_root_prefix(infos)

    def test_extracts_regular_file_and_builds_hash_catalog(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            archive_path = base / "source.zip"
            with zipfile.ZipFile(archive_path, "w") as archive:
                archive.writestr("source-main/data/poems.json", '{"poems": []}')
                archive.writestr("source-main/README.md", "source")
            import parse_zips_to_sources as module
            old_repos, old_data = module.REPOS, module.DATA
            try:
                module.REPOS = base / "repos"
                module.DATA = base / "data"
                report = extract_archive("source", archive_path, 1024, 4096, {})
            finally:
                module.REPOS, module.DATA = old_repos, old_data
            self.assertEqual(report["error_count"], 0)
            self.assertEqual(report["extracted_count"], 2)
            self.assertEqual(report["data_files_count"], 1)
            self.assertTrue((base / "repos/source/README.md").is_file())
            self.assertTrue((base / "data/source/data/poems.json").is_file())

    def test_rejects_symlink_archive_entry(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            archive_path = base / "symlink.zip"
            info = zipfile.ZipInfo("source-main/link")
            info.create_system = 3
            info.external_attr = (0o120777 << 16)
            with zipfile.ZipFile(archive_path, "w") as archive:
                archive.writestr(info, "../../outside")
            import parse_zips_to_sources as module
            old_repos, old_data = module.REPOS, module.DATA
            try:
                module.REPOS = base / "repos"
                module.DATA = base / "data"
                report = extract_archive("source", archive_path, 1024, 4096, {})
            finally:
                module.REPOS, module.DATA = old_repos, old_data
            self.assertEqual(report["extracted_count"], 0)
            self.assertGreater(report["error_count"], 0)


if __name__ == "__main__":
    unittest.main()
