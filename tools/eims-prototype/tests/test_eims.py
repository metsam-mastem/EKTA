"""Integration tests for the EIMS local-first prototype CLI."""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / "eims.py"


class EIMSCLITests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.work = Path(self.temp.name)
        self.private = self.work / "issuer.pem"
        self.public = self.work / "issuer.pub.pem"
        self.manifest = self.work / "identity.json"
        self.qr = self.work / "identity.png"

    def tearDown(self):
        self.temp.cleanup()

    def run_cli(self, *args, input_text=None, expect=0):
        env = os.environ.copy()
        env["PYTHONPATH"] = str(ROOT) + os.pathsep + env.get("PYTHONPATH", "")
        result = subprocess.run(
            [sys.executable, str(CLI), *map(str, args)],
            input=input_text,
            text=True,
            capture_output=True,
            env=env,
        )
        self.assertEqual(
            result.returncode, expect,
            msg=f"Command failed: {args}\nstdout={result.stdout}\nstderr={result.stderr}",
        )
        return result

    def prepare_signed_manifest(self):
        self.run_cli(
            "keygen", "--private-key", self.private, "--public-key", self.public,
            input_text="correct horse battery\ncorrect horse battery\n",
        )
        self.run_cli(
            "create", "--serial", "1", "--domain", "HW", "--profile", "NFC",
            "--entity-type", "device", "--issuer", "ekta-test",
            "--key-id", "test-key-01", "--output", self.manifest,
        )
        self.run_cli(
            "sign", self.manifest, "--private-key", self.private,
            "--key-id", "test-key-01",
            input_text="correct horse battery\n",
        )

    def test_create_sign_verify_round_trip(self):
        self.prepare_signed_manifest()
        result = self.run_cli(
            "verify", self.manifest, "--public-key", self.public, "--key-id", "test-key-01"
        )
        self.assertIn("PASS", result.stdout)

    def test_tampered_manifest_is_rejected(self):
        self.prepare_signed_manifest()
        record = json.loads(self.manifest.read_text(encoding="utf-8"))
        record["class"] = "modified after signing"
        self.manifest.write_text(json.dumps(record), encoding="utf-8")
        result = self.run_cli("verify", self.manifest, "--public-key", self.public, expect=1)
        self.assertIn("digest mismatch", result.stderr)

    def test_revoked_identity_is_rejected(self):
        self.prepare_signed_manifest()
        record = json.loads(self.manifest.read_text(encoding="utf-8"))
        record["status"] = "revoked"
        self.manifest.write_text(json.dumps(record), encoding="utf-8")
        # Re-sign the revoked record so this test isolates status enforcement.
        self.run_cli(
            "sign", self.manifest, "--private-key", self.private,
            "--key-id", "test-key-01",
            input_text="correct horse battery\\n",
        )
        result = self.run_cli("verify", self.manifest, "--public-key", self.public, expect=1)
        self.assertIn("identity status is revoked", result.stderr)

    def test_qr_requires_signed_manifest(self):
        self.run_cli(
            "create", "--serial", "2", "--issuer", "ekta-test",
            "--key-id", "test-key-01", "--output", self.manifest,
        )
        result = self.run_cli("qr", self.manifest, "--output", self.qr, expect=1)
        self.assertIn("Sign the manifest", result.stderr)


if __name__ == "__main__":
    unittest.main()
