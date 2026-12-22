"""Loopback-only API for local source inspection and curation."""
from __future__ import annotations

import ipaddress
import os
import uuid
from pathlib import Path
from urllib.parse import urlsplit

from fastapi import APIRouter, HTTPException, Query, Request
from pydantic import BaseModel, Field

from .source_tools import (
    SourceToolError,
    curate_text_records,
    inspect_archive,
    inspect_repository,
    safe_project_path,
    split_instruction_pairs,
)

MAX_ARCHIVE_BYTES = 50 * 1024 * 1024


class InspectRequest(BaseModel):
    filename: str = Field(min_length=1, max_length=120)


class CurateRequest(BaseModel):
    records: list[str] = Field(max_length=5000)
    similarity_threshold: float = Field(default=1.0, ge=0.5, le=1.0)


class SplitRequest(BaseModel):
    records: list[str] = Field(max_length=10000)
    validation_ratio: float = Field(default=0.05, ge=0.0, lt=1.0)
    seed: int = 42


def create_source_tools_router(root: Path) -> APIRouter:
    """Create the local-only source tools API for one EKTA root."""
    project_root = Path(root).expanduser().resolve()
    inbox = project_root / ".ekta" / "source-inbox"
    router = APIRouter(tags=["source-tools"])

    def ensure_inbox(*, create: bool = False) -> Path:
        metadata_root = project_root / ".ekta"
        if metadata_root.is_symlink() or inbox.is_symlink():
            raise HTTPException(status_code=400, detail="Source inbox cannot use symlinked directories")
        if create:
            inbox.mkdir(parents=True, exist_ok=True)
        return inbox

    def require_local(request: Request) -> None:
        host = request.client.host if request.client else ""
        try:
            if not ipaddress.ip_address(host).is_loopback:
                raise HTTPException(status_code=403, detail="This operation is restricted to the local device")
        except ValueError:
            raise HTTPException(status_code=403, detail="This operation is restricted to the local device") from None
        origin = request.headers.get("origin")
        fetch_site = request.headers.get("sec-fetch-site", "").lower()
        if origin and origin != "null":
            parts = urlsplit(origin)
            if parts.netloc.lower() != request.headers.get("host", "").lower():
                raise HTTPException(status_code=403, detail="Cross-origin requests are blocked")
        if fetch_site and fetch_site not in {"same-origin", "none"}:
            raise HTTPException(status_code=403, detail="Cross-site requests are blocked")

    def safe_archive_name(filename: str) -> str:
        if (
            not isinstance(filename, str)
            or not filename
            or len(filename) > 120
            or filename in {".", ".."}
            or "/" in filename
            or "\\" in filename
            or Path(filename).name != filename
            or not filename.lower().endswith(".zip")
        ):
            raise HTTPException(status_code=400, detail="A simple ZIP filename is required")
        return filename

    def archive_path(filename: str) -> Path:
        ensure_inbox()
        name = safe_archive_name(filename)
        target = inbox / name
        if target.is_symlink() or not target.is_file():
            raise HTTPException(status_code=404, detail="Source archive not found")
        resolved = target.resolve(strict=True)
        if resolved.parent != inbox.resolve():
            raise HTTPException(status_code=400, detail="Archive path is outside the source inbox")
        return resolved

    @router.get("/api/v1/source-tools/status")
    def source_tools_status(request: Request) -> dict:
        require_local(request)
        ensure_inbox()
        archives = []
        if inbox.is_dir():
            archives = [
                item.name for item in inbox.iterdir()
                if item.is_file() and not item.is_symlink() and item.suffix.lower() == ".zip"
            ]
        return {
            "status": "available",
            "mode": "local_only",
            "network_access": False,
            "execution_enabled": False,
            "archive_count": len(archives),
            "inbox": ".ekta/source-inbox",
            "capabilities": ["archive_inspection", "local_git_activity", "text_deduplication", "instruction_split"],
        }

    @router.get("/api/v1/source-tools/archives")
    def list_source_archives(request: Request) -> dict:
        require_local(request)
        ensure_inbox()
        items = []
        if inbox.is_dir():
            for item in sorted(inbox.iterdir(), key=lambda value: value.name.casefold()):
                if item.is_file() and not item.is_symlink() and item.suffix.lower() == ".zip":
                    stat = item.stat()
                    items.append({"filename": item.name, "bytes": stat.st_size})
        return {"archives": items, "count": len(items)}

    @router.post("/api/v1/source-tools/archives", status_code=201)
    async def upload_source_archive(request: Request) -> dict:
        require_local(request)
        filename = safe_archive_name(request.headers.get("x-file-name", ""))
        content_length = request.headers.get("content-length")
        if content_length and content_length.isdigit() and int(content_length) > MAX_ARCHIVE_BYTES:
            raise HTTPException(status_code=413, detail="Archive exceeds the 50 MiB upload limit")
        ensure_inbox(create=True)
        destination = inbox / filename
        if destination.exists() or destination.is_symlink():
            raise HTTPException(status_code=409, detail="An archive with this filename already exists")
        temporary = inbox / f".{uuid.uuid4().hex}.upload"
        total = 0
        try:
            with temporary.open("xb") as stream:
                async for chunk in request.stream():
                    total += len(chunk)
                    if total > MAX_ARCHIVE_BYTES:
                        raise HTTPException(status_code=413, detail="Archive exceeds the 50 MiB upload limit")
                    stream.write(chunk)
            if not temporary.is_file():
                raise HTTPException(status_code=400, detail="No archive content was received")
            import zipfile
            if not zipfile.is_zipfile(temporary):
                raise HTTPException(status_code=400, detail="Uploaded file is not a valid ZIP archive")
            os.replace(temporary, destination)
            result = inspect_archive(destination)
            result["uploaded_bytes"] = total
            return result
        except HTTPException:
            temporary.unlink(missing_ok=True)
            raise
        except (OSError, ValueError) as exc:
            temporary.unlink(missing_ok=True)
            raise HTTPException(status_code=400, detail="Could not store or inspect the archive") from exc

    @router.post("/api/v1/source-tools/inspect")
    def inspect_source_archive(payload: InspectRequest, request: Request) -> dict:
        require_local(request)
        try:
            return inspect_archive(archive_path(payload.filename))
        except SourceToolError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc

    @router.get("/api/v1/source-tools/repo-activity")
    def source_repo_activity(
        request: Request,
        relative_path: str = Query(default=".", min_length=1, max_length=500),
    ) -> dict:
        require_local(request)
        try:
            target = safe_project_path(project_root, relative_path)
            if not target.is_dir():
                raise SourceToolError("Repository path must be a directory")
            return inspect_repository(target)
        except (SourceToolError, OSError) as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc

    @router.post("/api/v1/source-tools/curate")
    def curate_sources(payload: CurateRequest, request: Request) -> dict:
        require_local(request)
        try:
            return curate_text_records(
                payload.records, similarity_threshold=payload.similarity_threshold
            )
        except SourceToolError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc

    @router.post("/api/v1/source-tools/split")
    def split_sources(payload: SplitRequest, request: Request) -> dict:
        require_local(request)
        try:
            return split_instruction_pairs(
                payload.records,
                validation_ratio=payload.validation_ratio,
                seed=payload.seed,
            )
        except SourceToolError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc

    return router
