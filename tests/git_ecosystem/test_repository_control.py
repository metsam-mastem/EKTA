import json
import tempfile
import unittest
from pathlib import Path

import importlib.util

ROOT = Path(__file__).resolve().parents[2]
MODULE_PATH = ROOT / "tools" / "git-ecosystem" / "repository_control.py"
SPEC = importlib.util.spec_from_file_location("repository_control", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(MODULE)
ControlError = MODULE.ControlError
parse_full_name = MODULE.parse_full_name
validate_backup_report = MODULE.validate_backup_report


class RepositoryNameTests(unittest.TestCase):
    def test_accepts_valid_owner_and_repository(self):
        self.assertEqual(parse_full_name("metsam-mastem/EKTA"), ("metsam-mastem", "EKTA"))

    def test_rejects_missing_or_extra_segments(self):
        for value in ("EKTA", "owner/repo/extra", "/repo", "owner/"):
            with self.subTest(value=value), self.assertRaises(ControlError):
                parse_full_name(value)

    def test_rejects_invalid_owner_characters(self):
        with self.assertRaises(ControlError):
            parse_full_name("bad_owner/repo")


class BackupGateTests(unittest.TestCase):
    def test_accepts_complete_verified_backup_report(self):
        report = {
            "repository": "metsam-mastem/EKTA",
            "backup_status": "verified",
            "restore_test": "pass",
            "sha256_verified": True,
            "lfs_verified": True,
            "metadata_export_complete": True,
            "owner_approval": True,
        }
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "verification.json"
            path.write_text(json.dumps(report), encoding="utf-8")
            self.assertEqual(validate_backup_report(path, "metsam-mastem/EKTA"), report)

    def test_rejects_missing_restore_evidence(self):
        report = {
            "repository": "metsam-mastem/EKTA",
            "backup_status": "verified",
            "sha256_verified": True,
            "lfs_verified": True,
            "metadata_export_complete": True,
            "owner_approval": True,
        }
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "verification.json"
            path.write_text(json.dumps(report), encoding="utf-8")
            with self.assertRaisesRegex(ControlError, "restore_test"):
                validate_backup_report(path, "metsam-mastem/EKTA")

    def test_rejects_report_for_another_repository(self):
        report = {
            "repository": "someone/else",
            "backup_status": "verified",
            "restore_test": "pass",
            "sha256_verified": True,
            "lfs_verified": True,
            "metadata_export_complete": True,
            "owner_approval": True,
        }
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "verification.json"
            path.write_text(json.dumps(report), encoding="utf-8")
            with self.assertRaisesRegex(ControlError, "repository"):
                validate_backup_report(path, "metsam-mastem/EKTA")


if __name__ == "__main__":
    unittest.main()
