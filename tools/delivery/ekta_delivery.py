#!/usr/bin/env python3
"""Create and verify EKTA delivery manifests using only the Python standard library."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path, PurePosixPath

SCHEMA_VERSION = "1.0.0"
CLASSES = {"SOURCE", "BINARY", "APPLICATION", "RUNTIME", "MODEL", "DATA",
           "KNOWLEDGE", "MEDIA", "HARDWARE", "SERVICE"}
SHA_RE = re.compile(r"^[a-f0-9]{64}$")
ID_RE = re.compile(r"^[A-Z0-9][A-Z0-9._-]{3,79}$")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def safe_relative(raw: str) -> PurePosixPath:
    rel = PurePosixPath(raw)
    if rel.is_absolute() or not rel.parts or any(p in {"", ".", ".."} for p in rel.parts):
        raise ValueError(f"unsafe relative path: {raw}")
    if "\\" in raw:
        raise ValueError(f"backslash path is not portable: {raw}")
    return rel


def create_manifest(root: Path, output: Path, delivery_id: str, name: str,
                    kind: str, version: str, revision: str, profile: str,
                    platform: str, architecture: str, license_status: str,
                    redistribution: str) -> dict:
    root = root.resolve(strict=True)
    if not root.is_dir():
        raise ValueError("root must be a directory")
    if not ID_RE.fullmatch(delivery_id):
        raise ValueError("invalid delivery_id")
    if kind not in CLASSES:
        raise ValueError(f"unsupported artifact class: {kind}")
    if not re.fullmatch(r"[0-9a-fA-F]{7,64}", revision):
        raise ValueError("source revision must be a 7-64 character hexadecimal commit")
    output_abs = output.resolve()
    entries = []
    for path in sorted(root.rglob("*")):
        if path.is_symlink():
            raise ValueError(f"symlink is not allowed in delivery root: {path}")
        if not path.is_file():
            continue
        rel = path.relative_to(root).as_posix()
        safe_relative(rel)
        if path.resolve() == output_abs:
            continue
        entries.append({"path": rel, "size_bytes": path.stat().st_size,
                        "sha256": sha256(path)})
    if not entries:
        raise ValueError("delivery root contains no regular files")
    return {
        "schema_version": SCHEMA_VERSION,
        "delivery_id": delivery_id,
        "name": name,
        "artifact_class": kind,
        "version": version,
        "source": {"repository": "EKTA", "revision": revision},
        "target": {"profile": profile, "platform": platform, "architecture": architecture},
        "artifacts": entries,
        "policy": {"license_status": license_status, "redistribution": redistribution},
        "validation": [{"check": "manifest-inventory", "status": "NOT_RUN"}],
        "status": "PACKAGED"
    }


def verify_manifest(root: Path, manifest_path: Path) -> dict:
    root = root.resolve(strict=True)
    data = json.loads(manifest_path.read_text(encoding="utf-8"))
    if data.get("schema_version") != SCHEMA_VERSION:
        raise ValueError("unsupported schema_version")
    if not ID_RE.fullmatch(data.get("delivery_id", "")):
        raise ValueError("invalid delivery_id")
    if data.get("artifact_class") not in CLASSES:
        raise ValueError("invalid artifact_class")
    artifacts = data.get("artifacts")
    if not isinstance(artifacts, list) or not artifacts:
        raise ValueError("artifacts must be a non-empty list")
    seen = set()
    for item in artifacts:
        if not isinstance(item, dict):
            raise ValueError("artifact entry must be an object")
        rel = safe_relative(item["path"])
        key = rel.as_posix()
        if key in seen:
            raise ValueError(f"duplicate artifact path: {key}")
        seen.add(key)
        unresolved = root / Path(*rel.parts)
        cursor = root
        for part in rel.parts:
            cursor = cursor / part
            if cursor.is_symlink():
                raise ValueError(f"symlink is not allowed: {key}")
        target = unresolved.resolve(strict=True)
        if root != target and root not in target.parents:
            raise ValueError(f"path escapes root: {key}")
        if not target.is_file():
            raise ValueError(f"not a regular file: {key}")
        if target.stat().st_size != item["size_bytes"]:
            raise ValueError(f"size mismatch: {key}")
        expected = item["sha256"]
        if not isinstance(expected, str) or not SHA_RE.fullmatch(expected):
            raise ValueError(f"invalid SHA-256: {key}")
        if sha256(target) != expected:
            raise ValueError(f"SHA-256 mismatch: {key}")
    actual = set()
    for path in root.rglob("*"):
        if path.is_symlink():
            raise ValueError(f"symlink is not allowed: {path.relative_to(root)}")
        if path.is_file():
            actual.add(path.relative_to(root).as_posix())
    manifest_abs = manifest_path.resolve()
    try:
        manifest_rel = manifest_abs.relative_to(root).as_posix()
        actual.discard(manifest_rel)
    except ValueError:
        pass
    if actual != seen:
        missing = sorted(seen - actual)
        extra = sorted(actual - seen)
        raise ValueError(f"file inventory mismatch; missing={missing}, unlisted={extra}")
    return {"verified": True, "delivery_id": data["delivery_id"],
            "files": len(artifacts), "bytes": sum(x["size_bytes"] for x in artifacts)}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    build = sub.add_parser("manifest", help="inventory a delivery directory and write its manifest")
    build.add_argument("--root", type=Path, required=True)
    build.add_argument("--output", type=Path, required=True)
    build.add_argument("--delivery-id", required=True)
    build.add_argument("--name", required=True)
    build.add_argument("--kind", choices=sorted(CLASSES), required=True)
    build.add_argument("--version", required=True)
    build.add_argument("--source-revision", required=True)
    build.add_argument("--profile", default="source-portable")
    build.add_argument("--platform", default="any")
    build.add_argument("--architecture", default="any")
    build.add_argument("--license-status", choices=["REVIEWED", "RESTRICTED", "UNKNOWN", "NOT_APPLICABLE"], default="UNKNOWN")
    build.add_argument("--redistribution", choices=["ALLOWED", "PROHIBITED", "CONDITIONAL", "UNKNOWN"], default="UNKNOWN")
    check = sub.add_parser("verify", help="verify every file in a delivery manifest")
    check.add_argument("--root", type=Path, required=True)
    check.add_argument("--manifest", type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        if args.command == "manifest":
            data = create_manifest(args.root, args.output, args.delivery_id, args.name,
                                   args.kind, args.version, args.source_revision, args.profile,
                                   args.platform, args.architecture, args.license_status,
                                   args.redistribution)
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n",
                                   encoding="utf-8")
            report = verify_manifest(args.root, args.output)
            data["validation"] = [{
                "check": "manifest-inventory",
                "status": "PASS",
                "evidence": f"verify_manifest: {report['files']} files, {report['bytes']} bytes",
            }]
            args.output.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\\n",
                                   encoding="utf-8")
            # Verify the exact final manifest after recording the evidence.
            verify_manifest(args.root, args.output)
            print(json.dumps({"created": str(args.output), "files": len(data["artifacts"])}, indent=2))
        else:
            print(json.dumps(verify_manifest(args.root, args.manifest), indent=2))
        return 0
    except (OSError, ValueError, KeyError, TypeError, json.JSONDecodeError) as exc:
        print(f"ekta-delivery: error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
