#!/usr/bin/env python3
"""Create and verify SHA-256 manifests for locally acquired model bundles."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath

CATALOG = Path(__file__).resolve().parents[2] / "docs" / "AI_FOUNDRY" / "MODEL_CATALOG.json"
_SHA256 = re.compile(r"^[0-9a-f]{64}$")
_SAFE_ROOT = re.compile(r"^[A-Za-z0-9._-]+$")


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def files_under(root: Path):
    for path in sorted(root.rglob("*")):
        if path.is_symlink():
            raise ValueError(f"symlink is not allowed in a model bundle: {path}")
        if path.is_file():
            yield path


def validate_catalog() -> int:
    data = json.loads(CATALOG.read_text(encoding="utf-8"))
    errors = []
    ids = set()
    for item in data.get("models", []):
        mid = item.get("model_id")
        if not mid or mid in ids:
            errors.append(f"missing or duplicate model_id: {mid!r}")
        ids.add(mid)
        if not item.get("upstream", "").startswith("https://"):
            errors.append(f"{mid}: missing HTTPS upstream")
        if item.get("state") != "research_candidate":
            errors.append(f"{mid}: unexpected starter state")
    print(json.dumps({"catalog": str(CATALOG), "models": len(ids), "errors": errors}, indent=2))
    return 1 if errors else 0


def hash_tree(root: Path, output: Path) -> int:
    root = root.resolve()
    output = output.resolve()
    if not root.is_dir():
        raise SystemExit(f"not a directory: {root}")
    if output == root or root in output.parents:
        raise SystemExit("manifest output must be outside the model directory")
    if output.exists():
        raise SystemExit(f"refusing to overwrite existing manifest: {output}")
    entries = []
    for path in files_under(root):
        entries.append({
            "path": path.relative_to(root).as_posix(),
            "size_bytes": path.stat().st_size,
            "sha256": sha256_file(path),
        })
    manifest = {
        "schema_version": "1.0.0",
        "root_name": root.name,
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "file_count": len(entries),
        "total_bytes": sum(x["size_bytes"] for x in entries),
        "files": entries,
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"hashed {len(entries)} files -> {output}")
    return 0


def _safe_manifest_path(raw: str) -> str | None:
    if not isinstance(raw, str) or not raw or "\\" in raw:
        return None
    path = PurePosixPath(raw)
    if path.is_absolute() or any(part in ("", ".", "..") for part in path.parts):
        return None
    return path.as_posix()


def verify_bundle(root: Path) -> int:
    root = root.resolve()
    manifest_dir = root / "manifests"
    manifests = sorted(manifest_dir.glob("*.sha256.json")) if manifest_dir.is_dir() else []
    if not manifests:
        print(f"no *.sha256.json manifests found under {manifest_dir}", file=sys.stderr)
        return 2
    failures = []
    for manifest_path in manifests:
        try:
            data = json.loads(manifest_path.read_text(encoding="utf-8"))
            root_name = data.get("root_name")
            if not isinstance(root_name, str) or not _SAFE_ROOT.fullmatch(root_name) or root_name in (".", ".."):
                raise ValueError("invalid root_name")
            base = (root / "models" / root_name).resolve()
            if root not in base.parents:
                raise ValueError("model root escapes bundle directory")
            if not base.is_dir():
                failures.append(f"missing model directory: {base}")
                continue
            listed = {}
            for item in data.get("files", []):
                rel = _safe_manifest_path(item.get("path"))
                size = item.get("size_bytes")
                digest = item.get("sha256")
                if rel is None or not isinstance(size, int) or size < 0 or not isinstance(digest, str) or not _SHA256.fullmatch(digest):
                    raise ValueError(f"invalid manifest entry: {item!r}")
                if rel in listed:
                    raise ValueError(f"duplicate manifest path: {rel}")
                listed[rel] = (size, digest)
            if data.get("file_count") != len(listed):
                failures.append(f"file_count mismatch: {manifest_path}")
            if data.get("total_bytes") != sum(size for size, _ in listed.values()):
                failures.append(f"total_bytes mismatch: {manifest_path}")
            actual = {}
            for path in files_under(base):
                rel = path.relative_to(base).as_posix()
                actual[rel] = (path.stat().st_size, sha256_file(path))
            for rel, (size, digest) in listed.items():
                if rel not in actual:
                    failures.append(f"missing: {base / rel}")
                elif actual[rel][0] != size:
                    failures.append(f"size mismatch: {base / rel}")
                elif actual[rel][1] != digest:
                    failures.append(f"hash mismatch: {base / rel}")
            for rel in sorted(set(actual) - set(listed)):
                failures.append(f"unlisted file: {base / rel}")
        except (OSError, ValueError, TypeError, KeyError, json.JSONDecodeError) as exc:
            failures.append(f"invalid manifest {manifest_path}: {exc}")
    print(json.dumps({"manifests": len(manifests), "failures": failures, "verified": not failures}, indent=2))
    return 1 if failures else 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("validate-catalog")
    h = sub.add_parser("hash-tree")
    h.add_argument("directory", type=Path)
    h.add_argument("--output", required=True, type=Path)
    v = sub.add_parser("verify-bundle")
    v.add_argument("--root", required=True, type=Path)
    args = parser.parse_args()
    if args.command == "validate-catalog":
        return validate_catalog()
    if args.command == "hash-tree":
        return hash_tree(args.directory, args.output)
    return verify_bundle(args.root)


if __name__ == "__main__":
    raise SystemExit(main())
