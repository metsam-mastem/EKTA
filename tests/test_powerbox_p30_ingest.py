"""Safety and byte-integrity tests for PowerBox P30 source-media ingestion."""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "tools" / "powerbox_p30" / "ingest_original_assets.py"


class PowerBoxP30IngestTests(unittest.TestCase):
    def _run(self, source: Path, destination: Path):
        return subprocess.run(
            [sys.executable, str(SCRIPT), "--source-dir", str(source), "--dest-dir", str(destination)],
            cwd=ROOT, capture_output=True, text=True, check=False,
        )

    def test_copies_bytes_and_records_sha256(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as temp:
            root = Path(temp)
            source = root / "incoming"
            destination = root / "assets"
            source.mkdir()
            original = b"original-image-bytes\x00\x01"
            (source / "board.jpg").write_bytes(original)
            result = self._run(source, destination)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            copied = destination / "board.jpg"
            self.assertEqual(copied.read_bytes(), original)
            manifest = json.loads((destination / "ingested-assets.json").read_text(encoding="utf-8"))
            self.assertTrue(manifest["assets"][0]["byte_identical_copy"])
            self.assertEqual(manifest["assets"][0]["size_bytes"], len(original))
            self.assertEqual(len(manifest["assets"][0]["sha256"]), 64)

    def test_refuses_to_overwrite_existing_file(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as temp:
            root = Path(temp)
            source, destination = root / "incoming", root / "assets"
            source.mkdir()
            destination.mkdir()
            (source / "board.jpg").write_bytes(b"new")
            (destination / "board.jpg").write_bytes(b"keep")
            result = self._run(source, destination)
            self.assertEqual(result.returncode, 1)
            self.assertEqual((destination / "board.jpg").read_bytes(), b"keep")

    def test_rejects_source_symlink(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as temp:
            root = Path(temp)
            source, destination = root / "incoming", root / "assets"
            source.mkdir()
            outside = root / "outside.jpg"
            outside.write_bytes(b"external")
            try:
                (source / "linked.jpg").symlink_to(outside)
            except (OSError, NotImplementedError):
                self.skipTest("symlinks are unavailable on this platform")
            result = self._run(source, destination)
            self.assertEqual(result.returncode, 1)
            self.assertFalse(destination.exists())

    def test_rejects_destination_outside_repository(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as temp, tempfile.TemporaryDirectory() as outside:
            source = Path(temp) / "incoming"
            source.mkdir()
            (source / "board.jpg").write_bytes(b"source")
            result = self._run(source, Path(outside) / "assets")
            self.assertEqual(result.returncode, 1)
            self.assertFalse((Path(outside) / "assets").exists())


if __name__ == "__main__":
    unittest.main()
