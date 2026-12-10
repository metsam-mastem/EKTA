#!/usr/bin/env python3
"""Deterministic, local-first Instagram URL intake for EKTA.

This module registers a URL and creates a provenance-bearing manifest. It does
not fetch Instagram pages or media; acquisition is a separate, policy-aware step.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

from ekta_runtime.instagram_urls import IntakeError, normalize_instagram_url


def create_intake_record(raw_url: str, archive_root: str | Path) -> dict:
    canonical_url, content_type, source_identifier = normalize_instagram_url(raw_url)
    record_id = "ICI-" + hashlib.sha256(canonical_url.encode("utf-8")).hexdigest()[:16].upper()
    now = datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
    record = {
        "schema_version": "1.0.0",
        "record_id": record_id,
        "platform": "instagram",
        "content_type": content_type,
        "source_url": canonical_url,
        "source_identifier": source_identifier,
        "captured_at": now,
        "intake_status": "QUEUED",
        "acquisition_status": "NOT_RUN",
        "analysis_status": "NOT_RUN",
        "media_status": "NOT_PRESENT",
        "rights_review": "REQUIRED",
        "provenance": {
            "submitted_url": raw_url.strip(),
            "canonicalization": "instagram-url-normalizer/0.1.0",
            "capture_method": "user-submitted-url",
        },
        "assets": [],
        "notes": [],
    }
    destination = Path(archive_root).expanduser() / "instagram" / record_id
    destination.mkdir(parents=True, exist_ok=True)
    record_path = destination / "record.json"
    if record_path.exists():
        return json.loads(record_path.read_text(encoding="utf-8"))
    temp_path = record_path.with_suffix(".json.tmp")
    temp_path.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temp_path.replace(record_path)
    return record


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Register an Instagram URL in the EKTA local archive.")
    parser.add_argument("url", help="Instagram post, reel, story, profile, or shared URL")
    parser.add_argument("--archive-root", default=".ekta/archive", help="Local archive root")
    args = parser.parse_args(argv)
    try:
        record = create_intake_record(args.url, args.archive_root)
    except (IntakeError, OSError, json.JSONDecodeError) as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 2
    print(json.dumps(record, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
