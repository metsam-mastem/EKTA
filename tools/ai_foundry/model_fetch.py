#!/usr/bin/env python3
"""Governed Hugging Face model acquisition and SHA-256 bundle verification.

The tool never downloads from the model catalog automatically. Acquisition
requires an explicit lock entry, immutable commit, completed license review,
and an explicit approval flag. Large weights stay outside public Git.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath
from typing import Any
from urllib.parse import urlsplit

CATALOG = Path(__file__).resolve().parents[2] / "docs" / "AI_FOUNDRY" / "MODEL_CATALOG.json"
_SHA256 = re.compile(r"^[0-9a-f]{64}$")
_COMMIT = re.compile(r"^[0-9a-f]{40}$")
_SAFE_ROOT = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,99}$")
_REPOSITORY_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*/[A-Za-z0-9][A-Za-z0-9._-]*$")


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
    if not isinstance(data, dict) or not isinstance(data.get("models"), list):
        raise ValueError("model catalog must contain a models list")
    errors = []
    ids = set()
    for item in data["models"]:
        if not isinstance(item, dict):
            errors.append(f"invalid model entry: {item!r}")
            continue
        mid = item.get("model_id")
        if not isinstance(mid, str) or not mid or mid in ids:
            errors.append(f"missing or duplicate model_id: {mid!r}")
        else:
            ids.add(mid)
        if not isinstance(item.get("upstream"), str) or not item["upstream"].startswith("https://"):
            errors.append(f"{mid}: missing HTTPS upstream")
        if item.get("state") != "research_candidate":
            errors.append(f"{mid}: unexpected starter state")
    print(json.dumps({"catalog": str(CATALOG), "models": len(ids), "errors": errors}, indent=2))
    return 1 if errors else 0


def hash_tree(root: Path, output: Path) -> int:
    requested_root = Path(root)
    requested_output = Path(output)
    if requested_root.is_symlink():
        raise ValueError(f"model directory cannot be a symlink: {requested_root}")
    if requested_output.is_symlink():
        raise ValueError(f"manifest output cannot be a symlink: {requested_output}")
    for parent in requested_output.parents:
        if parent.is_symlink():
            raise ValueError(f"manifest output parent cannot be a symlink: {parent}")
    root = requested_root.resolve()
    output = requested_output.resolve()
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
    if not entries:
        raise ValueError(f"model directory contains no files: {root}")
    manifest = {
        "schema_version": "1.0.0",
        "root_name": root.name,
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "file_count": len(entries),
        "total_bytes": sum(x["size_bytes"] for x in entries),
        "files": entries,
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("x", encoding="utf-8") as stream:
        json.dump(manifest, stream, indent=2)
        stream.write("\n")
    print(f"hashed {len(entries)} files -> {output}")
    return 0


def _safe_manifest_path(raw: Any) -> str | None:
    if not isinstance(raw, str) or not raw or "\\" in raw or ":" in raw:
        return None
    parts = raw.split("/")
    if any(part in ("", ".", "..") for part in parts):
        return None
    path = PurePosixPath(raw)
    if path.is_absolute():
        return None
    return path.as_posix()


def verify_bundle(root: Path) -> int:
    requested_root = Path(root)
    if requested_root.is_symlink():
        print(f"bundle root cannot be a symlink: {requested_root}", file=sys.stderr)
        return 2
    root = requested_root.resolve()
    manifest_dir = root / "manifests"
    if manifest_dir.is_symlink() or not manifest_dir.is_dir():
        print(f"manifest directory missing or symlinked: {manifest_dir}", file=sys.stderr)
        return 2
    manifests = sorted(manifest_dir.glob("*.sha256.json"))
    if not manifests:
        print(f"no *.sha256.json manifests found under {manifest_dir}", file=sys.stderr)
        return 2
    failures = []
    for manifest_path in manifests:
        try:
            if manifest_path.is_symlink() or not manifest_path.is_file():
                raise ValueError("manifest must be a regular file")
            data = json.loads(manifest_path.read_text(encoding="utf-8"))
            if not isinstance(data, dict) or data.get("schema_version") != "1.0.0":
                raise ValueError("invalid manifest object or schema_version")
            root_name = data.get("root_name")
            if not isinstance(root_name, str) or not _SAFE_ROOT.fullmatch(root_name) or root_name in (".", ".."):
                raise ValueError("invalid root_name")
            model_parent = root / "models"
            if model_parent.is_symlink():
                raise ValueError("models directory cannot be a symlink")
            base_candidate = model_parent / root_name
            if base_candidate.is_symlink():
                raise ValueError("model directory cannot be a symlink")
            base = base_candidate.resolve()
            if model_parent.resolve() not in base.parents:
                raise ValueError("model root escapes bundle directory")
            if not base.is_dir():
                failures.append(f"missing model directory: {base}")
                continue
            listed = {}
            file_entries = data.get("files")
            if not isinstance(file_entries, list) or not file_entries:
                raise ValueError("manifest files must be a non-empty list")
            for item in file_entries:
                if not isinstance(item, dict):
                    raise ValueError(f"invalid manifest entry: {item!r}")
                rel = _safe_manifest_path(item.get("path"))
                size = item.get("size_bytes")
                digest = item.get("sha256")
                if rel is None or isinstance(size, bool) or not isinstance(size, int) or size < 0 or not isinstance(digest, str) or not _SHA256.fullmatch(digest):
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

            provenance = data.get("provenance")
            if provenance is not None:
                if not isinstance(provenance, dict):
                    raise ValueError("provenance must be an object")
                if not isinstance(provenance.get("repository_id"), str) or not _REPOSITORY_ID.fullmatch(provenance["repository_id"]):
                    raise ValueError("invalid provenance repository_id")
                if not isinstance(provenance.get("revision"), str) or not _COMMIT.fullmatch(provenance["revision"]):
                    raise ValueError("invalid provenance revision")
                if not isinstance(provenance.get("model_id"), str) or not _SAFE_ROOT.fullmatch(provenance["model_id"]):
                    raise ValueError("invalid provenance model_id")
                if provenance.get("local_directory") != f"models/{root_name}":
                    raise ValueError("provenance local_directory does not match model root")
                if not isinstance(provenance.get("license"), str) or not provenance["license"].strip():
                    raise ValueError("provenance license is missing")
                if not isinstance(provenance.get("license_review_note"), str) or not provenance["license_review_note"].strip():
                    raise ValueError("provenance license review note is missing")
                if provenance.get("license_reviewed") is not True or provenance.get("acquisition_approved") is not True:
                    raise ValueError("provenance lacks explicit license review or acquisition approval")
        except (OSError, ValueError, TypeError, KeyError, json.JSONDecodeError) as exc:
            failures.append(f"invalid manifest {manifest_path}: {exc}")
    print(json.dumps({"manifests": len(manifests), "failures": failures, "verified": not failures}, indent=2))
    return 1 if failures else 0


def _load_approved_model(lock_path: Path, model_id: str) -> dict[str, Any]:
    if not isinstance(model_id, str) or not _SAFE_ROOT.fullmatch(model_id):
        raise ValueError("model_id must be a safe identifier")
    requested = Path(lock_path)
    if requested.is_symlink() or not requested.is_file():
        raise ValueError(f"model lock must be a regular file: {requested}")
    lock = json.loads(requested.read_text(encoding="utf-8"))
    if not isinstance(lock, dict) or lock.get("schema_version") != "1.0.0" or not isinstance(lock.get("models"), list):
        raise ValueError("invalid model lock schema")
    matches = [item for item in lock["models"] if isinstance(item, dict) and item.get("model_id") == model_id]
    if len(matches) != 1:
        raise ValueError(f"expected exactly one model lock entry for {model_id!r}")
    item = matches[0]
    catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
    catalog_matches = [entry for entry in catalog.get("models", []) if isinstance(entry, dict) and entry.get("model_id") == model_id]
    if len(catalog_matches) != 1:
        raise ValueError(f"model_id {model_id!r} must exist exactly once in MODEL_CATALOG.json")
    catalog_upstream = catalog_matches[0].get("upstream", "")
    upstream_parts = urlsplit(catalog_upstream) if isinstance(catalog_upstream, str) else None
    if not upstream_parts or upstream_parts.scheme != "https" or upstream_parts.hostname != "huggingface.co":
        raise ValueError("catalog upstream must be an HTTPS Hugging Face model URL")
    upstream_path = upstream_parts.path.strip("/")
    repository_id = item.get("repository_id")
    revision = item.get("revision")
    local_directory = item.get("local_directory")
    license_name = item.get("license")
    if not isinstance(repository_id, str) or not _REPOSITORY_ID.fullmatch(repository_id):
        raise ValueError("repository_id must be an exact Hugging Face OWNER/MODEL identifier")
    if not upstream_path or not (repository_id == upstream_path or repository_id.startswith(upstream_path + "/")):
        raise ValueError("repository_id must match or refine the catalog's upstream model source")
    if not isinstance(revision, str) or not _COMMIT.fullmatch(revision):
        raise ValueError("revision must be an immutable 40-character lowercase Git commit SHA")
    if not isinstance(local_directory, str) or "\\" in local_directory:
        raise ValueError("local_directory must be a safe relative models/<model_id> path")
    parts = PurePosixPath(local_directory).parts
    if len(parts) != 2 or parts[0] != "models" or parts[1] != model_id or any(x in (".", "..") for x in parts):
        raise ValueError("local_directory must be exactly models/<model_id>")
    if not isinstance(license_name, str) or not license_name.strip() or license_name == "REVIEW_REQUIRED":
        raise ValueError("a reviewed, model-specific license identifier is required")
    if item.get("license_reviewed") is not True:
        raise ValueError("license_reviewed must be true after manual model-card/license review")
    if item.get("approved_for_acquisition") is not True:
        raise ValueError("approved_for_acquisition must be true for explicit acquisition")
    if not isinstance(item.get("license_review_note"), str) or not item["license_review_note"].strip():
        raise ValueError("license_review_note must record the human review basis")
    return item


def acquire_model(lock_path: Path, model_id: str, bundle_root: Path, hf_executable: str = "hf") -> Path:
    item = _load_approved_model(lock_path, model_id)
    executable = shutil.which(hf_executable)
    if not executable:
        raise FileNotFoundError(f"Hugging Face CLI executable not found: {hf_executable}")
    requested_root = Path(bundle_root)
    if requested_root.is_symlink():
        raise ValueError("bundle root cannot be a symlink")
    root = requested_root.resolve()
    models_dir = root / "models"
    manifests_dir = root / "manifests"
    if models_dir.is_symlink() or manifests_dir.is_symlink():
        raise ValueError("models and manifests directories cannot be symlinks")
    if models_dir.exists() and not models_dir.is_dir():
        raise ValueError("models path is not a directory")
    if manifests_dir.exists() and not manifests_dir.is_dir():
        raise ValueError("manifests path is not a directory")
    target = root / item["local_directory"]
    if target.exists() or target.is_symlink():
        raise FileExistsError(f"refusing to overwrite model directory: {target}")
    manifest_path = root / "manifests" / f"{model_id}.sha256.json"
    if manifest_path.exists() or manifest_path.is_symlink():
        raise FileExistsError(f"refusing to overwrite model manifest: {manifest_path}")
    target.parent.mkdir(parents=True, exist_ok=True)
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    try:
        command = [
            executable, "download", item["repository_id"],
            "--revision", item["revision"],
            "--local-dir", str(target),
        ]
        # Credentials stay in the user's Hugging Face CLI auth store; never pass tokens as arguments.
        subprocess.run(command, check=True)
        if not target.is_dir() or not any(target.iterdir()):
            raise RuntimeError("Hugging Face CLI returned without producing model files")
        hash_tree(target, manifest_path)
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        manifest["provenance"] = {
            "model_id": model_id,
            "repository_id": item["repository_id"],
            "revision": item["revision"],
            "license": item["license"],
            "license_reviewed": True,
            "license_review_note": item["license_review_note"],
            "acquisition_approved": True,
            "acquired_utc": datetime.now(timezone.utc).isoformat(),
            "local_directory": item["local_directory"],
            "source_tool": "huggingface_hub_hf_cli",
        }
        manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        return manifest_path
    except Exception:
        if target.is_symlink():
            target.unlink()
        elif target.is_dir():
            shutil.rmtree(target)
        elif target.exists():
            target.unlink()
        if manifest_path.is_symlink():
            manifest_path.unlink()
        elif manifest_path.exists():
            manifest_path.unlink()
        raise


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("validate-catalog")
    h = sub.add_parser("hash-tree")
    h.add_argument("directory", type=Path)
    h.add_argument("--output", required=True, type=Path)
    v = sub.add_parser("verify-bundle")
    v.add_argument("--root", required=True, type=Path)
    a = sub.add_parser("acquire-model")
    a.add_argument("--lock", required=True, type=Path)
    a.add_argument("--model-id", required=True)
    a.add_argument("--bundle-root", type=Path, default=Path("offline-bundle"))
    a.add_argument("--hf-executable", default="hf")
    args = parser.parse_args()
    try:
        if args.command == "validate-catalog":
            return validate_catalog()
        if args.command == "hash-tree":
            return hash_tree(args.directory, args.output)
        if args.command == "verify-bundle":
            return verify_bundle(args.root)
        manifest = acquire_model(args.lock, args.model_id, args.bundle_root, args.hf_executable)
        print(f"Acquired and hashed {args.model_id}: {manifest}")
        return 0
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as exc:
        print(f"ai-foundry model tool: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
