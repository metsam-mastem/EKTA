"""Bounded Android media-file Share Target intake for EKTA-ICI v0.4."""
from __future__ import annotations

import hashlib
import ipaddress
import json
import secrets
from email.parser import BytesParser
from email.policy import default
from pathlib import Path
from urllib.parse import urlsplit

from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import RedirectResponse

from .instagram_share import ShareIntakeError, extract_instagram_url, register_shared_instagram_url

router = APIRouter()
MAX_BODY_BYTES = 25 * 1024 * 1024
MAX_FILE_BYTES = 20 * 1024 * 1024
MAX_FILES = 8
ALLOWED_MIME = {
    "image/jpeg": ".jpg", "image/png": ".png", "image/webp": ".webp",
    "image/gif": ".gif", "image/avif": ".avif", "video/mp4": ".mp4",
    "video/webm": ".webm", "video/quicktime": ".mov",
}


class MediaShareError(ValueError):
    """Raised when a shared media payload violates the ICI intake contract."""


def _validate_signature(mime_type: str, data: bytes) -> bool:
    if mime_type == "image/jpeg":
        return data.startswith(b"\xff\xd8\xff")
    if mime_type == "image/png":
        return data.startswith(b"\x89PNG\r\n\x1a\n")
    if mime_type == "image/gif":
        return data.startswith((b"GIF87a", b"GIF89a"))
    if mime_type == "image/webp":
        return len(data) >= 12 and data[:4] == b"RIFF" and data[8:12] == b"WEBP"
    if mime_type == "image/avif":
        return len(data) >= 12 and data[4:8] == b"ftyp" and data[8:12] in {b"avif", b"avis"}
    if mime_type == "video/mp4":
        return len(data) >= 12 and data[4:8] == b"ftyp" and data[8:12] not in {b"qt  ", b"avif", b"avis"}
    if mime_type == "video/quicktime":
        return len(data) >= 12 and data[4:8] == b"ftyp" and data[8:12] == b"qt  "
    if mime_type == "video/webm":
        return data.startswith(b"\x1a\x45\xdf\xa3")
    return False


def parse_media_share_payload(content_type: str, body: bytes) -> tuple[dict[str, str], list[dict]]:
    if len(body) > MAX_BODY_BYTES:
        raise MediaShareError("SHARE_PAYLOAD_TOO_LARGE")
    if not content_type.lower().startswith("multipart/form-data;"):
        raise MediaShareError("MULTIPART_FORM_DATA_REQUIRED")
    try:
        message = BytesParser(policy=default).parsebytes(
            b"Content-Type: " + content_type.encode("ascii", errors="strict")
            + b"\r\nMIME-Version: 1.0\r\n\r\n" + body
        )
    except (UnicodeError, ValueError):
        raise MediaShareError("INVALID_MULTIPART_PAYLOAD") from None
    if not message.is_multipart():
        raise MediaShareError("INVALID_MULTIPART_PAYLOAD")
    fields: dict[str, str] = {}
    files: list[dict] = []
    for part in message.iter_parts():
        name = part.get_param("name", header="content-disposition")
        filename = part.get_filename()
        if filename is not None and name == "media":
            data = part.get_payload(decode=True) or b""
            mime_type = (part.get_content_type() or "").lower()
            if len(files) >= MAX_FILES:
                raise MediaShareError("TOO_MANY_MEDIA_FILES")
            if not data or len(data) > MAX_FILE_BYTES:
                raise MediaShareError("INVALID_MEDIA_FILE_SIZE")
            if mime_type not in ALLOWED_MIME or not _validate_signature(mime_type, data):
                raise MediaShareError("UNSUPPORTED_OR_INVALID_MEDIA_FILE")
            files.append({
                "data": data, "mime_type": mime_type,
                "original_name": Path(filename.replace("\\", "/")).name[:180],
                "extension": ALLOWED_MIME[mime_type],
            })
        elif name in {"url", "text", "title"} and part.get_content_maintype() == "text":
            value = part.get_content()
            if isinstance(value, str):
                fields[name] = value[:8192]
    try:
        extract_instagram_url(fields)
    except ShareIntakeError as exc:
        raise MediaShareError("INSTAGRAM_URL_REQUIRED") from exc
    return fields, files


