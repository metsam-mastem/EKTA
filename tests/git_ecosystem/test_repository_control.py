import json
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import subprocess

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
verify_backup_signature = MODULE.verify_backup_signature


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

    def test_requires_a_valid_signature_from_the_trusted_key(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            report = root / "verification.json"
            signature = root / "verification.json.sig"
            public_key = root / "trusted-public.pem"
            for item in (report, signature, public_key):
                item.write_text("test", encoding="utf-8")
            completed = subprocess.CompletedProcess(args=[], returncode=0, stdout="Verified OK", stderr="")
            with patch.object(MODULE.subprocess, "run", return_value=completed):
                verify_backup_signature(report, signature, public_key)

    def test_rejects_an_invalid_backup_signature(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            report = root / "verification.json"
            signature = root / "verification.json.sig"
            public_key = root / "trusted-public.pem"
            for item in (report, signature, public_key):
                item.write_text("test", encoding="utf-8")
            completed = subprocess.CompletedProcess(args=[], returncode=1, stdout="Verification failure", stderr="")
            with patch.object(MODULE.subprocess, "run", return_value=completed):
                with self.assertRaisesRegex(ControlError, "signature"):
                    verify_backup_signature(report, signature, public_key)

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


    @unittest.skipUnless(shutil.which("openssl"), "OpenSSL is required for cryptographic integration test")
    def test_real_openssl_signature_verification_and_tamper_detection(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            private_key = root / "private.pem"
            public_key = root / "public.pem"
            report = root / "verification.json"
            signature = root / "verification.sig"
            report.write_text(
                json.dumps({"repository": "metsam-mastem/EKTA", "backup_status": "verified"}),
                encoding="utf-8",
            )

            commands = [
                ["openssl", "genpkey", "-algorithm", "RSA", "-pkeyopt", "rsa_keygen_bits:2048",
                 "-out", str(private_key)],
                ["openssl", "pkey", "-in", str(private_key), "-pubout", "-out", str(public_key)],
                ["openssl", "dgst", "-sha256", "-sign", str(private_key),
                 "-out", str(signature), str(report)],
            ]
            for command in commands:
                completed = subprocess.run(command, capture_output=True, text=True, check=False)
                self.assertEqual(completed.returncode, 0, completed.stderr)

            verify_backup_signature(report, signature, public_key)

            report.write_text('{"repository":"attacker/other"}', encoding="utf-8")
            with self.assertRaisesRegex(ControlError, "signature"):
                verify_backup_signature(report, signature, public_key)


if __name__ == "__main__":
    unittest.main()
