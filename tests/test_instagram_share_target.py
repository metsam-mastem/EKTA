from __future__ import annotations

import hashlib
import json
import pytest
from pathlib import Path

from fastapi.testclient import TestClient

from ekta_runtime import api
from ekta_runtime.instagram_intake import create_intake_record
from ekta_runtime.instagram_share import (
    ShareIntakeError,
    extract_instagram_url,
    parse_share_fields,
)


def test_parse_multipart_share_payload():
    body = (
        b"--ici-boundary\r\n"
        b'Content-Disposition: form-data; name="title"\r\n\r\n'
        b"Instagram post\r\n"
        b"--ici-boundary\r\n"
        b'Content-Disposition: form-data; name="url"\r\n\r\n'
        b"https://www.instagram.com/p/AbC123/\r\n"
        b"--ici-boundary--\r\n"
    )
    fields = parse_share_fields("multipart/form-data; boundary=ici-boundary", body)
    assert fields["title"] == "Instagram post"
    assert extract_instagram_url(fields) == "https://www.instagram.com/p/AbC123/"


def test_parse_urlencoded_share_payload():
    fields = parse_share_fields(
        "application/x-www-form-urlencoded",
        b"text=Look+at+this+https%3A%2F%2Fwww.instagram.com%2Freel%2FReel123%2F",
    )
    assert extract_instagram_url(fields) == "https://www.instagram.com/reel/Reel123/"


def test_share_parser_rejects_non_instagram_and_oversized_payload():
    with pytest.raises(ShareIntakeError, match="INSTAGRAM_URL_NOT_FOUND"):
        extract_instagram_url({"url": "https://example.com/post"})
    with __import__("pytest").raises(ShareIntakeError, match="SHARE_PAYLOAD_TOO_LARGE"):
        parse_share_fields("multipart/form-data; boundary=x", b"x" * 70000)


def test_android_share_target_registers_local_record(tmp_path: Path, monkeypatch):
    monkeypatch.setattr(api, "ICI_ARCHIVE_ROOT", tmp_path)
    client = TestClient(api.app, client=("127.0.0.1", 12345))
    response = client.post(
        "/ici/share",
        files={"url": (None, "https://www.instagram.com/p/Shared123/")},
        follow_redirects=False,
    )
    assert response.status_code == 303
    record_id = response.headers["location"].split("record_id=", 1)[1]
    record_path = tmp_path / "instagram" / record_id / "record.json"
    assert record_path.is_file()
    record = json.loads(record_path.read_text(encoding="utf-8"))
    assert record["source_url"] == "https://www.instagram.com/p/Shared123/"
    assert record["provenance"]["capture_method"] == "android-web-share-target"
    assert client.get(f"/api/v1/ici/records/{record_id}").json()["record_id"] == record_id


def test_android_share_target_rejects_non_loopback_and_cross_origin(tmp_path: Path, monkeypatch):
    monkeypatch.setattr(api, "ICI_ARCHIVE_ROOT", tmp_path)
    remote_client = TestClient(api.app, client=("10.0.0.8", 12345))
    blocked = remote_client.post("/ici/share", data={"url": "https://www.instagram.com/p/Blocked1/"})
    assert blocked.status_code == 403

    local_client = TestClient(api.app, client=("127.0.0.1", 12345))
    cross_origin = local_client.post(
        "/ici/share",
        data={"url": "https://www.instagram.com/p/Blocked2/"},
        headers={"origin": "https://attacker.example"},
    )
    assert cross_origin.status_code == 403
    assert not list((tmp_path / "instagram").glob("*/record.json")) if (tmp_path / "instagram").exists() else True


