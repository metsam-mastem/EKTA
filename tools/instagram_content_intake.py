#!/usr/bin/env python3
"""Deterministic, local-first Instagram URL intake for EKTA.

This module registers a URL and creates a provenance-bearing manifest. It does
not fetch Instagram pages or media; acquisition is a separate, policy-aware step.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit

ALLOWED_HOSTS = {"instagram.com", "www.instagram.com", "m.instagram.com", "instagr.am", "www.instagr.am"}
IDENTIFIER_RE = re.compile(r"^[A-Za-z0-9_.-]{1,128}$")


class IntakeError(ValueError):
    """Raised when an input URL is invalid or outside the supported scope."""


def normalize_instagram_url(raw_url: str) -> tuple[str, str, str | None]:
    candidate = raw_url.strip()
    if not candidate:
        raise IntakeError("URL is empty")
    if "://" not in candidate:
        candidate = "https://" + candidate
    try:
        parts = urlsplit(candidate)
        port = parts.port
    except ValueError as exc:
        raise IntakeError(f"Invalid URL: {exc}") from exc
    host = (parts.hostname or "").lower()
    if parts.scheme.lower() != "https":
        raise IntakeError("Only HTTPS Instagram URLs are accepted")
    if host not in ALLOWED_HOSTS:
        raise IntakeError("URL host is not an approved Instagram domain")
    if parts.username or parts.password or port not in (None, 443):
        raise IntakeError("Credentials and non-standard ports are not allowed")
    segments = [segment for segment in parts.path.split("/") if segment]
    if not segments:
        raise IntakeError("Instagram URL does not identify content")
    first = segments[0].lower()
    content_type = "unknown"
    identifier = None
    if first in {"p", "reel", "reels", "tv"} and len(segments) >= 2:
        content_type = "reel" if first in {"reel", "reels"} else "post"
        identifier = segments[1]
        segments = [first, identifier]
    elif first == "stories" and len(segments) >= 2:
        content_type = "story"
        identifier = segments[1]
        segments = segments[:3]
    elif first == "share" and len(segments) >= 2:
        content_type = "shared_link"
        identifier = segments[-1]
    else:
        username = segments[0].lstrip("@")
        if not IDENTIFIER_RE.fullmatch(username):
            raise IntakeError("Unsupported Instagram profile identifier")
        content_type = "profile"
        identifier = username
        segments = [username]
    if identifier and not IDENTIFIER_RE.fullmatch(identifier):
        raise IntakeError("Unsupported content identifier")
    canonical_path = "/" + "/".join(segments) + "/"
    canonical = urlunsplit(("https", "www.instagram.com", canonical_path, "", ""))
    return canonical, content_type, identifier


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
