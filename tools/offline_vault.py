#!/usr/bin/env python3
"""EKTA Offline Vault v1: immutable local artifact storage, verification and backup."""
from __future__ import annotations
import argparse, hashlib, io, json, os, re, shutil, stat, tarfile, tempfile, uuid
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath, PureWindowsPath
from typing import Any
from urllib.parse import urlsplit

SCHEMA_VERSION = "1.0.0"
VAULT_FILE, RECORDS, OBJECTS, STAGING = "vault.json", "records", "objects", "staging"
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
KIND_RE = re.compile(r"^[a-z][a-z0-9_-]{1,63}$")
BACKUP_MANIFEST = "__EKTA_BACKUP__.json"
DEFAULT_MAX_BYTES, DEFAULT_MAX_FILES = 100 * 1024 * 1024 * 1024, 100_000


class VaultError(RuntimeError):
    pass


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _safe_relative(value: str) -> bool:
    if not isinstance(value, str) or not value or "\\" in value or ":" in value:
        return False
    posix, windows = PurePosixPath(value), PureWindowsPath(value)
    return not posix.is_absolute() and not windows.is_absolute() and posix.as_posix() == value and all(
        part not in {"", ".", ".."} for part in posix.parts
    )


def _source_files(source: Path, *, max_files: int, max_bytes: int) -> list[tuple[Path, str]]:
    requested = Path(source)
    if requested.is_symlink():
        raise VaultError("Source cannot be a symlink")
    if requested.is_file():
        items = [(requested, requested.name)]
    elif requested.is_dir():
        items = []
        for path in requested.rglob("*"):
            if path.is_symlink():
                raise VaultError(f"Symlink is not allowed in source: {path}")
            mode = path.lstat().st_mode
            if stat.S_ISDIR(mode):
                continue
            if not stat.S_ISREG(mode):
                raise VaultError(f"Non-regular source entry is not allowed: {path}")
            items.append((path, path.relative_to(requested).as_posix()))
    else:
        raise FileNotFoundError(f"Source file or directory not found: {requested}")
    if not items:
        raise VaultError("Empty source artifacts are not accepted")
    if len(items) > max_files:
        raise VaultError("Source contains more files than the configured limit")
    total = 0
    for path, relative in items:
        if not _safe_relative(relative):
            raise VaultError(f"Unsafe source-relative path: {relative!r}")
        total += path.stat().st_size
        if total > max_bytes:
            raise VaultError("Source exceeds the configured total byte limit")
    return sorted(items, key=lambda item: item[1])


