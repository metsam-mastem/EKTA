#!/usr/bin/env python3
"""EKTA HyperCompress MVP: lossless directory packaging with integrity manifest."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import sys
import tarfile
import tempfile
from pathlib import Path, PurePosixPath

MANIFEST_NAME = "EKTA-HYPERCOMPRESS-MANIFEST.json"
ENGINES = {"gzip": "w:gz", "bzip2": "w:bz2", "xz": "w:xz"}
PROFILES = {"fast": "gzip", "balanced": "gzip", "maximum": "xz",
            "source-code": "xz", "portable": "gzip"}


def digest_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def collect_files(source: Path) -> list[Path]:
    return sorted(p for p in source.rglob("*") if p.is_file() and not p.is_symlink())


def compress(source: Path, output: Path, engine: str) -> None:
    source = source.resolve()
    output = output.resolve()
    if not source.is_dir():
        raise ValueError(f"source is not a directory: {source}")
    if output == source or source in output.parents:
        raise ValueError("output archive must be outside the source directory")
    if engine not in ENGINES:
        raise ValueError(f"unsupported engine: {engine}")
    files = collect_files(source)
    entries = []
    for path in files:
        entries.append({
            "path": path.relative_to(source).as_posix(),
            "size": path.stat().st_size,
            "sha256": digest_file(path),
        })
    manifest = {
        "format": "EKTA-HYPERCOMPRESS",
        "format_version": 1,
        "engine": engine,
        "hash": "sha256",
        "files": entries,
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    with tarfile.open(output, ENGINES[engine], dereference=False) as archive:
        info = tarfile.TarInfo(MANIFEST_NAME)
        payload = json.dumps(manifest, ensure_ascii=False, sort_keys=True, indent=2).encode()
        import io
        info.size = len(payload)
        archive.addfile(info, io.BytesIO(payload))
        for path in files:
            archive.add(path, arcname=path.relative_to(source).as_posix(), recursive=False)
    print(json.dumps({"archive": str(output), "files": len(entries),
                      "source_bytes": sum(x["size"] for x in entries),
                      "archive_bytes": output.stat().st_size, "engine": engine},
                     ensure_ascii=False, indent=2))


def read_manifest(archive: tarfile.TarFile) -> dict:
    try:
        member = archive.getmember(MANIFEST_NAME)
    except KeyError as exc:
        raise ValueError("EKTA manifest missing") from exc
    if not member.isfile() or member.size > 16 * 1024 * 1024:
        raise ValueError("invalid or oversized manifest")
    stream = archive.extractfile(member)
    if stream is None:
        raise ValueError("manifest cannot be read")
    data = json.load(stream)
    if data.get("format") != "EKTA-HYPERCOMPRESS" or data.get("format_version") != 1:
        raise ValueError("unsupported package format")
    return data


def verify(archive_path: Path) -> dict:
    with tarfile.open(archive_path, "r:*") as archive:
        manifest = read_manifest(archive)
        expected = {item["path"]: item for item in manifest["files"]}
        actual = {m.name: m for m in archive.getmembers()
                  if m.name != MANIFEST_NAME and m.isfile()}
        if set(expected) != set(actual):
            raise ValueError("archive members do not match manifest")
        for name, item in expected.items():
            member = actual[name]
            if member.size != item["size"]:
                raise ValueError(f"size mismatch: {name}")
            stream = archive.extractfile(member)
            if stream is None:
                raise ValueError(f"cannot read: {name}")
            h = hashlib.sha256()
            for block in iter(lambda: stream.read(1024 * 1024), b""):
                h.update(block)
            if h.hexdigest() != item["sha256"]:
                raise ValueError(f"SHA-256 mismatch: {name}")
    return {"verified": True, "files": len(expected), "engine": manifest["engine"]}


def inspect(archive_path: Path) -> dict:
    with tarfile.open(archive_path, "r:*") as archive:
        manifest = read_manifest(archive)
    return {"format": manifest["format"], "version": manifest["format_version"],
            "engine": manifest["engine"], "files": len(manifest["files"]),
            "source_bytes": sum(x["size"] for x in manifest["files"]),
            "archive_bytes": archive_path.stat().st_size}


def safe_extract(archive_path: Path, destination: Path) -> dict:
    destination = destination.resolve()
    if destination.exists() and any(destination.iterdir()):
        raise ValueError("destination must be absent or empty")
    destination.mkdir(parents=True, exist_ok=True)
    with tarfile.open(archive_path, "r:*") as archive:
        manifest = read_manifest(archive)
        expected = {item["path"] for item in manifest["files"]}
        for member in archive.getmembers():
            if member.name == MANIFEST_NAME:
                continue
            relative = PurePosixPath(member.name)
            if relative.is_absolute() or ".." in relative.parts or not member.isfile():
                raise ValueError(f"unsafe archive member: {member.name}")
            if member.name not in expected:
                raise ValueError(f"unlisted archive member: {member.name}")
            target = (destination / Path(*relative.parts)).resolve()
            if destination != target and destination not in target.parents:
                raise ValueError(f"path escapes destination: {member.name}")
            target.parent.mkdir(parents=True, exist_ok=True)
            source = archive.extractfile(member)
            if source is None:
                raise ValueError(f"cannot read: {member.name}")
            with source, target.open("wb") as sink:
                shutil.copyfileobj(source, sink, 1024 * 1024)
    result = verify(archive_path)
    for item in manifest["files"]:
        target = destination / Path(*PurePosixPath(item["path"]).parts)
        if target.stat().st_size != item["size"] or digest_file(target) != item["sha256"]:
            raise ValueError(f"extracted file failed integrity check: {item['path']}")
    return {"extracted": True, "destination": str(destination), **result}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    pack = sub.add_parser("compress")
    pack.add_argument("source", type=Path)
    pack.add_argument("--output", type=Path, required=True)
    pack.add_argument("--engine", choices=sorted(ENGINES))
    pack.add_argument("--profile", choices=sorted(PROFILES), default="balanced")
    for command in ("inspect", "verify"):
        item = sub.add_parser(command)
        item.add_argument("archive", type=Path)
    extract = sub.add_parser("extract")
    extract.add_argument("archive", type=Path)
    extract.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    try:
        if args.command == "compress":
            compress(args.source, args.output, args.engine or PROFILES[args.profile])
            result = 0
        elif args.command == "inspect":
            print(json.dumps(inspect(args.archive), indent=2))
            result = 0
        elif args.command == "verify":
            print(json.dumps(verify(args.archive), indent=2))
            result = 0
        else:
            print(json.dumps(safe_extract(args.archive, args.output), indent=2))
            result = 0
        return result
    except (OSError, ValueError, tarfile.TarError, json.JSONDecodeError) as exc:
        print(f"hypercompress: error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
