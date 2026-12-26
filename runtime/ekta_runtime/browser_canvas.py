"""Safe static Browser Canvas adapter: inspect and deterministic ZIP packaging only.

This module never executes project JavaScript, HTML, plugins, or shell commands.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import stat
import zipfile
from pathlib import Path, PurePosixPath
from typing import Any

from .game_project import validate_project

MAX_FILES = 2_000
MAX_TOTAL_BYTES = 100_000_000
MAX_FILE_BYTES = 20_000_000
ZIP_EPOCH = (1980, 1, 1, 0, 0, 0)


def inspect_project(project_dir: Path) -> dict[str, Any]:
    report = validate_project(project_dir)
    if report["adapter_id"] != "browser-canvas":
        raise ValueError("Browser Canvas adapter requires adapter_id=browser-canvas")
    if "web" not in report["targets"]:
        raise ValueError("Browser Canvas adapter currently supports only the web target")
    entry = (project_dir.resolve() / report["entry_point"]).resolve()
    if entry.suffix.lower() not in {".html", ".htm"}:
        raise ValueError("Browser Canvas entry point must be an HTML file")
    return {
        "status": "INSPECTED",
        "adapter_id": "browser-canvas",
        "adapter_version": "1.0.0",
        "target": "web",
        "entry_point": report["entry_point"],
        "entry_bytes": report["entry_bytes"],
        "execution_performed": False,
        "network_access_performed": False,
    }


def _project_files(root: Path) -> list[Path]:
    files: list[Path] = []
    total = 0
    for candidate in sorted(root.rglob("*")):
        if candidate.is_symlink():
            raise ValueError(f"Symlinks are not allowed in static packages: {candidate.relative_to(root)}")
        if candidate.is_dir():
            continue
        if not candidate.is_file():
            raise ValueError(f"Unsupported filesystem object: {candidate.relative_to(root)}")
        rel = candidate.relative_to(root)
        if rel.is_absolute() or ".." in rel.parts:
            raise ValueError("Unsafe project path")
        size = candidate.stat().st_size
        if size > MAX_FILE_BYTES:
            raise ValueError(f"File exceeds package limit: {rel}")
        total += size
        files.append(candidate)
        if len(files) > MAX_FILES or total > MAX_TOTAL_BYTES:
            raise ValueError("Project exceeds static package limits")
    return files


def package_project(project_dir: Path, output_zip: Path) -> dict[str, Any]:
    root = project_dir.resolve()
    inspected = inspect_project(root)
    output = output_zip.resolve()
    if output == root or root in output.parents:
        raise ValueError("Package output must be outside the project directory")
    files = _project_files(root)
    output.parent.mkdir(parents=True, exist_ok=True)
    digest = hashlib.sha256()
    total = 0
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in files:
            rel = path.relative_to(root).as_posix()
            data = path.read_bytes()
            total += len(data)
            digest.update(rel.encode("utf-8") + b"\0" + data)
            info = zipfile.ZipInfo(rel, date_time=ZIP_EPOCH)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = (stat.S_IFREG | 0o644) << 16
            archive.writestr(info, data, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
    archive_digest = hashlib.sha256(output.read_bytes()).hexdigest()
    return {
        "status": "PACKAGED",
        "adapter_id": "browser-canvas",
        "adapter_version": "1.0.0",
        "target": "web",
        "archive": str(output),
        "file_count": len(files),
        "uncompressed_bytes": total,
        "content_sha256": digest.hexdigest(),
        "archive_sha256": archive_digest,
        "execution_performed": False,
        "network_access_performed": False,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Safe static Browser Canvas adapter")
    sub = parser.add_subparsers(dest="operation", required=True)
    inspect_cmd = sub.add_parser("inspect")
    inspect_cmd.add_argument("project", type=Path)
    package_cmd = sub.add_parser("package")
    package_cmd.add_argument("project", type=Path)
    package_cmd.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    try:
        if args.operation == "inspect":
            result = inspect_project(args.project)
        else:
            result = package_project(args.project, args.output)
    except (ValueError, OSError, zipfile.BadZipFile) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
