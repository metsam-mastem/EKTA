"""EKTA Workbench Runner (WBR) bounded artifact-generation vertical slice.

This module deliberately packages model-authored text files only. It does not
execute shell commands or arbitrary generated code.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import tempfile
import zipfile
from pathlib import Path, PurePosixPath
from typing import Any

TASK_ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{2,79}$")
MAX_FILES = 32
MAX_FILE_BYTES = 1_000_000
MAX_TOTAL_BYTES = 4_000_000
ALLOWED_MODES = {"offline", "hybrid", "online"}
ALLOWED_OPERATION = "package_text_files"


class WBRValidationError(ValueError):
    """Raised when a task violates the bounded WBR contract."""


def _safe_relative_path(raw_path: str) -> PurePosixPath:
    if not isinstance(raw_path, str) or not raw_path or "\x00" in raw_path:
        raise WBRValidationError("Artifact paths must be non-empty strings")
    if "\\" in raw_path or raw_path.startswith(("/", "~")) or ":" in raw_path:
        raise WBRValidationError("Artifact path must be a relative POSIX path")
    raw_parts = raw_path.split("/")
    if any(part in {"", ".", ".."} for part in raw_parts):
        raise WBRValidationError("Artifact path traversal is not allowed")
    path = PurePosixPath(raw_path)
    if path.is_absolute() or any(part in {"", ".", ".."} for part in path.parts):
        raise WBRValidationError("Artifact path traversal is not allowed")
    if path.parts and path.parts[0].startswith("_wbr"):
        raise WBRValidationError("Artifact path uses a reserved WBR namespace")
    return path


def validate_task(task: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(task, dict):
        raise WBRValidationError("Task must be a JSON object")
    allowed = {
        "schema_version", "task_id", "runtime_mode", "operation",
        "objective", "files", "acceptance_criteria",
    }
    unknown = set(task) - allowed
    if unknown:
        raise WBRValidationError(f"Unknown task fields: {', '.join(sorted(unknown))}")
    if task.get("schema_version") != "1.0.0":
        raise WBRValidationError("Unsupported schema_version")
    task_id = task.get("task_id")
    if not isinstance(task_id, str) or not TASK_ID_RE.fullmatch(task_id):
        raise WBRValidationError("task_id has an invalid format")
    if task.get("runtime_mode") not in ALLOWED_MODES:
        raise WBRValidationError("runtime_mode must be offline, hybrid or online")
    if task.get("operation") != ALLOWED_OPERATION:
        raise WBRValidationError("Only package_text_files is enabled in this MVP")
    objective = task.get("objective")
    if not isinstance(objective, str) or not 5 <= len(objective) <= 2000:
        raise WBRValidationError("objective must contain 5..2000 characters")
    criteria = task.get("acceptance_criteria")
    if not isinstance(criteria, list) or not criteria or not all(
        isinstance(item, str) and 3 <= len(item) <= 500 for item in criteria
    ):
        raise WBRValidationError("At least one valid acceptance criterion is required")
    files = task.get("files")
    if not isinstance(files, dict) or not files or len(files) > MAX_FILES:
        raise WBRValidationError(f"files must contain 1..{MAX_FILES} entries")
    normalized: dict[str, bytes] = {}
    folded: set[str] = set()
    total = 0
    for raw_path, content in files.items():
        path = _safe_relative_path(raw_path)
        key = path.as_posix()
        if key.casefold() in folded:
            raise WBRValidationError("Duplicate artifact path")
        folded.add(key.casefold())
        if not isinstance(content, str):
            raise WBRValidationError("Artifact file contents must be UTF-8 text")
        payload = content.encode("utf-8")
        if len(payload) > MAX_FILE_BYTES:
            raise WBRValidationError(f"Artifact exceeds per-file limit: {key}")
        total += len(payload)
        if total > MAX_TOTAL_BYTES:
            raise WBRValidationError("Task exceeds total artifact size limit")
        normalized[key] = payload
    return {**task, "files": normalized}


def build_artifact_bundle(task: dict[str, Any], output_root: Path) -> dict[str, Any]:
    """Build a bounded ZIP bundle and return digest-backed evidence."""
    validated = validate_task(task)
    output_root = Path(output_root)
    output_root.mkdir(parents=True, exist_ok=True)
    if output_root.is_symlink() or not output_root.is_dir():
        raise WBRValidationError("Artifact output root must be a real directory")
    output_root = output_root.resolve()
    destination = output_root / f"{validated['task_id']}.zip"
    if destination.exists():
        raise WBRValidationError("An artifact already exists for this task_id")

    manifest_files = []
    for path, payload in sorted(validated["files"].items()):
        manifest_files.append({
            "path": path,
            "size_bytes": len(payload),
            "sha256": hashlib.sha256(payload).hexdigest(),
        })
    manifest = {
        "schema_version": "1.0.0",
        "task_id": validated["task_id"],
        "runtime_mode": validated["runtime_mode"],
        "operation": validated["operation"],
        "files": manifest_files,
    }

    with tempfile.TemporaryDirectory(prefix="wbr-", dir=output_root) as temp_dir:
        temp_archive = Path(temp_dir) / "artifact.zip"
        with zipfile.ZipFile(temp_archive, "w", compression=zipfile.ZIP_DEFLATED) as archive:
            for path, payload in sorted(validated["files"].items()):
                info = zipfile.ZipInfo(path)
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o100600 << 16
                archive.writestr(info, payload)
            archive.writestr(
                "_wbr/manifest.json",
                json.dumps(manifest, ensure_ascii=False, sort_keys=True, indent=2),
            )
        # Hard-link publication is atomic and refuses to overwrite an existing artifact.
        try:
            os.link(temp_archive, destination)
        except FileExistsError:
            raise WBRValidationError("An artifact already exists for this task_id") from None
        except OSError as exc:
            raise WBRValidationError(f"Atomic artifact publication is unavailable: {exc}") from exc

    archive_bytes = destination.read_bytes()
    archive_sha = hashlib.sha256(archive_bytes).hexdigest()
    return {
        "schema_version": "1.0.0",
        "task_id": validated["task_id"],
        "status": "PASS",
        "operation": validated["operation"],
        "artifact": {
            "uri": destination.name,
            "media_type": "application/zip",
            "size_bytes": len(archive_bytes),
            "sha256": archive_sha,
        },
        "evidence": {
            "kind": "artifact_manifest",
            "reference": f"sha256:{archive_sha}",
            "file_count": len(manifest_files),
            "files": manifest_files,
        },
        "execution": {
            "mode": validated["runtime_mode"],
            "executor": "wbr.text_bundle",
            "arbitrary_code_execution": False,
        },
    }


def create_wbr_router(output_root: Path, api_token: str | None):
    """Create an authenticated FastAPI router; no token means fail-closed."""
    from fastapi import APIRouter, Header, HTTPException
    from fastapi.responses import FileResponse

    router = APIRouter(prefix="/api/v1/wbr", tags=["workbench-runner"])

    def authorize(authorization: str | None) -> None:
        import hmac

        if not api_token or len(api_token) < 32:
            raise HTTPException(status_code=503, detail="WBR API token is not configured")
        expected = f"Bearer {api_token}"
        if not authorization or not hmac.compare_digest(authorization, expected):
            raise HTTPException(status_code=401, detail="Invalid bearer token")

    @router.post("/jobs")
    def submit_job(payload: dict, authorization: str | None = Header(default=None)):
        authorize(authorization)
        try:
            result = build_artifact_bundle(payload, output_root)
            result["artifact"]["download_path"] = f"/api/v1/wbr/artifacts/{result['task_id']}"
            return result
        except WBRValidationError as exc:
            raise HTTPException(status_code=422, detail=str(exc)) from exc
        except OSError as exc:
            raise HTTPException(status_code=500, detail="Artifact generation failed") from exc

    @router.get("/artifacts/{task_id}")
    def download_artifact(task_id: str, authorization: str | None = Header(default=None)):
        authorize(authorization)
        if not TASK_ID_RE.fullmatch(task_id):
            raise HTTPException(status_code=404, detail="Artifact not found")
        root = Path(output_root)
        if root.is_symlink() or not root.is_dir():
            raise HTTPException(status_code=503, detail="Artifact store is unavailable")
        artifact = root.resolve() / f"{task_id}.zip"
        if artifact.is_symlink() or not artifact.is_file():
            raise HTTPException(status_code=404, detail="Artifact not found")
        return FileResponse(
            path=artifact,
            media_type="application/zip",
            filename=artifact.name,
        )

    return router
