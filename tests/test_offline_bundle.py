"""Executable tests for the offline wheelhouse tool."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from ekta_runtime.offline_bundle import (
    MANIFEST_NAME,
    build_bundle,
    install_bundle,
    verify_bundle,
)


def write_bundle(root: Path, *, profile: str = "core") -> Path:
    artifact = root / "sample-1.0-py3-none-any.whl"
    artifact.write_bytes(b"wheel bytes")
    manifest = {
        "schema_version": "1.0.0",
        "project": "ekta-runtime",
        "profile": profile,
        "artifact_format": "wheel",
        "hash_algorithm": "sha256",
        "artifacts": [{
            "file": artifact.name,
            "size": artifact.stat().st_size,
            "sha256": hashlib.sha256(artifact.read_bytes()).hexdigest(),
        }],
    }
    (root / MANIFEST_NAME).write_text(json.dumps(manifest), encoding="utf-8")
    return artifact


class OfflineBundleTests(unittest.TestCase):
    def test_verifies_hash_and_size(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            write_bundle(root)
            self.assertEqual(verify_bundle(root), [])

    def test_detects_tampering(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            artifact = write_bundle(root)
            artifact.write_bytes(b"tampered")
            self.assertIn("Size mismatch", " ".join(verify_bundle(root)))

    def test_rejects_unlisted_wheel_and_non_wheel_files(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            write_bundle(root)
            (root / "extra-1.0-py3-none-any.whl").write_bytes(b"extra")
            (root / "notes.txt").write_text("unexpected", encoding="utf-8")
            errors = verify_bundle(root)
            self.assertTrue(any("Unlisted file" in error for error in errors))

    def test_rejects_duplicate_manifest_names(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            artifact = write_bundle(root)
            manifest_path = root / MANIFEST_NAME
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            manifest["artifacts"].append(dict(manifest["artifacts"][0]))
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
            self.assertTrue(any("Duplicate wheel filename" in e for e in verify_bundle(root)))

    def test_rejects_unsafe_manifest_path(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            write_bundle(root)
            manifest_path = root / MANIFEST_NAME
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            manifest["artifacts"][0]["file"] = "../outside.whl"
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
            self.assertTrue(any("Invalid wheel filename" in e for e in verify_bundle(root)))

    def test_rejects_symlink_artifacts(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            artifact = write_bundle(root)
            original = root / "original.whl"
            artifact.rename(original)
            artifact.symlink_to(original.name)
            errors = verify_bundle(root)
            self.assertTrue(any("Symlink artifact" in e or "Symlink in wheelhouse" in e for e in errors))

    def test_install_refuses_profile_mismatch_before_pip(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            write_bundle(root, profile="dev")
            with patch("ekta_runtime.offline_bundle.subprocess.run") as run:
                with self.assertRaisesRegex(ValueError, "profile mismatch"):
                    install_bundle(root, "core")
                run.assert_not_called()

    def test_build_refuses_any_existing_output_content(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "pyproject.toml").write_text("[project]\nname='x'\n", encoding="utf-8")
            output = root / "wheelhouse"
            output.mkdir()
            (output / "leftover.txt").write_text("keep", encoding="utf-8")
            with patch("ekta_runtime.offline_bundle.subprocess.run") as run:
                with self.assertRaisesRegex(FileExistsError, "must be empty"):
                    build_bundle(root, output, "core")
                run.assert_not_called()

    def test_build_creates_manifest_from_downloaded_wheels(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "pyproject.toml").write_text("[project]\nname='x'\n", encoding="utf-8")
            output = root / "wheelhouse"

            def fake_download(command, **kwargs):
                output.mkdir(parents=True, exist_ok=True)
                (output / "sample-1.0-py3-none-any.whl").write_bytes(b"wheel")

            with patch("ekta_runtime.offline_bundle.subprocess.run", side_effect=fake_download):
                manifest_path = build_bundle(root, output, "core")
            self.assertTrue(manifest_path.is_file())
            self.assertEqual(verify_bundle(output), [])


if __name__ == "__main__":
    unittest.main()
