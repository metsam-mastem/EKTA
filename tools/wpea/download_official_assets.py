#!/usr/bin/env python3
"""Download selected official WordPress artifacts into an ignored local cache.

This utility never executes PHP, never extracts archives and never writes into Git
tracked source directories. It records SHA-256 and basic file metadata.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import os
from pathlib import Path
import tempfile
import urllib.request
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[2]
CATALOG = ROOT / "docs/WORDPRESS_ENGINEERING_ATLAS/sources.json"
CACHE = ROOT / "artifacts/cache/wordpress"
ALLOWED = {
    "WPEA-DIST-CORE-001": ("https://wordpress.org/latest.zip", ".zip"),
    "WPEA-DIST-CLI-001": ("https://raw.githubusercontent.com/wp-cli/builds/gh-pages/phar/wp-cli.phar", ".phar"),
}

def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def download(resource_id: str) -> dict:
    if resource_id not in ALLOWED:
        raise ValueError(f"Resource is not allow-listed: {resource_id}")
    url, suffix = ALLOWED[resource_id]
    CACHE.mkdir(parents=True, exist_ok=True)
    target = CACHE / f"{resource_id}{suffix}"
    fd, temp_name = tempfile.mkstemp(prefix=".download-", dir=CACHE)
    os.close(fd)
    temp = Path(temp_name)
    try:
        request = urllib.request.Request(url, headers={"User-Agent": "EKTA-WPEA-resource-fetcher/0.1"})
        with urllib.request.urlopen(request, timeout=60) as response, temp.open("wb") as out:
            final_url = response.geturl()
            if not final_url.startswith("https://"):
                raise RuntimeError("Refusing non-HTTPS final URL")
            while True:
                chunk = response.read(1024 * 1024)
                if not chunk:
                    break
                out.write(chunk)
        digest = sha256(temp)
        size = temp.stat().st_size
        if size == 0:
            raise RuntimeError("Downloaded artifact is empty")
        if suffix == ".zip":
            import zipfile
            if not zipfile.is_zipfile(temp):
                raise RuntimeError("Core distribution is not a valid ZIP archive")
        os.replace(temp, target)
        record = {
            "resource_id": resource_id,
            "requested_url": url,
            "final_url": final_url,
            "retrieved_at": datetime.now(timezone.utc).isoformat(),
            "file": str(target.relative_to(ROOT)),
            "size_bytes": size,
            "sha256": digest,
            "publisher_checksum_verified": False,
            "status": "ACQUIRED_NOT_PUBLISHER_CHECKSUM_VERIFIED",
        }
        manifest = CACHE / "acquisition-manifest.json"
        existing = json.loads(manifest.read_text("utf-8")) if manifest.exists() else {"artifacts": []}
        existing["artifacts"] = [x for x in existing["artifacts"] if x.get("resource_id") != resource_id]
        existing["artifacts"].append(record)
        manifest.write_text(json.dumps(existing, indent=2) + "\n", encoding="utf-8")
        return record
    finally:
        if temp.exists():
            temp.unlink()

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("resource_id", choices=sorted(ALLOWED))
    args = parser.parse_args()
    print(json.dumps(download(args.resource_id), indent=2))

if __name__ == "__main__":
    main()
