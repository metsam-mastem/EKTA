from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from ekta_runtime import api
from ekta_runtime.ici_media_share import (
    MediaShareError,
    parse_media_share_payload,
    register_shared_instagram_media,
)


def multipart_payload(parts: list[tuple[str, str, str | bytes, str | None]]) -> tuple[str, bytes]:
    boundary = "ici-media-boundary"
    chunks = []
    for name, content_type, value, filename in parts:
        disposition = f'Content-Disposition: form-data; name="{name}"'
        if filename is not None:
            disposition += f'; filename="{filename}"'
        chunks.extend([
            f"--{boundary}\r\n".encode(),
            (disposition + "\r\n").encode(),
            f"Content-Type: {content_type}\r\n\r\n".encode(),
            value.encode() if isinstance(value, str) else value,
            b"\r\n",
        ])
    chunks.append(f"--{boundary}--\r\n".encode())
    return f"multipart/form-data; boundary={boundary}", b"".join(chunks)


def valid_jpeg() -> bytes:
    return b"\xff\xd8\xff" + b"fake-jpeg-payload"


def test_media_share_parser_accepts_instagram_url_and_jpeg():
    content_type, body = multipart_payload([
        ("url", "text/plain", "https://www.instagram.com/p/Media123/", None),
        ("media", "image/jpeg", valid_jpeg(), "photo.jpg"),
    ])
    fields, files = parse_media_share_payload(content_type, body)
    assert fields["url"] == "https://www.instagram.com/p/Media123/"
    assert files[0]["mime_type"] == "image/jpeg"
    assert files[0]["data"] == valid_jpeg()


@pytest.mark.parametrize(
    ("mime", "payload"),
    [
        ("image/png", b"not-a-png"),
        ("image/svg+xml", b"<svg></svg>"),
        ("video/mp4", b"not-an-mp4"),
    ],
)
def test_media_share_parser_rejects_unsupported_or_mismatched_file(mime: str, payload: bytes):
    content_type, body = multipart_payload([
        ("url", "text/plain", "https://www.instagram.com/p/Media124/", None),
        ("media", mime, payload, "file.bin"),
    ])
    with pytest.raises(MediaShareError, match="UNSUPPORTED_OR_INVALID_MEDIA_FILE"):
        parse_media_share_payload(content_type, body)


def test_media_share_parser_rejects_invalid_instagram_url_even_with_media():
    content_type, body = multipart_payload([
        ("url", "text/plain", "https://example.com/post", None),
        ("media", "image/jpeg", valid_jpeg(), "photo.jpg"),
    ])
    with pytest.raises(MediaShareError, match="INSTAGRAM_URL_REQUIRED"):
        parse_media_share_payload(content_type, body)


def test_media_share_registration_records_hash_and_user_provided_status(tmp_path: Path):
    content_type, body = multipart_payload([
        ("url", "text/plain", "https://www.instagram.com/p/Media125/", None),
        ("media", "image/jpeg", valid_jpeg(), "photo.jpg"),
    ])
    fields, files = parse_media_share_payload(content_type, body)
    record = register_shared_instagram_media(fields, files, str(tmp_path))
    asset = record["assets"][0]
    asset_path = tmp_path / "instagram" / record["record_id"] / asset["relative_path"]
    assert asset_path.read_bytes() == valid_jpeg()
    assert asset["sha256"] == hashlib.sha256(valid_jpeg()).hexdigest()
    assert asset["rights_status"] == "USER_PROVIDED"
    assert record["media_intake"]["status"] == "STAGED"


def test_media_share_endpoint_is_loopback_only_and_stores_media(tmp_path: Path, monkeypatch):
    monkeypatch.setattr(api, "ICI_ARCHIVE_ROOT", tmp_path)
    api.app.state.ici_archive_root = tmp_path
    content_type, body = multipart_payload([
        ("url", "text/plain", "https://www.instagram.com/p/Media126/", None),
        ("media", "image/jpeg", valid_jpeg(), "photo.jpg"),
    ])
    local = TestClient(api.app, client=("127.0.0.1", 12345))
    response = local.post(
        "/ici/share-media", content=body,
        headers={"content-type": content_type}, follow_redirects=False,
    )
    assert response.status_code == 303
    record_id = response.headers["location"].split("record_id=", 1)[1]
    record_path = tmp_path / "instagram" / record_id / "record.json"
    record = json.loads(record_path.read_text(encoding="utf-8"))
    assert record["media_intake"]["file_count"] == 1
    assert len(record["assets"]) == 1
    asset = record["assets"][0]
    download = local.get(f"/api/v1/ici/records/{record_id}/assets/{asset['asset_id']}")
    assert download.status_code == 200
    assert download.content == valid_jpeg()

    remote = TestClient(api.app, client=("10.0.0.4", 12345))
    blocked = remote.post(
        "/ici/share-media", content=body, headers={"content-type": content_type},
    )
    assert blocked.status_code == 403


def test_media_share_endpoint_preserves_url_only_compatibility(tmp_path: Path, monkeypatch):
    monkeypatch.setattr(api, "ICI_ARCHIVE_ROOT", tmp_path)
    api.app.state.ici_archive_root = tmp_path
    content_type, body = multipart_payload([
        ("url", "text/plain", "https://www.instagram.com/p/Media128/", None),
    ])
    client = TestClient(api.app, client=("127.0.0.1", 12345))
    response = client.post(
        "/ici/share-media", content=body,
        headers={"content-type": content_type}, follow_redirects=False,
    )
    assert response.status_code == 303
    record_id = response.headers["location"].split("record_id=", 1)[1]
    record = json.loads(
        (tmp_path / "instagram" / record_id / "record.json").read_text(encoding="utf-8")
    )
    assert record["source_url"] == "https://www.instagram.com/p/Media128/"
    assert record.get("assets", []) == []


def test_media_share_parser_enforces_per_file_size_limit():
    content_type, body = multipart_payload([
        ("url", "text/plain", "https://www.instagram.com/p/Media129/", None),
        ("media", "image/jpeg", b"\\xff\\xd8\\xff" + b"x" * (20 * 1024 * 1024), "large.jpg"),
    ])
    with pytest.raises(MediaShareError, match="INVALID_MEDIA_FILE_SIZE"):
        parse_media_share_payload(content_type, body)


def test_media_share_parser_enforces_file_count_limit():
    parts = [("url", "text/plain", "https://www.instagram.com/p/Media130/", None)]
    parts.extend(
        ("media", "image/jpeg", valid_jpeg(), f"photo-{index}.jpg")
        for index in range(9)
    )
    content_type, body = multipart_payload(parts)
    with pytest.raises(MediaShareError, match="TOO_MANY_MEDIA_FILES"):
        parse_media_share_payload(content_type, body)
