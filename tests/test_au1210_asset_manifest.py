"""Regression tests for AU1210 source-media manifest safety."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
ASSET_TOOL_DIR = ROOT / "docs" / "PHYSICAL_INTELLIGENCE" / "ASSETS"
sys.path.insert(0, str(ASSET_TOOL_DIR))
from verify_manifest import verify  # noqa: E402


def make_root(root: Path, *, repository_path: str = "docs/PHYSICAL_INTELLIGENCE/ASSETS/originals/AU1210-V3/board.jpg", status: str = "pending_upload") -> Path:
    manifest_path = root / "docs" / "PHYSICAL_INTELLIGENCE" / "ASSETS" / "asset-manifest.json"
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    data = b"board-photo"
    manifest = {
        "schema_version": "1.0.0",
        "case_id": "AU1210-V3",
        "repository_binary_status": "pending_upload",
        "assets": [{
            "asset_id": "AU1210V3-SRC-001",
            "role": "original_photo_front",
            "source_filename": "board.jpg",
            "repository_path": repository_path,
            "media_type": "image/jpeg",
            "width": 10,
            "height": 20,
            "bytes": len(data),
            "sha256": hashlib.sha256(data).hexdigest(),
            "status": status,
            "description": "Test fixture",
        }],
        "videos": [],
        "totals": {
            "source_photos": 1,
            "generated_visuals": 0,
            "videos_found": 0,
            "source_photo_bytes": len(data),
            "all_media_bytes": len(data),
        },
    }
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
    return manifest_path


class AU1210AssetManifestTests(unittest.TestCase):
    def test_repository_manifest_metadata_only_passes(self):
        errors, summary = verify(ROOT, metadata_only=True)
        self.assertEqual(errors, [])
        self.assertEqual(summary["total"], 6)
        self.assertGreaterEqual(summary["pending"], 0)

    def test_strict_mode_requires_pending_binary(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            make_root(root)
            errors, _ = verify(root, metadata_only=False)
            self.assertTrue(any("MISSING" in error for error in errors))

    def test_metadata_only_does_not_allow_path_traversal(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            make_root(root, repository_path="../../outside.jpg")
            errors, _ = verify(root, metadata_only=True)
            self.assertTrue(any("unsafe repository_path" in error for error in errors))

    def test_duplicate_asset_ids_are_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            manifest_path = make_root(root)
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            manifest["assets"].append(dict(manifest["assets"][0]))
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
            errors, _ = verify(root, metadata_only=True)
            self.assertTrue(any("duplicate asset_id" in error for error in errors))

    def test_present_file_must_match_size_and_hash(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            make_root(root, status="archived")
            asset = root / "docs" / "PHYSICAL_INTELLIGENCE" / "ASSETS" / "originals" / "AU1210-V3" / "board.jpg"
            asset.parent.mkdir(parents=True)
            asset.write_bytes(b"tampered")
            errors, _ = verify(root, metadata_only=True)
            self.assertTrue(any("SIZE_MISMATCH" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
