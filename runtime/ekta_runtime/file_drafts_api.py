"""Loopback-only, draft-first text editor for local EKTA repository files."""
from __future__ import annotations

import difflib
import hashlib
import ipaddress
import json
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

from fastapi import APIRouter, HTTPException, Request
from pydantic import BaseModel, Field

from .source_tools import SourceToolError, safe_project_path

MAX_FILE_BYTES = 512 * 1024
ALLOWED_SUFFIXES = {
    ".md", ".markdown", ".txt", ".rst", ".json", ".jsonl", ".csv",
    ".yaml", ".yml", ".toml", ".ini", ".py", ".ts", ".tsx", ".js",
    ".jsx", ".html", ".css", ".sh", ".sql", ".xml", ".svg",
}
BLOCKED_PARTS = {
    ".git", ".ekta", ".venv", "venv", "node_modules", "__pycache__",
    ".idea", ".vscode",
}
BLOCKED_NAMES = {
    ".env", ".env.local", ".env.production", "credentials.json",
    "secrets.json", "id_rsa", "id_ed25519",
}
BLOCKED_SUFFIXES = {".pem", ".key", ".p12", ".pfx", ".keystore", ".db", ".sqlite", ".sqlite3"}


class FileDraftError(ValueError):
    """Raised when a source file cannot safely be opened or staged."""


class OpenFileRequest(BaseModel):
    path: str = Field(min_length=1, max_length=500)


