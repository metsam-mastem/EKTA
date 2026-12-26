#!/usr/bin/env python3
"""AEDS source-delivery vertical slice built on EKTA's existing package and delivery engines."""

from __future__ import annotations

import argparse
import contextlib
import io
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path
from typing import Any

import ekta_hypercompress
from delivery import ekta_delivery

ENGINES = ("gzip", "bzip2", "xz")
LICENSE_STATES = ("REVIEWED", "RESTRICTED", "UNKNOWN", "NOT_APPLICABLE")
REDISTRIBUTION_STATES = ("ALLOWED", "PROHIBITED", "CONDITIONAL", "UNKNOWN")


def _safe_slug(value: str) -> str:
    slug = re.sub(r"[^A-Za-z0-9._-]+", "-", value.strip()).strip(".-_")
    if not slug or slug in {".", ".."}:
        raise ValueError("name must contain at least one safe filename character")
    return slug[:80]


def _preflight_source(source: Path) -> Path:
    source = source.expanduser()
    if source.is_symlink():
        raise ValueError("source root must not be a symbolic link")
    source = source.resolve(strict=True)
    if not source.is_dir():
        raise ValueError("source must be a directory")
    regular_files = 0
    for path in source.rglob("*"):
        if path.is_symlink():
            raise ValueError(f"source contains a symbolic link: {path.relative_to(source)}")
        if path.is_file():
            regular_files += 1
    if regular_files == 0:
        raise ValueError("source directory contains no regular files")
    return source


def _write_json(path: Path, value: dict[str, Any]) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
                    encoding="utf-8")


def build_source_delivery(
    *,
    source: Path,
    output: Path,
    delivery_id: str,
    name: str,
    version: str,
    source_revision: str,
    engine: str = "gzip",
    platform: str = "any",
    architecture: str = "any",
    license_status: str = "UNKNOWN",
    redistribution: str = "UNKNOWN",
) -> dict[str, Any]:
    """Build, inventory and verify a source archive without executing its contents."""
    if engine not in ENGINES:
        raise ValueError(f"unsupported archive engine: {engine}")
    if license_status not in LICENSE_STATES:
        raise ValueError(f"unsupported license status: {license_status}")
    if redistribution not in REDISTRIBUTION_STATES:
        raise ValueError(f"unsupported redistribution status: {redistribution}")
    if not version.strip() or any(ch in version for ch in ("/", "\\", "\0")):
        raise ValueError("version must be a non-empty path-safe value")

    source_path = _preflight_source(Path(source))
    raw_output_path = Path(output).expanduser()
    if raw_output_path.is_symlink():
        raise ValueError("output path must not be a symbolic link")
    output_path = raw_output_path.resolve()
    if output_path == source_path or output_path in source_path.parents or source_path in output_path.parents:
        raise ValueError("source and output directories must not overlap")
    if output_path.exists():
        if not output_path.is_dir():
            raise ValueError("output path exists and is not a directory")
        if any(output_path.iterdir()):
            raise ValueError("output directory must be absent or empty")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    stage = Path(tempfile.mkdtemp(prefix=f".{output_path.name}.aeds-", dir=output_path.parent))
    try:
        archive_name = f"{_safe_slug(name)}-{_safe_slug(version)}.ekpak"
        archive_path = stage / archive_name
        # The existing HyperCompress engine is reused; its CLI chatter is not part of this API.
        with contextlib.redirect_stdout(io.StringIO()):
            ekta_hypercompress.compress(source_path, archive_path, engine)
        archive_report = ekta_hypercompress.verify(archive_path)

        manifest_path = stage / "delivery.json"
        manifest = ekta_delivery.create_manifest(
            stage,
            manifest_path,
            delivery_id,
            name,
            "SOURCE",
            version,
            source_revision,
            "source-portable",
            platform,
            architecture,
            license_status,
            redistribution,
        )
        # Manifest generation is not itself a verification result.
        manifest["validation"] = [
            {"check": "delivery-inventory", "status": "NOT_RUN"},
            {"check": "inner-archive-integrity", "status": "NOT_RUN"},
        ]
        _write_json(manifest_path, manifest)

        outer_report = ekta_delivery.verify_manifest(stage, manifest_path)
        inner_report = ekta_hypercompress.verify(archive_path)
        manifest["validation"] = [
            {"check": "delivery-inventory", "status": "PASS",
             "evidence": f"ekta_delivery.verify_manifest: {outer_report['files']} files"},
            {"check": "inner-archive-integrity", "status": "PASS",
             "evidence": f"ekta_hypercompress.verify: {inner_report['files']} files"},
        ]
        _write_json(manifest_path, manifest)
        # Re-evaluate the exact final manifest after recording its evidence.
        outer_report = ekta_delivery.verify_manifest(stage, manifest_path)

        if output_path.exists():
            output_path.rmdir()
        stage.replace(output_path)
        final_archive = output_path / archive_name
        final_manifest = output_path / "delivery.json"
        return {
            "verified": True,
            "delivery_id": delivery_id,
            "archive": str(final_archive),
            "manifest": str(final_manifest),
            "archive_report": archive_report,
            "delivery_report": outer_report,
        }
    except Exception:
        if stage.exists():
            shutil.rmtree(stage, ignore_errors=True)
        raise


def verify_delivery(root: Path, manifest: Path) -> dict[str, Any]:
    """Verify the delivery inventory and every HyperCompress archive in the package."""
    root_path = Path(root).expanduser().resolve(strict=True)
    manifest_path = Path(manifest).expanduser().resolve(strict=True)
    try:
        manifest_path.relative_to(root_path)
    except ValueError as exc:
        raise ValueError("delivery manifest must be inside the delivery root") from exc
    outer_report = ekta_delivery.verify_manifest(root_path, manifest_path)
    archives = sorted(root_path.glob("*.ekpak"))
    if not archives:
        raise ValueError("delivery contains no .ekpak source archive")
    archive_reports = []
    for archive in archives:
        try:
            archive_reports.append({
                "archive": archive.name,
                **ekta_hypercompress.verify(archive),
            })
        except Exception as exc:
            raise ValueError(f"archive verification failed: {archive.name}: {exc}") from exc
    return {
        "verified": True,
        "delivery": outer_report,
        "archives": archive_reports,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)

    build = commands.add_parser("source-bundle", help="build a verified source delivery package")
    build.add_argument("--source", type=Path, required=True)
    build.add_argument("--output", type=Path, required=True)
    build.add_argument("--delivery-id", required=True)
    build.add_argument("--name", required=True)
    build.add_argument("--version", required=True)
    build.add_argument("--source-revision", required=True)
    build.add_argument("--engine", choices=ENGINES, default="gzip")
    build.add_argument("--platform", default="any")
    build.add_argument("--architecture", default="any")
    build.add_argument("--license-status", choices=LICENSE_STATES, default="UNKNOWN")
    build.add_argument("--redistribution", choices=REDISTRIBUTION_STATES, default="UNKNOWN")

    check = commands.add_parser("verify", help="verify a source delivery package")
    check.add_argument("--root", type=Path, required=True)
    check.add_argument("--manifest", type=Path, required=True)

    args = parser.parse_args(argv)
    try:
        if args.command == "source-bundle":
            result = build_source_delivery(
                source=args.source,
                output=args.output,
                delivery_id=args.delivery_id,
                name=args.name,
                version=args.version,
                source_revision=args.source_revision,
                engine=args.engine,
                platform=args.platform,
                architecture=args.architecture,
                license_status=args.license_status,
                redistribution=args.redistribution,
            )
        else:
            result = verify_delivery(args.root, args.manifest)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"aeds: error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
