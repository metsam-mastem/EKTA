#!/usr/bin/env python3
"""Verify immutable Physical Intelligence source media against its manifest.

Default mode requires every binary to be present and byte-identical.
--metadata-only validates manifest structure and permits only explicitly
pending_upload files to be absent; it never marks them archived.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import sys
from typing import Any

MANIFEST_RELATIVE = Path("docs/PHYSICAL_INTELLIGENCE/ASSETS/asset-manifest.json")
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def safe_repository_path(root: Path, raw: Any) -> Path:
    if not isinstance(raw, str) or not raw or "\\" in raw:
        raise ValueError(f"invalid repository_path: {raw!r}")
    parts = raw.split("/")
    if any(part in {"", ".", ".."} for part in parts):
        raise ValueError(f"unsafe repository_path: {raw!r}")
    relative = PurePosixPath(raw)
    if relative.is_absolute():
        raise ValueError(f"absolute repository_path is not allowed: {raw!r}")
    candidate = root.joinpath(*relative.parts)
    resolved = candidate.resolve()
    try:
        resolved.relative_to(root)
    except ValueError as exc:
        raise ValueError(f"repository_path escapes root: {raw!r}") from exc
    cursor = root
    for part in relative.parts:
        cursor = cursor / part
        if cursor.is_symlink():
            raise ValueError(f"symlink path component is not allowed: {raw!r}")
    return candidate


def verify(root: Path, metadata_only: bool = False) -> tuple[list[str], dict[str, int]]:
    root = Path(root).resolve()
    manifest_path = root / MANIFEST_RELATIVE
    if manifest_path.is_symlink() or not manifest_path.is_file():
        return [f"missing regular manifest: {MANIFEST_RELATIVE.as_posix()}"], {
            "total": 0, "verified": 0, "pending": 0, "missing": 0
        }
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"manifest read failed: {exc}"], {"total": 0, "verified": 0, "pending": 0, "missing": 0}
    if not isinstance(manifest, dict) or manifest.get("schema_version") != "1.0.0":
        return ["unsupported manifest object or schema_version"], {
            "total": 0, "verified": 0, "pending": 0, "missing": 0
        }
    assets = manifest.get("assets")
    if not isinstance(assets, list) or not assets:
        return ["manifest assets must be a non-empty list"], {
            "total": 0, "verified": 0, "pending": 0, "missing": 0
        }

    errors: list[str] = []
    summary = {"total": len(assets), "verified": 0, "pending": 0, "missing": 0}
    seen_ids: set[str] = set()
    seen_paths: set[str] = set()
    for item in assets:
        if not isinstance(item, dict):
            errors.append(f"invalid asset entry: {item!r}")
            continue
        asset_id = item.get("asset_id")
        if not isinstance(asset_id, str) or not asset_id or asset_id in seen_ids:
            errors.append(f"missing or duplicate asset_id: {asset_id!r}")
        else:
            seen_ids.add(asset_id)
        raw_path = item.get("repository_path")
        try:
            path = safe_repository_path(root, raw_path)
        except ValueError as exc:
            errors.append(f"{asset_id or 'unknown'}: {exc}")
            continue
        if raw_path in seen_paths:
            errors.append(f"duplicate repository_path: {raw_path}")
        seen_paths.add(raw_path)

        size = item.get("bytes")
        digest = item.get("sha256")
        status = item.get("status")
        if isinstance(size, bool) or not isinstance(size, int) or size < 0:
            errors.append(f"{asset_id}: invalid byte count")
            continue
        if not isinstance(digest, str) or not SHA256_RE.fullmatch(digest):
            errors.append(f"{asset_id}: invalid SHA-256")
            continue
        if status not in {"pending_upload", "archived", "derived"}:
            errors.append(f"{asset_id}: invalid status {status!r}")
            continue

        if not path.is_file():
            summary["missing"] += 1
            if metadata_only and status == "pending_upload":
                summary["pending"] += 1
                print(f"PENDING_UPLOAD  {asset_id}  {raw_path}")
            else:
                errors.append(f"MISSING  {asset_id}  {raw_path}")
            continue

        actual_size = path.stat().st_size
        actual_hash = sha256(path)
        if actual_size != size:
            errors.append(f"SIZE_MISMATCH  {asset_id}  expected={size} actual={actual_size}")
        elif actual_hash != digest:
            errors.append(f"HASH_MISMATCH  {asset_id}  expected={digest} actual={actual_hash}")
        else:
            summary["verified"] += 1
            print(f"OK  {asset_id}  bytes={actual_size} sha256={actual_hash}")

    known_ids = seen_ids
    for item in assets:
        if isinstance(item, dict):
            for parent_id in item.get("parent_asset_ids", []):
                if parent_id not in known_ids:
                    errors.append(f"{item.get('asset_id')}: unknown parent asset ID {parent_id!r}")

    totals = manifest.get("totals", {})
    if isinstance(totals, dict):
        photos = [x for x in assets if isinstance(x, dict) and str(x.get("role", "")).startswith("original_photo")]
        generated = [x for x in assets if isinstance(x, dict) and x.get("role") == "generated_poster"]
        expected = {
            "source_photos": len(photos),
            "generated_visuals": len(generated),
            "videos_found": len(manifest.get("videos", [])),
            "source_photo_bytes": sum(x.get("bytes", 0) for x in photos if isinstance(x.get("bytes"), int)),
            "all_media_bytes": sum(x.get("bytes", 0) for x in assets if isinstance(x.get("bytes"), int)),
        }
        for key, value in expected.items():
            if key in totals and totals[key] != value:
                errors.append(f"manifest totals mismatch for {key}: expected {value}, found {totals[key]}")
    return errors, summary


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument(
        "--metadata-only", action="store_true",
        help="allow absent assets only when explicitly marked pending_upload",
    )
    args = parser.parse_args()
    errors, summary = verify(args.root, metadata_only=args.metadata_only)
    print(
        f"\nAssets: {summary['total']} total; {summary['verified']} byte-verified; "
        f"{summary['pending']} pending upload; {summary['missing']} missing."
    )
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print("Manifest validation: PASS" if args.metadata_only else "Asset verification: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
