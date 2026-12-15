#!/usr/bin/env python3
"""Byte-preserving ingestion of original PowerBox P30 image assets.

Place original, unmodified files in an incoming directory, then run:
  python tools/powerbox_p30/ingest_original_assets.py --source-dir incoming/powerbox-p30

Files are copied byte-for-byte; no resizing, conversion, or recompression occurs.
The script refuses to overwrite an existing destination file.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import mimetypes
import shutil
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_DEST = ROOT / "assets/powerbox-p30/originals"


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-dir", type=Path, required=True)
    parser.add_argument("--dest-dir", type=Path, default=DEFAULT_DEST)
    args = parser.parse_args()

    source = args.source_dir.resolve()
    destination = args.dest_dir.resolve()
    if not source.is_dir():
        parser.error(f"source directory does not exist: {source}")

    candidates = sorted(p for p in source.iterdir() if p.is_file())
    if not candidates:
        parser.error(f"no files found in: {source}")

    destination.mkdir(parents=True, exist_ok=True)
    records = []
    for original in candidates:
        target = destination / original.name
        if target.exists():
            raise FileExistsError(f"refusing to overwrite: {target}")
        shutil.copyfile(original, target)
        records.append({
            "filename": original.name,
            "mime_type": mimetypes.guess_type(original.name)[0] or "application/octet-stream",
            "size_bytes": target.stat().st_size,
            "sha256": sha256_file(target),
            "source_name": str(original.name),
            "ingested_at_utc": datetime.now(timezone.utc).isoformat(),
            "byte_identical_copy": sha256_file(original) == sha256_file(target),
        })

    manifest = {
        "schema_version": "1.0.0",
        "project": "EKTA PowerBox P30",
        "provenance_note": "Original files copied byte-for-byte; no image transformations performed.",
        "assets": records,
    }
    manifest_path = destination / "ingested-assets.json"
    if manifest_path.exists():
        raise FileExistsError(f"refusing to overwrite manifest: {manifest_path}")
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Ingested {len(records)} original file(s) into {destination}")
    print(f"Manifest: {manifest_path.relative_to(ROOT)}")
    if not all(item["byte_identical_copy"] for item in records):
        raise RuntimeError("hash mismatch detected after copy")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
