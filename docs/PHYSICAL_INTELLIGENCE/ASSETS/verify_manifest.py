#!/usr/bin/env python3
"""Verify immutable source-media files against the Physical Intelligence manifest."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import sys

def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".", help="repository root")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    manifest_path = root / "docs/PHYSICAL_INTELLIGENCE/ASSETS/asset-manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    failures = 0
    for item in manifest.get("assets", []):
        path = root / item["repository_path"]
        if not path.is_file():
            print(f"MISSING  {item['asset_id']}  {item['repository_path']}")
            failures += 1
            continue
        actual_size = path.stat().st_size
        actual_hash = sha256(path)
        ok = actual_size == item["bytes"] and actual_hash == item["sha256"]
        print(f"{'OK' if ok else 'MISMATCH'}  {item['asset_id']}  bytes={actual_size} sha256={actual_hash}")
        if not ok:
            failures += 1
    print(f"\nVerified: {len(manifest.get('assets', [])) - failures}/{len(manifest.get('assets', []))}")
    return 1 if failures else 0

if __name__ == "__main__":
    sys.exit(main())
