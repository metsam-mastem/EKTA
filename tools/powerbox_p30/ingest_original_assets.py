#!/usr/bin/env python3
"""Byte-preserving ingestion of original PowerBox P30 media.

Original files are copied byte-for-byte into assets/powerbox-p30/originals.
No resize, conversion, annotation or recompression is performed.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import mimetypes
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_DEST = ROOT / "assets/powerbox-p30/originals"
MANIFEST_NAME = "ingested-assets.json"


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def ingest(source_dir: Path, dest_dir: Path) -> tuple[Path, list[dict[str, object]]]:
    requested_source = Path(source_dir)
    requested_dest = Path(dest_dir)
    if requested_source.is_symlink():
        raise ValueError(f"source directory cannot be a symlink: {requested_source}")
    if requested_dest.is_symlink():
        raise ValueError(f"destination directory cannot be a symlink: {requested_dest}")
    source = requested_source.resolve()
    destination = requested_dest.resolve()
    if not source.is_dir():
        raise FileNotFoundError(f"source directory does not exist: {source}")
    try:
        destination.relative_to(ROOT)
    except ValueError as exc:
        raise ValueError(f"destination must be inside this repository: {destination}") from exc
    if destination == source or source in destination.parents:
        raise ValueError("destination cannot be the source directory or a child of it")

    entries = sorted(source.iterdir())
    symlinks = [entry.name for entry in entries if entry.is_symlink()]
    if symlinks:
        raise ValueError(f"source directory contains symlinks: {symlinks}")
    candidates = [entry for entry in entries if entry.is_file()]
    if not candidates:
        raise ValueError(f"no regular files found in: {source}")

    for original in candidates:
        if not original.name or "\\" in original.name or "/" in original.name or ":" in original.name:
            raise ValueError(f"unsafe source filename: {original.name!r}")

    destination.mkdir(parents=True, exist_ok=True)
    manifest_path = destination / MANIFEST_NAME
    if manifest_path.exists() or manifest_path.is_symlink():
        raise FileExistsError(f"refusing to overwrite manifest: {manifest_path}")
    targets = [destination / original.name for original in candidates]
    conflicts = [target for target in targets if target.exists() or target.is_symlink()]
    if conflicts:
        raise FileExistsError(f"refusing to overwrite existing destination(s): {conflicts}")

    records: list[dict[str, object]] = []
    created: list[Path] = []
    manifest_created = False
    try:
        for original, target in zip(candidates, targets):
            source_hash = sha256_file(original)
            with original.open("rb") as input_stream, target.open("xb") as output_stream:
                shutil.copyfileobj(input_stream, output_stream, length=1024 * 1024)
            created.append(target)
            target_hash = sha256_file(target)
            if source_hash != target_hash:
                raise RuntimeError(f"byte verification failed after copy: {original.name}")
            records.append({
                "filename": original.name,
                "mime_type": mimetypes.guess_type(original.name)[0] or "application/octet-stream",
                "size_bytes": target.stat().st_size,
                "sha256": target_hash,
                "source_name": original.name,
                "ingested_at_utc": datetime.now(timezone.utc).isoformat(),
                "byte_identical_copy": True,
            })

        manifest = {
            "schema_version": "1.0.0",
            "project": "EKTA PowerBox P30",
            "provenance_note": "Original files copied byte-for-byte; no image transformations performed.",
            "assets": records,
        }
        with manifest_path.open("x", encoding="utf-8") as stream:
            manifest_created = True
            json.dump(manifest, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
    except Exception:
        if manifest_created and manifest_path.exists():
            manifest_path.unlink()
        for target in created:
            if target.exists() and not target.is_symlink():
                target.unlink()
        raise
    return manifest_path, records


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-dir", type=Path, required=True)
    parser.add_argument("--dest-dir", type=Path, default=DEFAULT_DEST)
    args = parser.parse_args()
    try:
        manifest, records = ingest(args.source_dir, args.dest_dir)
    except (OSError, ValueError, RuntimeError) as exc:
        print(f"PowerBox P30 asset intake: FAIL: {exc}", file=sys.stderr)
        return 1
    print(f"Ingested {len(records)} original file(s).")
    print(f"Manifest: {manifest.relative_to(ROOT).as_posix()}")
    print("All copies are byte-identical; originals were not transformed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
