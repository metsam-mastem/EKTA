"""Local Instagram URL intake record creation."""
from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

from .instagram_urls import normalize_instagram_url


def create_intake_record(raw_url: str, archive_root: str | Path = ".ekta/archive") -> dict:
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
    temporary = record_path.with_suffix(".json.tmp")
    temporary.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temporary.replace(record_path)
    return record
