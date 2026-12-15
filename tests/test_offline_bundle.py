"""Executable tests for the offline wheelhouse tool."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from ekta_runtime.offline_bundle import MANIFEST_NAME, verify_bundle


class OfflineBundleTests(unittest.TestCase):
    def test_verifies_hash_and_size(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            artifact = root / "sample-1.0-py3-none-any.whl"
            artifact.write_bytes(b"wheel bytes")
            manifest = {
                "schema_version": "1.0.0",
                "hash_algorithm": "sha256",
                "artifacts": [{
                    "file": artifact.name,
                    "size": artifact.stat().st_size,
                    "sha256": hashlib.sha256(artifact.read_bytes()).hexdigest(),
                }],
            }
            (root / MANIFEST_NAME).write_text(json.dumps(manifest), encoding="utf-8")
            self.assertEqual(verify_bundle(root), [])

    def test_detects_tampering(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            artifact = root / "sample-1.0-py3-none-any.whl"
            artifact.write_bytes(b"original")
            manifest = {
                "hash_algorithm": "sha256",
                "artifacts": [{
                    "file": artifact.name,
                    "size": artifact.stat().st_size,
                    "sha256": hashlib.sha256(artifact.read_bytes()).hexdigest(),
                }],
            }
            (root / MANIFEST_NAME).write_text(json.dumps(manifest), encoding="utf-8")
            artifact.write_bytes(b"tampered")
            self.assertIn("SHA-256 mismatch", " ".join(verify_bundle(root)))

    def test_rejects_unlisted_wheels(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "extra-1.0-py3-none-any.whl").write_bytes(b"extra")
            (root / MANIFEST_NAME).write_text(
                json.dumps({"hash_algorithm": "sha256", "artifacts": [{
                    "file": "listed-1.0-py3-none-any.whl", "size": 1, "sha256": "0" * 64
                }]}),
                encoding="utf-8",
            )
            errors = verify_bundle(root)
            self.assertTrue(any("Unlisted wheel artifact" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
