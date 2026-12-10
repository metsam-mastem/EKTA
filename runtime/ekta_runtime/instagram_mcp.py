"""Optional MCP server exposing ICI intake, acquisition and media to local agents.

Install the `instagram-mcp` extra before running this module. The server is
local/stdio by default; it does not create a public network listener.
"""
from __future__ import annotations

import json
import mimetypes
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

from mcp.server.fastmcp import FastMCP, Image

from .instagram_acquisition import AcquisitionError, acquire_instagram_media
from .instagram_intake import create_intake_record

mcp = FastMCP("EKTA Instagram Content Intelligence")
_RECORD_ID_RE = re.compile(r"^ICI-[A-F0-9]{16}$")
_MAX_IMAGE_BYTES = 20 * 1024 * 1024


def _record_path(record_id: str, archive_root: str) -> Path:
    if not _RECORD_ID_RE.fullmatch(record_id):
        raise ValueError("Invalid ICI record ID")
    path = Path(archive_root).expanduser() / "instagram" / record_id / "record.json"
    if not path.is_file() or path.is_symlink():
        raise FileNotFoundError("ICI record was not found")
    return path


def _asset_path(record_id: str, asset_id: str, archive_root: str) -> tuple[Path, dict]:
    record_path = _record_path(record_id, archive_root)
    record = json.loads(record_path.read_text(encoding="utf-8"))
    matches = [item for item in record.get("assets", []) if item.get("asset_id") == asset_id]
    if len(matches) != 1:
        raise FileNotFoundError("Asset ID was not found in this record")
    asset = matches[0]
    root = record_path.parent.resolve()
    candidate = root / asset["relative_path"]
    if candidate.is_symlink():
        raise ValueError("Asset is a symbolic link")
    path = candidate.resolve(strict=True)
    if not path.is_file():
        raise ValueError("Asset is not a regular file")
    try:
        path.relative_to(root)
    except ValueError:
        raise ValueError("Asset path escapes the record directory") from None
    return path, asset


@mcp.tool()
def register_instagram_url(url: str, archive_root: str = ".ekta/archive") -> dict:
    """Validate an Instagram URL and create or return its local intake record."""
    return create_intake_record(url, archive_root)


@mcp.tool()
def inspect_instagram_record(record_id: str, archive_root: str = ".ekta/archive") -> dict:
    """Read the local provenance and acquisition manifest for an ICI record."""
    path = _record_path(record_id, archive_root)
    return json.loads(path.read_text(encoding="utf-8"))


@mcp.tool()
def acquire_instagram_post(
    record_id: str,
    archive_root: str = ".ekta/archive",
    adapter: str = "auto",
    rights_approved: bool = False,
    allow_unofficial_extractor: bool = False,
) -> dict:
    """Acquire one post/Reel only after separate rights and extractor approvals."""
    path = _record_path(record_id, archive_root)
    return acquire_instagram_media(
        path,
        adapter=adapter,
        rights_approved=rights_approved,
        allow_unofficial_extractor=allow_unofficial_extractor,
    )


@mcp.tool()
def read_instagram_image(record_id: str, asset_id: str, archive_root: str = ".ekta/archive") -> Image:
    """Return one archived image as MCP image content for multimodal model inspection."""
    path, asset = _asset_path(record_id, asset_id, archive_root)
    if not asset.get("mime_type", "").startswith("image/"):
        raise ValueError("The requested asset is not an image")
    payload = path.read_bytes()
    if len(payload) > _MAX_IMAGE_BYTES:
        raise ValueError("Image exceeds the MCP transfer size limit")
    image_format = asset["mime_type"].split("/", 1)[1]
    if image_format not in {"jpeg", "png", "webp", "gif"}:
        raise ValueError("MCP image delivery supports JPEG, PNG, WebP and GIF assets")
    return Image(data=payload, format=image_format)


@mcp.tool()
def extract_instagram_video_frames(
    record_id: str,
    asset_id: str,
    archive_root: str = ".ekta/archive",
    max_frames: int = 6,
    interval_seconds: int = 5,
) -> list[Image]:
    """Extract a bounded set of representative video frames and return them as MCP images."""
    if not 1 <= max_frames <= 8 or not 1 <= interval_seconds <= 30:
        raise ValueError("max_frames must be 1..8 and interval_seconds 1..30")
    video_path, asset = _asset_path(record_id, asset_id, archive_root)
    if not asset.get("mime_type", "").startswith("video/"):
        raise ValueError("The requested asset is not a video")
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise RuntimeError("ffmpeg is not installed; video-frame extraction is unavailable")
    with tempfile.TemporaryDirectory(prefix="ekta-ici-frames-") as temporary:
        pattern = str(Path(temporary) / "frame-%03d.jpg")
        command = [
            ffmpeg, "-nostdin", "-v", "error", "-i", str(video_path),
            "-vf", f"fps=1/{interval_seconds},scale=768:-1",
            "-frames:v", str(max_frames), "-q:v", "4", "-y", pattern,
        ]
        completed = subprocess.run(command, capture_output=True, text=True, timeout=90, shell=False, check=False)
        if completed.returncode != 0:
            raise RuntimeError("ffmpeg could not extract video frames")
        frames = sorted(Path(temporary).glob("frame-*.jpg"))
        if not frames:
            raise RuntimeError("No video frames were extracted")
        return [Image(data=frame.read_bytes(), format="jpeg") for frame in frames]


@mcp.tool()
def prepare_instagram_ai_handoff(record_id: str, archive_root: str = ".ekta/archive") -> dict:
    """Prepare a source-linked analysis handoff with local asset IDs and paths."""
    path = _record_path(record_id, archive_root)
    record = json.loads(path.read_text(encoding="utf-8"))
    return {
        "record_id": record_id,
        "source_url": record["source_url"],
        "content_type": record["content_type"],
        "acquisition_status": record["acquisition_status"],
        "media_status": record["media_status"],
        "assets": [
            {
                "asset_id": asset["asset_id"],
                "mime_type": asset["mime_type"],
                "byte_size": asset.get("byte_size"),
                "sha256": asset["sha256"],
                "local_path": str((path.parent / asset["relative_path"]).resolve()),
            }
            for asset in record.get("assets", [])
        ],
        "analysis_instruction": (
            "Inspect only the supplied assets. Separate visible/audio evidence from interpretation; "
            "transcribe speech and on-screen text where possible; preserve the source URL and asset IDs; "
            "flag uncertain claims and do not infer missing context."
        ),
        "notice": "Local paths are available to this MCP host. Image and video-frame tools return media content directly.",
    }


def main() -> None:
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
