#!/usr/bin/env python3
"""Create and verify SHA-256 manifests for locally acquired model bundles."""
from __future__ import annotations
import argparse, hashlib, json, os, sys
from datetime import datetime, timezone
from pathlib import Path

CATALOG = Path(__file__).resolve().parents[2] / "docs" / "AI_FOUNDRY" / "MODEL_CATALOG.json"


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
    if not root.is_dir():
        raise SystemExit(f"not a directory: {root}")
    entries = []
    for path in files_under(root):
        entries.append({"path": path.relative_to(root).as_posix(), "size_bytes": path.stat().st_size, "sha256": sha256_file(path)})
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


def verify_bundle(root: Path) -> int:
    manifest_dir = root / "manifests"
    manifests = sorted(manifest_dir.glob("*.sha256.json")) if manifest_dir.exists() else []
    if not manifests:
        print(f"no *.sha256.json manifests found under {manifest_dir}", file=sys.stderr)
        return 2
    failures = []
    for manifest_path in manifests:
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
        base = root / "models" / data["root_name"]
        for item in data["files"]:
            candidate = base / item["path"]
            if not candidate.is_file():
                failures.append(f"missing: {candidate}")
            elif candidate.stat().st_size != item["size_bytes"]:
                failures.append(f"size mismatch: {candidate}")
            elif sha256_file(candidate) != item["sha256"]:
                failures.append(f"hash mismatch: {candidate}")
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
