#!/usr/bin/env python3
"""Verify acquired Polyglot payloads and import them into EKTA Offline Vault.

Archives are imported as opaque files. This utility never extracts or executes
third-party content. Existing vault records are immutable and never overwritten.
"""
from __future__ import annotations
import argparse, hashlib, json, re, sys
from pathlib import Path, PurePosixPath
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[3]
VAULT_TOOLS = REPO_ROOT / "tools"
if not (VAULT_TOOLS / "offline_vault.py").is_file():
    VAULT_TOOLS = Path(__file__).resolve().parent
if str(VAULT_TOOLS) not in sys.path:
    sys.path.insert(0, str(VAULT_TOOLS))
import offline_vault  # noqa: E402

SHA_RE = re.compile(r"^[0-9a-f]{64}$")


class ImportErrorSafe(RuntimeError):
    pass


def load_json(path: Path) -> dict[str, Any]:
    if path.is_symlink() or not path.is_file():
        raise ImportErrorSafe(f"Expected a regular manifest file: {path}")
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ImportErrorSafe(f"Invalid manifest {path}: {exc}") from exc
    if not isinstance(data, dict):
        raise ImportErrorSafe(f"Manifest root must be an object: {path}")
    return data


def safe_payload(root: Path, relative: str) -> Path:
    if not isinstance(relative, str) or "\\" in relative or ":" in relative:
        raise ImportErrorSafe(f"Unsafe manifest-relative path: {relative!r}")
    rel = PurePosixPath(relative)
    if rel.is_absolute() or not rel.parts or any(part in {"", ".", ".."} for part in rel.parts):
        raise ImportErrorSafe(f"Unsafe manifest-relative path: {relative!r}")
    if any(part.exists() and part.is_symlink() for part in (root, *root.parents)) or not root.is_dir():
        raise ImportErrorSafe(f"Payload root must be a regular directory without symlink components: {root}")
    current = root
    for part in rel.parts:
        current = current / part
        if current.is_symlink():
            raise ImportErrorSafe(f"Symlink in payload path: {current}")
    resolved_root, resolved_file = root.resolve(), current.resolve()
    if not resolved_file.is_relative_to(resolved_root) or not resolved_file.is_file():
        raise ImportErrorSafe(f"Payload path escapes root or is not a regular file: {relative}")
    return resolved_file


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def import_one(vault: Path, payload: Path, *, kind: str, provider: str, source_ref: str,
               revision: str, license_id: str) -> dict[str, Any]:
    return offline_vault.import_artifact(vault, payload, kind=kind, provider=provider,
        source_ref=source_ref, revision=revision, license_id=license_id)


def import_docs(vault: Path, docs_root: Path, provider: str) -> list[dict[str, Any]]:
    manifest = load_json(docs_root / "acquisition-manifest.json")
    if manifest.get("schema_version") != "1.0.0" or manifest.get("profile") != "docs":
        raise ImportErrorSafe("Unsupported documentation acquisition manifest")
    results = []
    for item in manifest.get("results", []):
        if item.get("status") not in {"DOWNLOADED", "ALREADY_PRESENT"}:
            raise ImportErrorSafe(f"Documentation artifact is not acquired: {item.get('id')}")
        digest = item.get("sha256")
        if not isinstance(digest, str) or not SHA_RE.fullmatch(digest):
            raise ImportErrorSafe(f"Invalid SHA-256 for documentation artifact: {item.get('id')}")
        payload = safe_payload(docs_root, f"artifacts/{item['id']}.bin")
        if payload.stat().st_size != item.get("size_bytes") or sha256_file(payload) != digest:
            raise ImportErrorSafe(f"Documentation payload hash/size mismatch: {item.get('id')}")
        record = import_one(vault, payload, kind="documentation", provider=provider,
            source_ref=item["url"], revision=manifest.get("created_utc", "snapshot"),
            license_id=item.get("license", "DOCUMENTATION_TERMS"))
        results.append({"id": item["id"], "artifact_id": record["artifact_id"], "bytes": record["total_bytes"]})
    return results


def import_sources(vault: Path, sources_root: Path, provider: str) -> list[dict[str, Any]]:
    manifest = load_json(sources_root / "manifest.json")
    if manifest.get("schema_version") != "1.0.0":
        raise ImportErrorSafe("Unsupported source acquisition manifest")
    results = []
    for item in manifest.get("results", []):
        status = item.get("status")
        if isinstance(status, str) and status.startswith("SKIPPED"):
            continue
        if status != "DOWNLOADED":
            raise ImportErrorSafe(f"Source repository is not acquired: {item.get('id')} ({status})")
        digest = item.get("sha256")
        if not isinstance(digest, str) or not SHA_RE.fullmatch(digest):
            raise ImportErrorSafe(f"Invalid SHA-256 for source archive: {item.get('id')}")
        payload = safe_payload(sources_root, item["archive"])
        if payload.stat().st_size != item.get("bytes") or sha256_file(payload) != digest:
            raise ImportErrorSafe(f"Source archive hash/size mismatch: {item.get('id')}")
        record = import_one(vault, payload, kind="source-archive", provider=provider,
            source_ref=item["html_url"], revision=item["commit"],
            license_id=item.get("license_spdx") or "UNKNOWN")
        results.append({"id": item["id"], "artifact_id": record["artifact_id"],
            "bytes": record["total_bytes"], "license_review": item.get("license_review", "REQUIRED")})
    return results


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vault", type=Path, required=True)
    parser.add_argument("--docs-root", type=Path)
    parser.add_argument("--sources-root", type=Path)
    parser.add_argument("--provider", default="github-actions-polyglot")
    args = parser.parse_args(argv)
    if not args.docs_root and not args.sources_root:
        parser.error("at least one of --docs-root or --sources-root is required")
    try:
        errors = offline_vault.verify_vault(args.vault)
        if errors:
            raise ImportErrorSafe("Vault verification failed: " + "; ".join(errors))
        docs = import_docs(args.vault, args.docs_root, args.provider) if args.docs_root else []
        sources = import_sources(args.vault, args.sources_root, args.provider) if args.sources_root else []
        errors = offline_vault.verify_vault(args.vault)
        if errors:
            raise ImportErrorSafe("Post-import vault verification failed: " + "; ".join(errors))
        report = {"schema_version": "1.0.0", "vault": str(args.vault), "status": "PASS",
            "documentation_imported": len(docs), "source_archives_imported": len(sources),
            "artifacts": docs + sources,
            "license_policy": "All imports remain LOCAL_ONLY and REVIEW_REQUIRED in EKTA Offline Vault v1.",
            "archive_policy": "Source archives are stored as opaque bytes; no extraction or execution is performed."}
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 0
    except (ImportErrorSafe, offline_vault.VaultError, OSError, ValueError, KeyError, TypeError) as exc:
        print(f"polyglot-vault-import: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
