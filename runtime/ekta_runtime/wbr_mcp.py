"""Local stdio MCP adapter for EKTA Workbench Runner.

By default tools execute locally. Set WBR_REMOTE_URL and WBR_API_TOKEN to
proxy the same MCP tools to an authenticated remote WBR HTTPS API.
"""
from __future__ import annotations

import hashlib
import io
import json
import os
import re
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from pathlib import Path
from typing import Any

from mcp.server.fastmcp import FastMCP

from .wbr import build_artifact_bundle

mcp = FastMCP("EKTA Workbench Runner")
_DEFAULT_ROOT = Path(os.environ.get("EKTA_ROOT", Path.cwd())).resolve()
ARTIFACT_ROOT = _DEFAULT_ROOT / ".ekta" / "wbr" / "artifacts"
_TASK_ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{2,79}$")
_MAX_REMOTE_ARTIFACT_BYTES = 6_000_000


def _remote_config() -> tuple[str, str] | None:
    base_url = os.environ.get("WBR_REMOTE_URL", "").strip()
    if not base_url:
        return None
    token = os.environ.get("WBR_API_TOKEN", "")
    if len(token) < 32:
        raise RuntimeError("WBR_API_TOKEN must contain at least 32 characters for remote mode")
    parsed = urllib.parse.urlsplit(base_url)
    if parsed.scheme not in {"https", "http"} or not parsed.netloc:
        raise RuntimeError("WBR_REMOTE_URL must be an absolute HTTPS URL")
    if parsed.username or parsed.password or parsed.query or parsed.fragment:
        raise RuntimeError("WBR_REMOTE_URL must not contain credentials, query or fragment")
    if parsed.scheme != "https" and parsed.hostname not in {"localhost", "127.0.0.1", "::1"}:
        raise RuntimeError("Remote WBR connections require HTTPS")
    if parsed.path not in {"", "/"}:
        raise RuntimeError("WBR_REMOTE_URL must contain only the origin")
    return base_url.rstrip("/"), token


def _remote_request(path: str, token: str, payload: dict[str, Any] | None = None) -> bytes:
    base = os.environ["WBR_REMOTE_URL"].rstrip("/")
    body = json.dumps(payload, ensure_ascii=False).encode("utf-8") if payload is not None else None
    headers = {"Authorization": f"Bearer {token}", "Accept": "application/json, application/zip"}
    if body is not None:
        headers["Content-Type"] = "application/json"
    request = urllib.request.Request(base + path, data=body, headers=headers, method="POST" if body is not None else "GET")
    try:
        with urllib.request.urlopen(request, timeout=90) as response:
            data = response.read(_MAX_REMOTE_ARTIFACT_BYTES + 1)
            if len(data) > _MAX_REMOTE_ARTIFACT_BYTES:
                raise RuntimeError("Remote WBR response exceeds the configured transfer limit")
            return data
    except urllib.error.HTTPError as exc:
        raise RuntimeError(f"Remote WBR request failed with HTTP {exc.code}") from None
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Remote WBR endpoint is unavailable: {exc.reason}") from None


def _inspect_zip(payload: bytes, task_id: str) -> dict[str, Any]:
    digest = hashlib.sha256(payload).hexdigest()
    try:
        with zipfile.ZipFile(io.BytesIO(payload), "r") as archive:
            if archive.namelist().count("_wbr/manifest.json") != 1:
                raise ValueError("Artifact manifest is missing or duplicated")
            manifest = json.loads(archive.read("_wbr/manifest.json"))
    except (zipfile.BadZipFile, json.JSONDecodeError, KeyError) as exc:
        raise ValueError("Remote artifact is not a valid WBR bundle") from exc
    if not isinstance(manifest, dict) or manifest.get("task_id") != task_id:
        raise ValueError("Artifact manifest task_id mismatch")
    return {
        "task_id": task_id,
        "verified": True,
        "sha256": digest,
        "size_bytes": len(payload),
        "manifest": manifest,
    }


@mcp.tool()
def wbr_generate_artifact(task: dict[str, Any]) -> dict[str, Any]:
    """Generate a bounded ZIP artifact locally or through an authenticated remote WBR."""
    remote = _remote_config()
    if remote:
        base, token = remote
        result = json.loads(_remote_request("/api/v1/wbr/jobs", token, task))
        download_path = result.get("artifact", {}).get("download_path", "")
        task_id = result.get("task_id")
        if not isinstance(task_id, str) or not _TASK_ID_RE.fullmatch(task_id):
            raise ValueError("Remote WBR returned an invalid task_id")
        if download_path != f"/api/v1/wbr/artifacts/{task_id}":
            raise ValueError("Remote WBR returned an unexpected artifact path")
        result["artifact"]["remote_url"] = base + download_path
        return result
    result = build_artifact_bundle(task, ARTIFACT_ROOT)
    result["artifact"]["local_path"] = str((ARTIFACT_ROOT / result["artifact"]["uri"]).resolve())
    return result


@mcp.tool()
def wbr_inspect_artifact(task_id: str) -> dict[str, Any]:
    """Verify an existing WBR ZIP digest and return its embedded manifest."""
    if not isinstance(task_id, str) or not _TASK_ID_RE.fullmatch(task_id):
        raise ValueError("Invalid task_id")
    remote = _remote_config()
    if remote:
        _, token = remote
        payload = _remote_request(f"/api/v1/wbr/artifacts/{task_id}", token)
        return _inspect_zip(payload, task_id)
    if ARTIFACT_ROOT.is_symlink() or not ARTIFACT_ROOT.is_dir():
        raise FileNotFoundError("WBR artifact store is unavailable")
    artifact = ARTIFACT_ROOT.resolve() / f"{task_id}.zip"
    if artifact.is_symlink() or not artifact.is_file() or not zipfile.is_zipfile(artifact):
        raise FileNotFoundError("WBR artifact was not found")
    payload = artifact.read_bytes()
    result = _inspect_zip(payload, task_id)
    result["local_path"] = str(artifact)
    return result


def main() -> None:
    """Run the local stdio MCP server."""
    mcp.run()


if __name__ == "__main__":
    main()
