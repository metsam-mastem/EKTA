#!/usr/bin/env python3
"""Local stdio MCP adapter for the bounded, read-only RealityProbe CLI."""
from __future__ import annotations

from pathlib import Path
from typing import Any

from mcp.server.fastmcp import FastMCP

from tools.realityprobe.cli import load_claim, run

ADAPTER_VERSION = "0.1.0"
MAX_CLAIM_BYTES = 256 * 1024

mcp = FastMCP("JARYAN RealityProbe")


def assess_claim_file(claim_file: str, target_root: str) -> dict[str, Any]:
    """Assess one explicit claim file against one explicit local directory.

    This function performs no network access, arbitrary command execution,
    writes to the target, or canonical EKTA evidence promotion.
    """
    claim_path = Path(claim_file).expanduser()
    if claim_path.is_symlink():
        raise ValueError("claim_file must not be a symbolic link")
    try:
        claim_path = claim_path.resolve(strict=True)
    except (FileNotFoundError, OSError):
        raise ValueError("claim_file does not exist or cannot be resolved") from None
    if not claim_path.is_file():
        raise ValueError("claim_file must be a regular file")
    if claim_path.stat().st_size > MAX_CLAIM_BYTES:
        raise ValueError("claim_file exceeds the 256 KiB size limit")

    root_path = Path(target_root).expanduser()
    if root_path.is_symlink():
        raise ValueError("target_root must not be a symbolic link")
    try:
        root_path = root_path.resolve(strict=True)
    except (FileNotFoundError, OSError):
        raise ValueError("target_root does not exist or cannot be resolved") from None
    if not root_path.is_dir():
        raise ValueError("target_root must be an existing directory")

    claim = load_claim(claim_path)
    report = run(claim, root_path)
    report["adapter"] = {
        "name": "JARYAN RealityProbe MCP Adapter",
        "version": ADAPTER_VERSION,
        "mode": "READ_ONLY",
        "canonical_evidence_promotion": False,
    }
    return report


@mcp.tool()
def assess_local_claim(claim_file: str, target_root: str) -> dict[str, Any]:
    """Run a bounded read-only RealityProbe assessment.

    Both paths must be supplied explicitly. The claim file is limited to
    256 KiB; the target must be an existing non-symlink directory.
    """
    return assess_claim_file(claim_file, target_root)


def main() -> None:
    """Start the MCP server over stdio (no network listener)."""
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