class SaveFileDraftRequest(BaseModel):
    path: str = Field(min_length=1, max_length=500)
    base_sha256: str = Field(pattern=r"^[a-f0-9]{64}$")
    content: str = Field(max_length=MAX_FILE_BYTES)


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def create_file_drafts_router(root: Path) -> APIRouter:
    project_root = Path(root).expanduser().resolve()
    drafts_root = project_root / ".ekta" / "workspace" / "file-drafts"
    router = APIRouter(tags=["file-drafts"])

    def require_local(request: Request) -> None:
        host = request.client.host if request.client else ""
        try:
            if not ipaddress.ip_address(host).is_loopback:
                raise HTTPException(status_code=403, detail="This editor is restricted to the local device")
        except ValueError:
            raise HTTPException(status_code=403, detail="This editor is restricted to loopback clients") from None
        origin = request.headers.get("origin")
        fetch_site = request.headers.get("sec-fetch-site", "").lower()
        if origin and origin != "null":
            if urlsplit(origin).netloc.lower() != request.headers.get("host", "").lower():
                raise HTTPException(status_code=403, detail="Cross-origin editor requests are blocked")
        if fetch_site and fetch_site not in {"same-origin", "none"}:
            raise HTTPException(status_code=403, detail="Cross-site editor requests are blocked")

    def source_file(relative_path: str) -> Path:
        try:
            target = safe_project_path(project_root, relative_path)
        except SourceToolError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        parts = {part.casefold() for part in Path(relative_path).parts}
        if parts & BLOCKED_PARTS:
            raise HTTPException(status_code=403, detail="Protected repository paths cannot be edited")
        if target.name.casefold() in BLOCKED_NAMES or target.suffix.casefold() in BLOCKED_SUFFIXES:
            raise HTTPException(status_code=403, detail="Sensitive or binary files cannot be opened in this editor")
        if target.suffix.casefold() not in ALLOWED_SUFFIXES:
            raise HTTPException(status_code=415, detail="This file type is not supported by the text editor")
        if not target.is_file() or target.is_symlink():
            raise HTTPException(status_code=404, detail="Repository file not found")
        if target.stat().st_size > MAX_FILE_BYTES:
            raise HTTPException(status_code=413, detail="File exceeds the 512 KiB editor limit")
        return target

    def ensure_drafts_root() -> None:
        metadata = project_root / ".ekta"
        workspace = metadata / "workspace"
        if metadata.is_symlink() or workspace.is_symlink() or drafts_root.is_symlink():
            raise HTTPException(status_code=400, detail="Draft storage cannot use symlinked directories")
        drafts_root.mkdir(parents=True, exist_ok=True)

    @router.post("/api/v1/file-editor/open")
    def open_source_file(payload: OpenFileRequest, request: Request) -> dict[str, Any]:
        require_local(request)
        target = source_file(payload.path)
        raw = target.read_bytes()
        try:
            content = raw.decode("utf-8")
        except UnicodeDecodeError as exc:
            raise HTTPException(status_code=415, detail="File is not valid UTF-8 text") from exc
        return {
            "path": target.relative_to(project_root).as_posix(),
            "content": content,
            "sha256": _sha256(raw),
            "size": len(raw),
            "mode": "read_only_source",
            "canonical_write": False,
        }

    @router.post("/api/v1/file-editor/drafts", status_code=201)
    def create_file_draft(payload: SaveFileDraftRequest, request: Request) -> dict[str, Any]:
        require_local(request)
        target = source_file(payload.path)
        raw = target.read_bytes()
        current_sha = _sha256(raw)
        if current_sha != payload.base_sha256:
            raise HTTPException(status_code=409, detail="Source file changed since it was opened; reload before staging a draft")
        content_bytes = payload.content.encode("utf-8")
        if len(content_bytes) > MAX_FILE_BYTES:
            raise HTTPException(status_code=413, detail="Draft exceeds the 512 KiB editor limit")
        if "\x00" in payload.content:
            raise HTTPException(status_code=400, detail="Binary content is not allowed")
        try:
            raw.decode("utf-8")
        except UnicodeDecodeError as exc:
            raise HTTPException(status_code=415, detail="Source file is not valid UTF-8 text") from exc
        ensure_drafts_root()
        draft_id = uuid.uuid4().hex
        now = datetime.now(timezone.utc).isoformat()
        record = {
            "draft_id": draft_id,
            "path": target.relative_to(project_root).as_posix(),
            "base_sha256": current_sha,
            "draft_sha256": _sha256(content_bytes),
            "content": payload.content,
            "created_at": now,
            "status": "STAGED_REVIEW_ONLY",
            "canonical_write": False,
            "execution_enabled": False,
        }
        destination = drafts_root / f"{draft_id}.json"
        destination.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        return {key: value for key, value in record.items() if key != "content"}

    @router.get("/api/v1/file-editor/drafts")
    def list_file_drafts(request: Request) -> dict[str, Any]:
        require_local(request)
        ensure_drafts_root()
        items = []
        for path in sorted(drafts_root.glob("*.json"), key=lambda item: item.name):
            if path.is_symlink() or not path.is_file():
                continue
            try:
                record = json.loads(path.read_text(encoding="utf-8"))
                items.append({key: record.get(key) for key in (
                    "draft_id", "path", "base_sha256", "draft_sha256", "created_at", "status"
                )})
            except (OSError, ValueError):
                continue
        return {"items": items, "count": len(items)}

    @router.get("/api/v1/file-editor/drafts/{draft_id}")
    def get_file_draft(draft_id: str, request: Request) -> dict[str, Any]:
        require_local(request)
        if len(draft_id) != 32 or any(ch not in "0123456789abcdef" for ch in draft_id):
            raise HTTPException(status_code=404, detail="Draft not found")
        ensure_drafts_root()
        path = drafts_root / f"{draft_id}.json"
        if path.is_symlink() or not path.is_file():
            raise HTTPException(status_code=404, detail="Draft not found")
        try:
            record = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            raise HTTPException(status_code=500, detail="Draft record cannot be read") from exc
        source = source_file(record["path"])
        current = source.read_text(encoding="utf-8")
        diff = "".join(difflib.unified_diff(
            current.splitlines(keepends=True),
            str(record["content"]).splitlines(keepends=True),
            fromfile=f"source/{record['path']}",
            tofile=f"draft/{record['path']}",
        ))
        return {
            **record,
            "current_sha256": _sha256(current.encode("utf-8")),
            "source_is_unchanged": _sha256(current.encode("utf-8")) == record["base_sha256"],
            "unified_diff": diff,
        }

    return router
