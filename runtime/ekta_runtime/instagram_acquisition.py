"""Policy-gated, local-first Instagram media acquisition adapters.

Unofficial extractors are opt-in, run without browser cookies or proxy settings,
and are limited to individually submitted post/Reel URLs. This module never
installs tools, logs in, or bypasses access controls.
"""
from __future__ import annotations

import hashlib
import json
import mimetypes
import os
import shutil
import subprocess
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable, Any

from .instagram_urls import normalize_instagram_url


class AcquisitionError(RuntimeError):
    """Acquisition failure with a stable machine-readable code."""

    def __init__(self, code: str, message: str):
        self.code = code
        super().__init__(f"{code}: {message}")


@dataclass(frozen=True)
class AcquisitionConfig:
    timeout_seconds: int = 180
    max_files: int = 40
    max_total_bytes: int = 250 * 1024 * 1024
    max_single_file_bytes: int = 100 * 1024 * 1024

    def __post_init__(self) -> None:
        if not 1 <= self.timeout_seconds <= 600:
            raise ValueError("timeout_seconds must be between 1 and 600")
        if self.max_files < 1 or self.max_total_bytes < 1 or self.max_single_file_bytes < 1:
            raise ValueError("file and byte quotas must be positive")


_IMAGE_MIME_TYPES = {"image/jpeg", "image/png", "image/webp", "image/gif", "image/avif"}
_VIDEO_MIME_TYPES = {"video/mp4", "video/webm", "video/quicktime", "video/mpeg"}


def _write_json_atomic(path: Path, payload: dict[str, Any]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temporary.replace(path)


def _load_record(record_path: str | Path) -> tuple[Path, dict[str, Any]]:
    path = Path(record_path).expanduser()
    if not path.is_file() or path.is_symlink():
        raise AcquisitionError("RECORD_NOT_FOUND", "A regular local intake record is required")
    try:
        record = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError):
        raise AcquisitionError("INVALID_RECORD", "The intake record is unreadable or invalid") from None
    if not isinstance(record, dict) or record.get("platform") != "instagram":
        raise AcquisitionError("INVALID_RECORD", "The record is not an Instagram intake record")
    try:
        canonical, content_type, _ = normalize_instagram_url(record["source_url"])
    except (KeyError, ValueError):
        raise AcquisitionError("INVALID_RECORD", "The record source URL is invalid") from None
    if canonical != record.get("source_url") or content_type != record.get("content_type"):
        raise AcquisitionError("INVALID_RECORD", "The record URL and content type are inconsistent")
    return path, record


def _select_adapter(content_type: str, requested: str) -> str:
    if requested == "auto":
        if content_type == "reel":
            return "yt-dlp"
        if content_type == "post":
            return "gallery-dl"
        raise AcquisitionError("UNSUPPORTED_CONTENT_TYPE", "Only individual Instagram posts and Reels are supported")
    if requested not in {"yt-dlp", "gallery-dl"}:
        raise AcquisitionError("UNSUPPORTED_ADAPTER", "Adapter must be auto, yt-dlp, or gallery-dl")
    if content_type not in {"post", "reel"}:
        raise AcquisitionError("UNSUPPORTED_CONTENT_TYPE", "Only individual Instagram posts and Reels are supported")
    return requested


def _build_command(adapter: str, executable: str, url: str, output_dir: Path, config: AcquisitionConfig) -> list[str]:
    if adapter == "yt-dlp":
        return [
            executable, "--ignore-config", "--no-cache-dir", "--no-warnings", "--no-progress",
            "--no-playlist", "--no-part", "--no-write-info-json", "--no-write-thumbnail",
            "--no-write-subs", "--no-write-auto-subs", "--max-filesize",
            str(config.max_single_file_bytes), "--paths", str(output_dir),
            "--output", "%(id)s.%(ext)s", url,
        ]
    return [
        executable, "--config-ignore", "--no-mtime", "--no-part",
        "--directory", str(output_dir), "--filename", "{num:>03}.{extension}", url,
    ]


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _inventory_assets(record_dir: Path, output_dir: Path, config: AcquisitionConfig) -> list[dict[str, Any]]:
    assets: list[dict[str, Any]] = []
    total_bytes = 0
    for root, dirs, filenames in os.walk(output_dir, followlinks=False):
        root_path = Path(root)
        for directory in dirs:
            if (root_path / directory).is_symlink():
                raise AcquisitionError("UNSAFE_ASSET_PATH", "Extractor created a symbolic-link directory")
        for filename in filenames:
            path = root_path / filename
            if path.is_symlink() or not path.is_file():
                raise AcquisitionError("UNSAFE_ASSET_PATH", "Extractor created a non-regular asset")
            try:
                path.resolve(strict=True).relative_to(output_dir.resolve(strict=True))
            except (OSError, ValueError):
                raise AcquisitionError("UNSAFE_ASSET_PATH", "Asset escaped the designated output directory") from None
            mime_type, _ = mimetypes.guess_type(path.name)
            if mime_type not in _IMAGE_MIME_TYPES | _VIDEO_MIME_TYPES:
                raise AcquisitionError("UNSUPPORTED_MEDIA_FILE", f"Unsupported extracted file type: {path.suffix or 'unknown'}")
            size = path.stat().st_size
            if size > config.max_single_file_bytes:
                raise AcquisitionError("BYTE_QUOTA_EXCEEDED", "An extracted file exceeds the per-file quota")
            total_bytes += size
            if total_bytes > config.max_total_bytes:
                raise AcquisitionError("BYTE_QUOTA_EXCEEDED", "Extracted media exceeds the total byte quota")
            digest = _sha256_file(path)
            assets.append({
                "asset_id": "ICI-ASSET-" + digest[:16].upper(),
                "relative_path": path.relative_to(record_dir).as_posix(),
                "sha256": digest,
                "mime_type": mime_type,
                "byte_size": size,
                "rights_status": "AUTHORIZED",
            })
            if len(assets) > config.max_files:
                raise AcquisitionError("FILE_QUOTA_EXCEEDED", "Extracted media exceeds the file-count quota")
    if not assets:
        raise AcquisitionError("NO_MEDIA_EXTRACTED", "The extractor completed without producing supported media files")
    return sorted(assets, key=lambda item: item["relative_path"])