def register_shared_instagram_media(fields: dict[str, str], files: list[dict], archive_root: str) -> dict:
    record = register_shared_instagram_url(fields, archive_root)
    record_dir = Path(archive_root).expanduser() / "instagram" / record["record_id"]
    asset_dir = record_dir / "assets"
    asset_dir.mkdir(parents=True, exist_ok=True)
    assets = list(record.get("assets", []))
    written: list[Path] = []
    try:
        for item in files:
            asset_id = "ICI-ASSET-" + secrets.token_hex(8).upper()
            filename = asset_id + item["extension"]
            target = asset_dir / filename
            if target.exists() or target.is_symlink():
                raise MediaShareError("ASSET_ID_COLLISION")
            data = item["data"]
            with target.open("xb") as stream:
                stream.write(data)
            written.append(target)
            assets.append({
                "asset_id": asset_id, "relative_path": "assets/" + filename,
                "sha256": hashlib.sha256(data).hexdigest(),
                "mime_type": item["mime_type"], "byte_size": len(data),
                "original_filename": item["original_name"],
                "capture_method": "android-web-share-target",
                "rights_status": "USER_PROVIDED",
            })
        record["assets"] = assets
        record["media_intake"] = {
            "method": "android-web-share-target", "file_count": len(files), "status": "STAGED",
        }
        record_path = record_dir / "record.json"
        temporary = record_path.with_suffix(".json.tmp")
        temporary.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        temporary.replace(record_path)
    except Exception:
        for path in written:
            path.unlink(missing_ok=True)
        raise
    return record


def _require_local_request(request: Request) -> None:
    host = request.client.host if request.client else ""
    try:
        if not ipaddress.ip_address(host).is_loopback:
            raise HTTPException(status_code=403, detail="ICI share intake is restricted to this device")
    except ValueError:
        raise HTTPException(status_code=403, detail="ICI share intake is restricted to loopback clients") from None
    origin = request.headers.get("origin")
    fetch_site = request.headers.get("sec-fetch-site", "").lower()
    if origin and origin != "null":
        parts = urlsplit(origin)
        if parts.netloc.lower() != request.headers.get("host", "").lower():
            raise HTTPException(status_code=403, detail="Cross-origin share intake is blocked")
    elif origin == "null" and fetch_site not in {"none", "same-origin"}:
        raise HTTPException(status_code=403, detail="Opaque cross-site share intake is blocked")
    if fetch_site and fetch_site not in {"same-origin", "none"}:
        raise HTTPException(status_code=403, detail="Cross-site share intake is blocked")


@router.post("/ici/share-media", include_in_schema=False)
async def ici_android_media_share_target(request: Request):
    _require_local_request(request)
    content_length = request.headers.get("content-length")
    if content_length and content_length.isdigit() and int(content_length) > MAX_BODY_BYTES:
        raise HTTPException(status_code=413, detail="Share payload exceeds the configured size limit")
    chunks = []
    size = 0
    async for chunk in request.stream():
        size += len(chunk)
        if size > MAX_BODY_BYTES:
            raise HTTPException(status_code=413, detail="Share payload exceeds the configured size limit")
        chunks.append(chunk)
    try:
        fields, files = parse_media_share_payload(
            request.headers.get("content-type", ""), b"".join(chunks)
        )
        if files:
            record = register_shared_instagram_media(
                fields, files, str(request.app.state.ici_archive_root)
            )
        else:
            from .instagram_share import register_shared_instagram_url
            record = register_shared_instagram_url(fields, str(request.app.state.ici_archive_root))
    except MediaShareError as exc:
        status = 413 if str(exc) == "SHARE_PAYLOAD_TOO_LARGE" else 400
        raise HTTPException(status_code=status, detail=str(exc)) from exc
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        raise HTTPException(status_code=400, detail="Could not register shared Instagram media") from exc
    return RedirectResponse(url=f"/ici/?record_id={record['record_id']}", status_code=303)
