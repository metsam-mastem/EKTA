"""Local stdio MCP adapter for EKTA Workbench Runner.

This adapter starts no network listener. It exposes the bounded WBR operations
to a local MCP host; remote access must use the authenticated HTTPS API.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import zipfile
from pathlib import Path
from typing import Any

from mcp.server.fastmcp import FastMCP

from .wbr import build_artifact_bundle

mcp = FastMCP("EKTA Workbench Runner")
_DEFAULT_ROOT = Path(os.environ.get("EKTA_ROOT", Path.cwd())).resolve()
ARTIFACT_ROOT = _DEFAULT_ROOT / ".ekta" / "wbr" / "artifacts"
_TASK_ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{2,79}$")


@mcp.tool()
def wbr_generate_artifact(task: dict[str, Any]) -> dict[str, Any]:
    """Generate a bounded ZIP artifact from model-authored UTF-8 text files."""
    result = build_artifact_bundle(task, ARTIFACT_ROOT)
    result["artifact"]["local_path"] = str((ARTIFACT_ROOT / result["artifact"]["uri"]).resolve())
    return result


@mcp.tool()
def wbr_inspect_artifact(task_id: str) -> dict[str, Any]:
    """Verify an existing WBR ZIP digest and return its embedded manifest."""
    if not isinstance(task_id, str) or not _TASK_ID_RE.fullmatch(task_id):
        raise ValueError("Invalid task_id")
    if ARTIFACT_ROOT.is_symlink() or not ARTIFACT_ROOT.is_dir():
        raise FileNotFoundError("WBR artifact store is unavailable")
    artifact = ARTIFACT_ROOT.resolve() / f"{task_id}.zip"
    if artifact.is_symlink() or not artifact.is_file() or not zipfile.is_zipfile(artifact):
        raise FileNotFoundError("WBR artifact was not found")
    payload = artifact.read_bytes()
    digest = hashlib.sha256(payload).hexdigest()
    with zipfile.ZipFile(artifact, "r") as archive:
        names = archive.namelist()
        if names.count("_wbr/manifest.json") != 1:
            raise ValueError("Artifact manifest is missing or duplicated")
        manifest = json.loads(archive.read("_wbr/manifest.json"))
    if manifest.get("task_id") != task_id:
        raise ValueError("Artifact manifest task_id mismatch")
    return {
        "task_id": task_id,
        "verified": True,
        "sha256": digest,
        "size_bytes": len(payload),
        "local_path": str(artifact),
        "manifest": manifest,
    }


def main() -> None:
    """Run the local MCP server over stdio."""
    mcp.run()


if __name__ == "__main__":
    main()