def acquire_instagram_media(
    record_path: str | Path,
    *,
    adapter: str = "auto",
    rights_approved: bool = False,
    allow_unofficial_extractor: bool = False,
    runner: Callable[..., Any] = subprocess.run,
    executable_resolver: Callable[[str], str | None] = shutil.which,
    config: AcquisitionConfig | None = None,
) -> dict[str, Any]:
    """Acquire one post/Reel into its local record directory after explicit approvals."""
    path, record = _load_record(record_path)
    if record.get("rights_review") == "BLOCKED":
        raise AcquisitionError("RIGHTS_BLOCKED", "The record is marked as rights-blocked")
    if not rights_approved:
        raise AcquisitionError("RIGHTS_APPROVAL_REQUIRED", "Confirm that personal analysis and local retention are authorized")
    if not allow_unofficial_extractor:
        raise AcquisitionError("EXTRACTOR_OPT_IN_REQUIRED", "Unofficial extraction requires a separate explicit opt-in")

    selected = _select_adapter(record["content_type"], adapter)
    executable = executable_resolver(selected)
    if not executable:
        raise AcquisitionError("ADAPTER_UNAVAILABLE", f"{selected} is not installed; no installation was attempted")

    limits = config or AcquisitionConfig()
    record_dir = path.parent.resolve()
    output_dir = record_dir / "assets"
    if output_dir.exists():
        if output_dir.is_symlink() or any(output_dir.iterdir()):
            raise AcquisitionError("ASSET_DIRECTORY_NOT_EMPTY", "Refusing to overwrite an existing asset directory")
        output_dir.rmdir()
    output_dir.mkdir(parents=True, exist_ok=False)

    command = _build_command(selected, executable, record["source_url"], output_dir, limits)
    try:
        completed = runner(
            command, capture_output=True, text=True, timeout=limits.timeout_seconds,
            shell=False, check=False,
        )
    except subprocess.TimeoutExpired:
        shutil.rmtree(output_dir, ignore_errors=True)
        record["acquisition_status"] = "FAIL"
        record["media_status"] = "NOT_PRESENT"
        record.setdefault("notes", []).append("Acquisition failed: TIMEOUT")
        _write_json_atomic(path, record)
        raise AcquisitionError("EXTRACTION_TIMEOUT", "The extractor exceeded its configured timeout") from None
    except OSError:
        shutil.rmtree(output_dir, ignore_errors=True)
        record["acquisition_status"] = "FAIL"
        record["media_status"] = "NOT_PRESENT"
        record.setdefault("notes", []).append("Acquisition failed: EXECUTION_ERROR")
        _write_json_atomic(path, record)
        raise AcquisitionError("EXTRACTION_EXECUTION_FAILED", "The extractor could not be started") from None

    if completed.returncode != 0:
        shutil.rmtree(output_dir, ignore_errors=True)
        record["acquisition_status"] = "FAIL"
        record["media_status"] = "NOT_PRESENT"
        record.setdefault("notes", []).append("Acquisition failed: extractor returned a non-zero exit status")
        _write_json_atomic(path, record)
        raise AcquisitionError("EXTRACTION_FAILED", "The extractor returned a non-zero exit status; diagnostics were not copied into the archive")

    try:
        assets = _inventory_assets(record_dir, output_dir, limits)
    except AcquisitionError as exc:
        shutil.rmtree(output_dir, ignore_errors=True)
        record["acquisition_status"] = "FAIL"
        record["media_status"] = "NOT_PRESENT"
        record.setdefault("notes", []).append(f"Acquisition failed: {exc.code}")
        _write_json_atomic(path, record)
        raise
    record["assets"] = assets
    record["acquisition_status"] = "PASS"
    record["media_status"] = "PRESENT"
    record["rights_review"] = "APPROVED_FOR_PERSONAL_ANALYSIS"
    record.setdefault("provenance", {})["capture_method"] = f"unofficial-extractor:{selected}"
    record.setdefault("notes", []).append(
        "Media acquired for personal analysis under explicit operator approval; extractor access remains best-effort."
    )
    acquired_at = datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
    result = {
        "schema_version": "1.0.0",
        "record_id": record["record_id"],
        "source_url": record["source_url"],
        "adapter": selected,
        "acquired_at": acquired_at,
        "status": "PASS",
        "assets": assets,
    }
    _write_json_atomic(path, record)
    _write_json_atomic(record_dir / "acquisition.json", result)
    return result