def _tree_manifest(root: Path, *, max_files: int = DEFAULT_MAX_FILES,
                   max_bytes: int = DEFAULT_MAX_BYTES) -> dict[str, Any]:
    if root.is_symlink() or not root.is_dir():
        raise VaultError(f"Object payload must be a regular directory: {root}")
    entries, total = [], 0
    for path in sorted(root.rglob("*")):
        if path.is_symlink():
            raise VaultError(f"Symlink is not allowed in an object: {path}")
        mode = path.lstat().st_mode
        if stat.S_ISDIR(mode):
            continue
        if not stat.S_ISREG(mode):
            raise VaultError(f"Non-regular object entry is not allowed: {path}")
        relative = path.relative_to(root).as_posix()
        if not _safe_relative(relative):
            raise VaultError(f"Unsafe object-relative path: {relative!r}")
        size = path.stat().st_size
        total += size
        if total > max_bytes:
            raise VaultError("Object exceeds the configured total byte limit")
        entries.append({"path": relative, "size": size, "sha256": _sha256_file(path)})
        if len(entries) > max_files:
            raise VaultError("Object contains more files than the configured limit")
    canonical = json.dumps(entries, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return {"files": entries, "total_bytes": total, "tree_hash": hashlib.sha256(canonical).hexdigest()}


def _artifact_id(kind: str, source: dict[str, str], object_hash: str, license_id: str) -> str:
    descriptor = {"kind": kind, "source": source, "object_hash": object_hash, "license_identifier": license_id}
    canonical = json.dumps(descriptor, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return "sha256:" + hashlib.sha256(canonical).hexdigest()


def _write_json_exclusive(path: Path, data: dict[str, Any]) -> None:
    encoded = (json.dumps(data, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode("utf-8")
    fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    with os.fdopen(fd, "wb") as stream:
        stream.write(encoded)
        stream.flush()
        os.fsync(stream.fileno())


def _load_json(path: Path) -> dict[str, Any]:
    if path.is_symlink() or not path.is_file():
        raise VaultError(f"Expected a regular JSON file: {path}")
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise VaultError(f"Invalid JSON file {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise VaultError(f"JSON root must be an object: {path}")
    return value


def init_vault(root: Path) -> dict[str, Any]:
    root = Path(root)
    if any(parent.exists() and parent.is_symlink() for parent in (root, *root.parents)):
        raise VaultError("Vault path must not contain symlink components")
    if root.exists() and any(root.iterdir()):
        raise FileExistsError(f"Vault root must be empty: {root}")
    root.mkdir(parents=True, exist_ok=True)
    for name in (RECORDS, OBJECTS, STAGING):
        (root / name).mkdir(exist_ok=True)
    manifest = {
        "schema_version": SCHEMA_VERSION, "format": "EKTA_OFFLINE_VAULT",
        "vault_id": str(uuid.uuid4()), "created_utc": _utc_now(),
        "storage": "content-addressed-tree-sha256",
    }
    _write_json_exclusive(root / VAULT_FILE, manifest)
    return manifest


def _require_vault(root: Path) -> dict[str, Any]:
    root = Path(root)
    if root.is_symlink() or not root.is_dir():
        raise VaultError(f"Vault root is not a regular directory: {root}")
    manifest = _load_json(root / VAULT_FILE)
    if manifest.get("schema_version") != SCHEMA_VERSION or manifest.get("format") != "EKTA_OFFLINE_VAULT":
        raise VaultError("Unsupported or invalid vault manifest")
    if not isinstance(manifest.get("vault_id"), str) or not manifest["vault_id"]:
        raise VaultError("Vault manifest has no vault_id")
    for name in (RECORDS, OBJECTS, STAGING):
        path = root / name
        if path.is_symlink() or not path.is_dir():
            raise VaultError(f"Vault component is missing or unsafe: {name}")
    return manifest


def import_artifact(vault: Path, source_path: Path, *, kind: str, provider: str, source_ref: str,
                    revision: str = "unversioned", license_id: str = "UNKNOWN",
                    max_bytes: int = DEFAULT_MAX_BYTES, max_files: int = DEFAULT_MAX_FILES) -> dict[str, Any]:
    root = Path(vault)
    _require_vault(root)
    if not isinstance(kind, str) or KIND_RE.fullmatch(kind) is None:
        raise ValueError("kind must be a lowercase identifier")
    for name, value in (("provider", provider), ("source_ref", source_ref), ("revision", revision), ("license_id", license_id)):
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{name} must be a non-empty string")
    parsed_ref = urlsplit(source_ref)
    if parsed_ref.query or parsed_ref.fragment or parsed_ref.username or parsed_ref.password:
        raise ValueError("source_ref must not contain credentials, query strings or fragments")
    source = {"provider": provider.strip(), "locator": source_ref.strip(), "revision": revision.strip()}
    files_before = _source_files(Path(source_path), max_files=max_files, max_bytes=max_bytes)
    initial = [{"path": rel, "size": path.stat().st_size, "sha256": _sha256_file(path)} for path, rel in files_before]
    canonical = json.dumps(initial, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    object_hash = hashlib.sha256(canonical).hexdigest()
    artifact_id = _artifact_id(kind, source, object_hash, license_id.strip())
    record_path = root / RECORDS / (artifact_id[7:] + ".json")
    stage_dir = root / STAGING / str(uuid.uuid4())
    stage_dir.mkdir()
    payload = stage_dir / "payload"
    payload.mkdir()
    object_path = root / OBJECTS / object_hash
    object_created = False
    try:
        expected_sizes = {item["path"]: item["size"] for item in initial}
        for original, relative in files_before:
            destination = payload.joinpath(*PurePosixPath(relative).parts)
            destination.parent.mkdir(parents=True, exist_ok=True)
            copied_bytes = 0
            with original.open("rb") as src, destination.open("xb") as dst:
                while True:
                    chunk = src.read(1024 * 1024)
                    if not chunk:
                        break
                    copied_bytes += len(chunk)
                    if copied_bytes > expected_sizes[relative] or copied_bytes > max_bytes:
                        raise VaultError(f"Source grew beyond its recorded size during import: {relative}")
                    dst.write(chunk)
                if copied_bytes != expected_sizes[relative]:
                    raise VaultError(f"Source size changed during import: {relative}")
                dst.flush()
                os.fsync(dst.fileno())
        copied = _tree_manifest(payload, max_files=max_files, max_bytes=max_bytes)
        if copied["files"] != initial or copied["tree_hash"] != object_hash:
            raise VaultError("Source changed during import or copied bytes failed verification")
        if object_path.exists() or object_path.is_symlink():
            if object_path.is_symlink():
                raise VaultError("Existing content-addressed object is a symlink")
            existing = _tree_manifest(object_path, max_files=max_files, max_bytes=max_bytes)
            if existing["tree_hash"] != object_hash or existing["files"] != initial:
                raise VaultError("Existing object at this content hash failed verification")
            shutil.rmtree(payload)
        else:
            os.rename(payload, object_path)
            object_created = True
        record = {
            "schema_version": SCHEMA_VERSION, "artifact_id": artifact_id, "kind": kind,
            "object_hash": object_hash, "files": initial, "total_bytes": copied["total_bytes"],
            "source": source,
            "license": {"identifier": license_id.strip(), "review_status": "REVIEW_REQUIRED",
                        "distribution": "LOCAL_ONLY", "review_note": ""},
            "lifecycle": "VERIFIED_LOCAL_ONLY", "created_utc": _utc_now(),
        }
        if record_path.exists() or record_path.is_symlink():
            existing_record = _load_json(record_path)
            stable = ("artifact_id", "kind", "object_hash", "files", "total_bytes", "source", "license", "lifecycle")
            if all(existing_record.get(field) == record.get(field) for field in stable):
                return existing_record
            raise FileExistsError(f"Refusing to overwrite artifact record: {record_path}")
        _write_json_exclusive(record_path, record)
        return record
    except Exception:
        if object_created and object_path.exists() and not object_path.is_symlink():
            shutil.rmtree(object_path, ignore_errors=True)
        raise
    finally:
        shutil.rmtree(stage_dir, ignore_errors=True)


def verify_vault(vault: Path, artifact_id: str | None = None) -> list[str]:
    root = Path(vault)
    try:
        _require_vault(root)
    except (OSError, ValueError, VaultError) as exc:
        return [str(exc)]
    errors: list[str] = []
    allowed_root = {VAULT_FILE, RECORDS, OBJECTS, STAGING}
    for entry in root.iterdir():
        if entry.name not in allowed_root:
            errors.append(f"Unexpected vault root entry: {entry.name}")
    record_entries = list((root / RECORDS).iterdir())
    for entry in record_entries:
        if entry.is_symlink() or not entry.is_file() or entry.suffix != ".json":
            errors.append(f"Unsafe or unindexed record entry: {entry.name}")
    record_files = sorted(entry for entry in record_entries if entry.is_file() and entry.suffix == ".json" and not entry.is_symlink())
    if artifact_id:
        if not artifact_id.startswith("sha256:") or SHA256_RE.fullmatch(artifact_id[7:]) is None:
            return ["Invalid artifact_id"]
        record_files = [root / RECORDS / (artifact_id[7:] + ".json")]
    referenced: set[str] = set()
    for path in record_files:
        try:
            record = _load_json(path)
            required = {"schema_version", "artifact_id", "kind", "object_hash", "files", "total_bytes", "source", "license", "lifecycle", "created_utc"}
            if set(record) != required or record["schema_version"] != SCHEMA_VERSION:
                raise VaultError("Artifact record schema mismatch")
            if record["lifecycle"] != "VERIFIED_LOCAL_ONLY":
                raise VaultError("Invalid or promoted artifact lifecycle state")
            if type(record["total_bytes"]) is not int or record["total_bytes"] < 0:
                raise VaultError("Invalid artifact total byte count")
            if not isinstance(record["files"], list) or not isinstance(record["created_utc"], str):
                raise VaultError("Invalid artifact file inventory or timestamp")
            if not isinstance(record["kind"], str) or KIND_RE.fullmatch(record["kind"]) is None:
                raise VaultError("Invalid artifact kind")
            source = record["source"]
            if not isinstance(source, dict) or set(source) != {"provider", "locator", "revision"}:
                raise VaultError("Invalid source provenance object")
            if not all(isinstance(source.get(k), str) and source[k] for k in ("provider", "locator", "revision")):
                raise VaultError("Incomplete source provenance")
            object_hash = record["object_hash"]
            if not isinstance(object_hash, str) or SHA256_RE.fullmatch(object_hash) is None:
                raise VaultError("Invalid object hash")
            lic = record["license"]
            if not isinstance(lic, dict) or set(lic) != {"identifier", "review_status", "distribution", "review_note"}:
                raise VaultError("Invalid license record")
            if not isinstance(lic.get("identifier"), str) or not lic["identifier"]:
                raise VaultError("Invalid license identifier")
            if lic.get("review_status") != "REVIEW_REQUIRED" or lic.get("distribution") != "LOCAL_ONLY" or lic.get("review_note") != "":
                raise VaultError("Vault v1 license state is immutable and local-only")
            expected_id = _artifact_id(record["kind"], source, object_hash, lic["identifier"])
            if record["artifact_id"] != expected_id or path.name != expected_id[7:] + ".json":
                raise VaultError("Artifact identity does not match provenance, license identifier and object hash")
            actual = _tree_manifest(root / OBJECTS / object_hash)
            if actual["tree_hash"] != object_hash or actual["files"] != record["files"]:
                raise VaultError("Object tree does not match its immutable record")
            if actual["total_bytes"] != record["total_bytes"]:
                raise VaultError("Object byte total does not match its record")
            referenced.add(object_hash)
        except (OSError, ValueError, KeyError, TypeError, VaultError) as exc:
            errors.append(f"{path.name}: {exc}")
    for pending in (root / STAGING).iterdir():
        errors.append(f"Incomplete staging item: {pending.name}")
    if not artifact_id:
        for object_path in (root / OBJECTS).iterdir():
            if object_path.is_symlink() or not object_path.is_dir():
                errors.append(f"Unsafe object store entry: {object_path.name}")
            elif object_path.name not in referenced:
                errors.append(f"Unreferenced object: {object_path.name}")
    return errors


def list_artifacts(vault: Path) -> list[dict[str, Any]]:
    root = Path(vault)
    _require_vault(root)
    return [_load_json(path) for path in sorted((root / RECORDS).glob("*.json"))]


def _all_vault_files(root: Path) -> list[tuple[Path, str]]:
    result = []
    for path in sorted(root.rglob("*")):
        if path.is_symlink():
            raise VaultError(f"Symlink in vault cannot be backed up: {path}")
        if path.is_dir():
            continue
        if not path.is_file():
            raise VaultError(f"Non-regular vault entry cannot be backed up: {path}")
        result.append((path, path.relative_to(root).as_posix()))
    return result


def _exclusive_copy(source: Path, destination: Path) -> None:
    try:
        os.link(source, destination)
        return
    except FileExistsError:
        raise
    except OSError:
        fd = os.open(destination, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
        try:
            with source.open("rb") as src, os.fdopen(fd, "wb") as dst:
                shutil.copyfileobj(src, dst, 1024 * 1024)
                dst.flush()
                os.fsync(dst.fileno())
        except Exception:
            destination.unlink(missing_ok=True)
            raise


def backup_vault(vault: Path, output: Path, *, max_bytes: int = DEFAULT_MAX_BYTES) -> dict[str, Any]:
    original_root = Path(vault)
    if original_root.is_symlink():
        raise VaultError("Vault root cannot be a symlink")
    root = original_root.resolve()
    errors = verify_vault(root)
    if errors:
        raise VaultError("Vault verification failed: " + "; ".join(errors))
    destination = Path(output)
    if destination.is_symlink() or destination.exists():
        raise FileExistsError(f"Backup output already exists or is a symlink: {destination}")
    destination.parent.mkdir(parents=True, exist_ok=True)
    if destination.resolve().is_relative_to(root):
        raise VaultError("Backup archive must be outside the vault")
    files = _all_vault_files(root)
    entries, total = [], 0
    for path, relative in files:
        size = path.stat().st_size
        total += size
        if total > max_bytes:
            raise VaultError("Vault exceeds backup byte limit")
        entries.append({"path": relative, "size": size, "sha256": _sha256_file(path)})
    manifest = {"schema_version": SCHEMA_VERSION, "vault_id": _require_vault(root)["vault_id"],
                "files": entries, "total_bytes": total}
    fd, temp_name = tempfile.mkstemp(prefix=".ekta-vault-backup-", dir=destination.parent)
    os.close(fd)
    temp_path = Path(temp_name)
    try:
        with tarfile.open(temp_path, mode="w") as archive:
            encoded = (json.dumps(manifest, sort_keys=True, indent=2) + "\n").encode("utf-8")
            info = tarfile.TarInfo(BACKUP_MANIFEST)
            info.size, info.mode = len(encoded), 0o600
            archive.addfile(info, io.BytesIO(encoded))
            for path, relative in files:
                info = tarfile.TarInfo(relative)
                info.size, info.mode = path.stat().st_size, 0o600
                with path.open("rb") as stream:
                    archive.addfile(info, stream)
        with temp_path.open("rb") as stream:
            os.fsync(stream.fileno())
        _exclusive_copy(temp_path, destination)
        return {"backup": str(destination), "files": len(entries), "total_bytes": total, "vault_id": manifest["vault_id"]}
    finally:
        temp_path.unlink(missing_ok=True)


def restore_vault(backup: Path, target: Path, *, max_bytes: int = DEFAULT_MAX_BYTES,
                  max_files: int = DEFAULT_MAX_FILES) -> dict[str, Any]:
    archive_path, destination = Path(backup), Path(target)
    if archive_path.is_symlink() or not archive_path.is_file():
        raise VaultError("Backup must be a regular file")
    if destination.is_symlink() or destination.exists():
        raise FileExistsError(f"Restore target must not exist: {destination}")
    destination.parent.mkdir(parents=True, exist_ok=True)
    temp_root = Path(tempfile.mkdtemp(prefix=".ekta-vault-restore-", dir=destination.parent))
    try:
        with tarfile.open(archive_path, mode="r:*") as archive:
            members = archive.getmembers()
            names = [member.name for member in members]
            if len(names) != len(set(names)):
                raise VaultError("Backup contains duplicate archive paths")
            manifest_members = [m for m in members if m.name == BACKUP_MANIFEST]
            if len(manifest_members) != 1 or not manifest_members[0].isfile():
                raise VaultError("Backup manifest is missing or invalid")
            manifest_stream = archive.extractfile(manifest_members[0])
            if manifest_stream is None:
                raise VaultError("Backup manifest cannot be read")
            raw = manifest_stream.read(2 * 1024 * 1024 + 1)
            if len(raw) > 2 * 1024 * 1024:
                raise VaultError("Backup manifest exceeds size limit")
            manifest = json.loads(raw.decode("utf-8"))
            if not isinstance(manifest, dict) or manifest.get("schema_version") != SCHEMA_VERSION:
                raise VaultError("Unsupported backup manifest")
            entries = manifest.get("files")
            if not isinstance(entries, list) or len(entries) > max_files:
                raise VaultError("Backup file inventory is invalid or too large")
            expected, total_expected = {}, 0
            for item in entries:
                if not isinstance(item, dict) or set(item) != {"path", "size", "sha256"}:
                    raise VaultError("Invalid backup file entry")
                relative = item["path"]
                if not _safe_relative(relative) or relative in expected:
                    raise VaultError("Unsafe or duplicate backup file path")
                if type(item["size"]) is not int or item["size"] < 0:
                    raise VaultError("Invalid backup file size")
                if not isinstance(item["sha256"], str) or SHA256_RE.fullmatch(item["sha256"]) is None:
                    raise VaultError("Invalid backup file hash")
                total_expected += item["size"]
                expected[relative] = item
            if total_expected > max_bytes or total_expected != manifest.get("total_bytes"):
                raise VaultError("Backup total byte count is invalid or exceeds limit")
            member_map = {}
            for member in members:
                if member.name == BACKUP_MANIFEST:
                    continue
                if not _safe_relative(member.name) or not member.isfile():
                    raise VaultError(f"Unsafe or non-regular archive member: {member.name}")
                if member.name not in expected:
                    raise VaultError(f"Unlisted archive member: {member.name}")
                member_map[member.name] = member
            if set(member_map) != set(expected):
                raise VaultError("Backup is missing one or more listed files")
            for relative, item in expected.items():
                member = member_map[relative]
                if member.size != item["size"]:
                    raise VaultError(f"Archive size mismatch: {relative}")
                output = temp_root.joinpath(*PurePosixPath(relative).parts)
                output.parent.mkdir(parents=True, exist_ok=True)
                source = archive.extractfile(member)
                if source is None:
                    raise VaultError(f"Cannot read archive member: {relative}")
                digest, count = hashlib.sha256(), 0
                with source, output.open("xb") as destination_stream:
                    while True:
                        chunk = source.read(1024 * 1024)
                        if not chunk:
                            break
                        count += len(chunk)
                        if count > item["size"] or count > max_bytes:
                            raise VaultError(f"Archive member exceeded declared size: {relative}")
                        digest.update(chunk)
                        destination_stream.write(chunk)
                    destination_stream.flush()
                    os.fsync(destination_stream.fileno())
                if count != item["size"] or digest.hexdigest() != item["sha256"]:
                    raise VaultError(f"Backup hash or size mismatch: {relative}")
        for name in (RECORDS, OBJECTS, STAGING):
            (temp_root / name).mkdir(exist_ok=True)
        errors = verify_vault(temp_root)
        if errors:
            raise VaultError("Restored vault failed verification: " + "; ".join(errors))
        restored = _require_vault(temp_root)
        if restored["vault_id"] != manifest.get("vault_id"):
            raise VaultError("Backup vault_id does not match restored vault manifest")
        os.rename(temp_root, destination)
        return {"restored_to": str(destination), "vault_id": restored["vault_id"], "artifacts": len(list_artifacts(destination))}
    except Exception:
        shutil.rmtree(temp_root, ignore_errors=True)
        raise


def make_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    init = sub.add_parser("init")
    init.add_argument("--vault", type=Path, required=True)
    imp = sub.add_parser("import")
    imp.add_argument("--vault", type=Path, required=True)
    imp.add_argument("--source", type=Path, required=True)
    imp.add_argument("--kind", required=True)
    imp.add_argument("--provider", default="local")
    imp.add_argument("--source-ref", required=True)
    imp.add_argument("--revision", default="unversioned")
    imp.add_argument("--license-id", default="UNKNOWN")
    verify = sub.add_parser("verify")
    verify.add_argument("--vault", type=Path, required=True)
    verify.add_argument("--artifact-id")
    listing = sub.add_parser("list")
    listing.add_argument("--vault", type=Path, required=True)
    backup = sub.add_parser("backup")
    backup.add_argument("--vault", type=Path, required=True)
    backup.add_argument("--output", type=Path, required=True)
    restore = sub.add_parser("restore")
    restore.add_argument("--backup", type=Path, required=True)
    restore.add_argument("--target", type=Path, required=True)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = make_parser().parse_args(argv)
    try:
        if args.command == "init":
            result = init_vault(args.vault)
        elif args.command == "import":
            result = import_artifact(args.vault, args.source, kind=args.kind, provider=args.provider,
                                     source_ref=args.source_ref, revision=args.revision, license_id=args.license_id)
        elif args.command == "verify":
            errors = verify_vault(args.vault, args.artifact_id)
            if errors:
                print(json.dumps({"verified": False, "errors": errors}, indent=2))
                return 1
            result = {"verified": True, "artifacts": len(list_artifacts(args.vault))}
        elif args.command == "list":
            result = list_artifacts(args.vault)
        elif args.command == "backup":
            result = backup_vault(args.vault, args.output)
        else:
            result = restore_vault(args.backup, args.target)
        print(json.dumps(result, ensure_ascii=False, indent=2, default=str))
        return 0
    except (OSError, ValueError, VaultError, tarfile.TarError, json.JSONDecodeError) as exc:
        print(f"offline-vault: {exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
