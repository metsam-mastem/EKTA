#!/usr/bin/env python3
"""Upload a verified archive to Dropbox using OAuth refresh tokens and resumable sessions."""
import argparse
import base64
import hashlib
import json
import os
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

BLOCK_SIZE = 4 * 1024 * 1024
UPLOAD_CHUNK = 64 * 1024 * 1024
SINGLE_UPLOAD_LIMIT = 150 * 1024 * 1024


class DropboxUploadError(RuntimeError):
    pass


def dropbox_content_hash(path: Path) -> str:
    block_digests = []
    with path.open("rb") as stream:
        while True:
            block = stream.read(BLOCK_SIZE)
            if not block:
                break
            block_digests.append(hashlib.sha256(block).digest())
    return hashlib.sha256(b"".join(block_digests)).hexdigest()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def request_json(url: str, headers: dict, data: bytes = b"") -> dict:
    request = urllib.request.Request(url, data=data, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(request, timeout=180) as response:
            raw = response.read()
    except urllib.error.HTTPError as exc:
        detail = exc.read(4096).decode("utf-8", "replace")
        raise DropboxUploadError(f"Dropbox HTTP {exc.code}: {detail}") from exc
    except (urllib.error.URLError, TimeoutError) as exc:
        raise DropboxUploadError(f"Dropbox network error: {exc}") from exc
    if not raw:
        return {}
    try:
        return json.loads(raw.decode("utf-8"))
    except json.JSONDecodeError as exc:
        raise DropboxUploadError("Dropbox returned invalid JSON") from exc


def access_token() -> str:
    app_key = os.environ.get("DROPBOX_APP_KEY", "")
    app_secret = os.environ.get("DROPBOX_APP_SECRET", "")
    refresh_token = os.environ.get("DROPBOX_REFRESH_TOKEN", "")
    if not all((app_key, app_secret, refresh_token)):
        raise DropboxUploadError("DROPBOX_APP_KEY, DROPBOX_APP_SECRET and DROPBOX_REFRESH_TOKEN are required")
    basic = base64.b64encode(f"{app_key}:{app_secret}".encode()).decode()
    body = urllib.parse.urlencode({
        "grant_type": "refresh_token",
        "refresh_token": refresh_token,
    }).encode()
    result = request_json(
        "https://api.dropbox.com/oauth2/token",
        {"Authorization": "Basic " + basic, "Content-Type": "application/x-www-form-urlencoded"},
        body,
    )
    token = result.get("access_token")
    if not token:
        raise DropboxUploadError("Dropbox OAuth refresh did not return an access token")
    return token


def api_headers(token: str, arg: dict) -> dict:
    return {
        "Authorization": "Bearer " + token,
        "Dropbox-API-Arg": json.dumps(arg, separators=(",", ":"), ensure_ascii=False),
        "Content-Type": "application/octet-stream",
    }


def ensure_parent_folders(token: str, dropbox_path: str) -> None:
    parent = str(Path(dropbox_path).parent).replace("\\", "/")
    parts = [part for part in parent.split("/") if part]
    current = ""
    for part in parts:
        current += "/" + part
        try:
            request_json(
                "https://api.dropboxapi.com/2/files/create_folder_v2",
                {"Authorization": "Bearer " + token, "Content-Type": "application/json"},
                json.dumps({"path": current, "autorename": False}).encode(),
            )
        except DropboxUploadError as exc:
            # Existing folders are expected; other errors are surfaced by the upload endpoint.
            if "path/conflict" not in str(exc) and "conflict" not in str(exc).lower():
                raise


def upload_file(path: Path, dropbox_path: str, token: str) -> dict:
    size = path.stat().st_size
    local_sha = sha256_file(path)
    local_content_hash = dropbox_content_hash(path)
    ensure_parent_folders(token, dropbox_path)

    commit = {"path": dropbox_path, "mode": "add", "autorename": False, "mute": True}
    if size <= SINGLE_UPLOAD_LIMIT:
        with path.open("rb") as stream:
            body = stream.read()
        result = request_json(
            "https://content.dropboxapi.com/2/files/upload",
            api_headers(token, commit),
            body,
        )
    else:
        started = request_json(
            "https://content.dropboxapi.com/2/files/upload_session/start",
            api_headers(token, {"close": False}),
            b"",
        )
        session_id = started.get("session_id")
        if not session_id:
            raise DropboxUploadError("Dropbox upload session did not return a session_id")
        offset = 0
        with path.open("rb") as stream:
            while True:
                chunk = stream.read(UPLOAD_CHUNK)
                if not chunk:
                    break
                is_last = offset + len(chunk) == size
                request_json(
                    "https://content.dropboxapi.com/2/files/upload_session/append_v2",
                    api_headers(token, {
                        "cursor": {"session_id": session_id, "offset": offset},
                        "close": is_last,
                    }),
                    chunk,
                )
                offset += len(chunk)
        if offset != size:
            raise DropboxUploadError(f"Upload session byte count mismatch: {offset} != {size}")
        result = request_json(
            "https://content.dropboxapi.com/2/files/upload_session/finish",
            api_headers(token, {
                "cursor": {"session_id": session_id, "offset": size},
                "commit": commit,
            }),
            b"",
        )

    remote_hash = result.get("content_hash")
    if remote_hash != local_content_hash:
        raise DropboxUploadError(
            f"Dropbox content_hash mismatch: local={local_content_hash}, remote={remote_hash}"
        )
    return {
        "path": result.get("path_display") or result.get("path_lower") or dropbox_path,
        "size": result.get("size", size),
        "sha256": local_sha,
        "content_hash": remote_hash,
        "verified": True,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--file", required=True, type=Path)
    parser.add_argument("--dropbox-path", required=True)
    parser.add_argument("--receipt", type=Path)
    args = parser.parse_args()
    if not args.file.is_file():
        parser.error("--file must point to an existing regular file")
    if not args.dropbox_path.startswith("/") or args.dropbox_path.endswith("/"):
        parser.error("--dropbox-path must be a full Dropbox file path")
    token = access_token()
    result = upload_file(args.file, args.dropbox_path, token)
    result["source_file"] = args.file.name
    if args.receipt:
        args.receipt.parent.mkdir(parents=True, exist_ok=True)
        args.receipt.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except DropboxUploadError as exc:
        raise SystemExit("ERROR: " + str(exc))
