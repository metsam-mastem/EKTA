"""Android Web Share Target intake helpers for EKTA-ICI."""
from __future__ import annotations

import re
from email.parser import BytesParser
from email.policy import default
from urllib.parse import parse_qs, urlsplit

from .instagram_urls import IntakeError, normalize_instagram_url
from .instagram_intake import create_intake_record

MAX_SHARE_BODY_BYTES = 64 * 1024
_URL_RE = re.compile(r"https?://[^\s<>\"']+", re.IGNORECASE)


class ShareIntakeError(ValueError):
    """Raised when an Android share payload does not contain a valid Instagram URL."""


def parse_share_fields(content_type: str, body: bytes) -> dict[str, str]:
    if len(body) > MAX_SHARE_BODY_BYTES:
        raise ShareIntakeError("SHARE_PAYLOAD_TOO_LARGE")
    media_type = content_type.split(";", 1)[0].strip().lower()
    fields: dict[str, str] = {}
    if media_type == "application/x-www-form-urlencoded":
        from urllib.parse import parse_qs
        parsed = parse_qs(body.decode("utf-8", errors="strict"), keep_blank_values=False, max_num_fields=16)
        fields = {key: values[0] for key, values in parsed.items() if values}
    elif media_type == "multipart/form-data":
        message = BytesParser(policy=default).parsebytes(
            b"Content-Type: " + content_type.encode("ascii", errors="strict")
            + b"\r\nMIME-Version: 1.0\r\n\r\n" + body
        )
        if not message.is_multipart():
            raise ShareIntakeError("INVALID_MULTIPART_PAYLOAD")
        for part in message.iter_parts():
            name = part.get_param("name", header="content-disposition")
            if name not in {"url", "text", "title"}:
                continue
            if part.get_content_maintype() == "text":
                value = part.get_content()
                if isinstance(value, str):
                    fields[name] = value[:8192]
    else:
        raise ShareIntakeError("UNSUPPORTED_SHARE_CONTENT_TYPE")
    return fields


def extract_instagram_url(fields: dict[str, str]) -> str:
    candidates: list[str] = []
    for key in ("url", "text", "title"):
        value = fields.get(key, "").strip()
        if not value:
            continue
        candidates.extend(match.rstrip(".,);]}>") for match in _URL_RE.findall(value))
        if "://" in value:
            candidates.insert(0, value)
    for candidate in candidates:
        try:
            parts = urlsplit(candidate)
            if (parts.hostname or "").lower() == "l.instagram.com":
                embedded = parse_qs(parts.query).get("u", [])
                if embedded:
                    candidate = embedded[0]
            canonical, _, _ = normalize_instagram_url(candidate)
            return canonical
        except (ValueError, IntakeError):
            continue
    raise ShareIntakeError("INSTAGRAM_URL_NOT_FOUND")


def register_shared_instagram_url(fields: dict[str, str], archive_root: str):
    """Create an ICI record from an Android share payload and mark its capture path."""
    import json
    from pathlib import Path

    canonical_url = extract_instagram_url(fields)
    record = create_intake_record(canonical_url, archive_root)
    record_path = Path(archive_root).expanduser() / "instagram" / record["record_id"] / "record.json"
    if record["provenance"].get("capture_method") == "user-submitted-url":
        record["provenance"]["capture_method"] = "android-web-share-target"
    temporary = record_path.with_suffix(".json.tmp")
    temporary.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temporary.replace(record_path)
    return record