def test_share_target_manifest_and_page_are_served():
    client = TestClient(api.app, client=("127.0.0.1", 12345))
    manifest = client.get("/ici/manifest.webmanifest")
    assert manifest.status_code == 200
    assert manifest.json()["share_target"]["action"] == "/ici/share-media"
    assert manifest.json()["share_target"]["method"] == "POST"
    assert manifest.json()["share_target"]["params"]["files"][0]["name"] == "media"
    assert client.get("/ici/icon-192.png").headers["content-type"] == "image/png"
    assert client.get("/ici/icon-512.png").headers["content-type"] == "image/png"
    page = client.get("/ici/")
    assert page.status_code == 200
    assert "EKTA-ICI" in page.text
    assert 'id="local-media-form"' in page.text
    assert 'name="media"' in page.text
    assert 'action="/ici/share-media"' in page.text
    worker = client.get("/ici/sw.js")
    assert worker.status_code == 200
    assert worker.headers["service-worker-allowed"] == "/ici/"


def test_android_share_target_rejects_oversized_http_body():
    client = TestClient(api.app, client=("127.0.0.1", 12345))
    response = client.post(
        "/ici/share",
        content=b"x" * 70000,
        headers={"content-type": "application/x-www-form-urlencoded"},
    )
    assert response.status_code == 413


def test_android_share_target_accepts_opaque_browser_navigation(tmp_path: Path, monkeypatch):
    monkeypatch.setattr(api, "ICI_ARCHIVE_ROOT", tmp_path)
    client = TestClient(api.app, client=("127.0.0.1", 12345))
    response = client.post(
        "/ici/share",
        data={"text": "https://www.instagram.com/reel/Opaque123/"},
        headers={"origin": "null", "sec-fetch-site": "none"},
        follow_redirects=False,
    )
    assert response.status_code == 303


def test_asset_download_is_record_scoped_and_loopback_only(tmp_path: Path, monkeypatch):
    monkeypatch.setattr(api, "ICI_ARCHIVE_ROOT", tmp_path)
    record = create_intake_record(
        "https://www.instagram.com/p/Asset123/", str(tmp_path)
    )
    record_dir = tmp_path / "instagram" / record["record_id"]
    asset_dir = record_dir / "assets"
    asset_dir.mkdir()
    payload = b"\xff\xd8\xfftest-jpeg"
    (asset_dir / "slide-001.jpg").write_bytes(payload)
    asset_id = "ICI-ASSET-" + "A" * 16
    record["assets"] = [{
        "asset_id": asset_id,
        "relative_path": "assets/slide-001.jpg",
        "sha256": hashlib.sha256(payload).hexdigest(),
        "mime_type": "image/jpeg",
        "byte_size": len(payload),
        "rights_status": "AUTHORIZED",
    }]
    (record_dir / "record.json").write_text(json.dumps(record), encoding="utf-8")

    client = TestClient(api.app, client=("127.0.0.1", 12345))
    response = client.get(f"/api/v1/ici/records/{record['record_id']}/assets/{asset_id}")
    assert response.status_code == 200
    assert response.content == payload
    assert response.headers["content-type"].startswith("image/jpeg")

    remote = TestClient(api.app, client=("10.0.0.9", 12345))
    blocked = remote.get(f"/api/v1/ici/records/{record['record_id']}/assets/{asset_id}")
    assert blocked.status_code == 403


def test_asset_download_rejects_path_escape(tmp_path: Path, monkeypatch):
    monkeypatch.setattr(api, "ICI_ARCHIVE_ROOT", tmp_path)
    record = __import__("ekta_runtime.instagram_intake", fromlist=["create_intake_record"]).create_intake_record(
        "https://www.instagram.com/p/Escape123/", str(tmp_path)
    )
    record_dir = tmp_path / "instagram" / record["record_id"]
    outside = tmp_path / "outside.jpg"
    outside.write_bytes(b"not-inside-record")
    asset_id = "ICI-ASSET-" + "B" * 16
    record["assets"] = [{
        "asset_id": asset_id,
        "relative_path": "../../outside.jpg",
        "sha256": "b" * 64,
        "mime_type": "image/jpeg",
        "byte_size": outside.stat().st_size,
        "rights_status": "AUTHORIZED",
    }]
    (record_dir / "record.json").write_text(json.dumps(record), encoding="utf-8")
    client = TestClient(api.app, client=("127.0.0.1", 12345))
    response = client.get(f"/api/v1/ici/records/{record['record_id']}/assets/{asset_id}")
    assert response.status_code == 404
