#!/usr/bin/env python3
"""Recover verified source archives from temporary EKTA GitHub Actions artifacts.

Downloads are sequential. The script verifies the GitHub artifact digest, then
verifies every nested repository archive against the acquisition ledger before
promoting it into a local source vault. It never installs or executes source code.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
import zipfile
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath


DEFAULT_REPOSITORY = "metsam-mastem/EKTA"
DEFAULT_MANIFEST = Path("SOURCE/compute-atlas/acquisition-artifacts-2026-12-17.json")
USER_AGENT = "EKTA-Source-Artifact-Recovery/1.0"
CHUNK_SIZE = 1024 * 1024


class RecoveryError(RuntimeError):
    """Raised when an artifact, archive, or recovery contract is invalid."""


class NoRedirect(urllib.request.HTTPRedirectHandler):
    """Prevent forwarding GitHub credentials to a signed artifact host."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(CHUNK_SIZE), b""):
            digest.update(chunk)
    return digest.hexdigest()


def read_json(path: Path) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise RecoveryError(f"cannot read JSON file {path}: {exc}") from exc


def atomic_json(path: Path, payload: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".part")
    temporary.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    os.replace(temporary, path)


def resolve_token(env_name: str) -> str:
    token = os.environ.get(env_name) or os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if token:
        return token.strip()
    gh = shutil.which("gh")
    if gh:
        result = subprocess.run([gh, "auth", "token"], capture_output=True, text=True, check=False)
        if result.returncode == 0 and result.stdout.strip():
            return result.stdout.strip()
    raise RecoveryError(
        f"GitHub token unavailable. Set {env_name} (or GH_TOKEN), "
        "or authenticate GitHub CLI with 'gh auth login'. Required scope: Actions read."
    )


def api_json(url: str, token: str) -> dict:
    request = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": "Bearer " + token,
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": USER_AGENT,
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            return json.loads(response.read().decode("utf-8"))
    except (urllib.error.URLError, urllib.error.HTTPError, json.JSONDecodeError) as exc:
        raise RecoveryError(f"GitHub API request failed for {url}: {exc}") from exc


def artifact_download_url(repository: str, artifact_id: int, token: str) -> str:
    url = f"https://api.github.com/repos/{repository}/actions/artifacts/{artifact_id}/zip"
    opener = urllib.request.build_opener(NoRedirect())
    request = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": "Bearer " + token,
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": USER_AGENT,
        },
    )
    try:
        with opener.open(request, timeout=60) as response:
            if response.status == 200:
                return url
    except urllib.error.HTTPError as exc:
        if exc.code in (301, 302, 303, 307, 308):
            location = exc.headers.get("Location")
            if location:
                return location
        raise RecoveryError(f"artifact download URL request failed for {artifact_id}: HTTP {exc.code}") from exc
    except urllib.error.URLError as exc:
        raise RecoveryError(f"artifact download URL request failed for {artifact_id}: {exc}") from exc
    raise RecoveryError(f"GitHub did not return a usable download URL for artifact {artifact_id}")


def validate_artifact_metadata(repository: str, record: dict, token: str) -> dict:
    artifact_id = int(record["artifact_id"])
    metadata = api_json(
        f"https://api.github.com/repos/{repository}/actions/artifacts/{artifact_id}", token
    )
    expected_digest = str(record["digest"]).removeprefix("sha256:").lower()
    actual_digest = str(metadata.get("digest") or "").removeprefix("sha256:").lower()
    if metadata.get("expired"):
        raise RecoveryError(f"artifact expired: {record['name']} (ID {artifact_id})")
    if metadata.get("name") != record.get("name"):
        raise RecoveryError(f"artifact name mismatch for ID {artifact_id}")
    workflow_run = metadata.get("workflow_run") or {}
    if int(workflow_run.get("id", -1)) != int(record.get("run_id", -2)):
        raise RecoveryError(f"artifact run ID mismatch for {record['name']}")
    if actual_digest != expected_digest:
        raise RecoveryError(f"artifact digest metadata mismatch: {record['name']}")
    if int(metadata.get("size_in_bytes", -1)) != int(record["size_in_bytes"]):
        raise RecoveryError(f"artifact size metadata mismatch: {record['name']}")
    expires = metadata.get("expires_at")
    if expires:
        expiry = datetime.fromisoformat(expires.replace("Z", "+00:00"))
        if expiry <= datetime.now(timezone.utc):
            raise RecoveryError(f"artifact retention deadline passed: {record['name']} ({expires})")
    return metadata


def download_artifact(repository: str, record: dict, token: str, destination: Path) -> dict:
    artifact_id = int(record["artifact_id"])
    url = artifact_download_url(repository, artifact_id, token)
    temporary = destination.with_suffix(destination.suffix + ".part")
    temporary.parent.mkdir(parents=True, exist_ok=True)
    digest = hashlib.sha256()
    total = 0
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(request, timeout=180) as response, temporary.open("wb") as output:
            while True:
                chunk = response.read(CHUNK_SIZE)
                if not chunk:
                    break
                total += len(chunk)
                if total > int(record["size_in_bytes"]):
                    raise RecoveryError(f"download exceeds declared artifact size: {record['name']}")
                digest.update(chunk)
                output.write(chunk)
            output.flush()
            os.fsync(output.fileno())
    except Exception:
        temporary.unlink(missing_ok=True)
        raise
    actual = digest.hexdigest()
    expected = str(record["digest"]).removeprefix("sha256:").lower()
    if total != int(record["size_in_bytes"]) or actual != expected:
        temporary.unlink(missing_ok=True)
        raise RecoveryError(
            f"artifact byte verification failed: {record['name']} "
            f"(bytes {total}/{record['size_in_bytes']}, sha256 {actual})"
        )
    os.replace(temporary, destination)
    return {"artifact_id": artifact_id, "name": record["name"], "bytes": total, "sha256": actual}


def safe_zip_member(name: str) -> PurePosixPath:
    if "\\" in name:
        raise RecoveryError(f"unsafe ZIP path separator: {name!r}")
    path = PurePosixPath(name)
    if path.is_absolute() or not path.parts or any(part in ("", ".", "..") for part in path.parts):
        raise RecoveryError(f"unsafe ZIP member path: {name!r}")
    if path.parts[0].endswith(":"):
        raise RecoveryError(f"drive-qualified ZIP member path rejected: {name!r}")
    return path


def load_ledger(zip_path: Path, expected_record: dict, metadata_dir: Path) -> dict:
    with zipfile.ZipFile(zip_path) as archive:
        candidates = [
            info for info in archive.infolist()
            if PurePosixPath(info.filename).name == "acquisition-ledger-2026-12-17.json"
        ]
        if len(candidates) != 1:
            raise RecoveryError("integrity artifact must contain exactly one acquisition ledger JSON")
        info = candidates[0]
        safe_zip_member(info.filename)
        mode = (info.external_attr >> 16) & 0o170000
        if mode == stat.S_IFLNK:
            raise RecoveryError("symlinked acquisition ledger rejected")
        if info.file_size > 2 * 1024 * 1024:
            raise RecoveryError("acquisition ledger exceeds the 2 MiB safety limit")
        raw_ledger = archive.read(info)
        expected_ledger_bytes = expected_record.get("ledger_json_bytes")
        expected_ledger_digest = expected_record.get("ledger_json_sha256")
        if expected_ledger_bytes is not None and len(raw_ledger) != int(expected_ledger_bytes):
            raise RecoveryError("acquisition ledger byte count does not match pinned manifest")
        if expected_ledger_digest and hashlib.sha256(raw_ledger).hexdigest() != str(expected_ledger_digest).lower():
            raise RecoveryError("acquisition ledger SHA-256 does not match pinned manifest")
        payload = json.loads(raw_ledger.decode("utf-8"))
    if int(payload.get("expected_repositories", -1)) != int(expected_record["expected_repositories"]):
        raise RecoveryError("ledger repository count does not match the recovery manifest")
    if int(payload.get("valid_repositories", -1)) != int(expected_record["expected_valid_repositories"]):
        raise RecoveryError("ledger valid repository count does not match the recovery manifest")
    if payload.get("missing_ids") or payload.get("rejected_entries"):
        raise RecoveryError("ledger contains missing or rejected repository entries")
    if int(payload.get("total_source_bytes", -1)) != int(expected_record["expected_source_bytes"]):
        raise RecoveryError("ledger total source bytes do not match the recovery manifest")
    repositories = payload.get("repositories", [])
    if not isinstance(repositories, list) or len(repositories) != int(expected_record["expected_repositories"]):
        raise RecoveryError("ledger repository record count is inconsistent")
    archive_names = set()
    for item in repositories:
        source_id = str(item.get("id", ""))
        if not re.fullmatch(r"[A-Za-z0-9._-]{1,120}", source_id):
            raise RecoveryError(f"unsafe source ID in ledger: {source_id!r}")
        archive_path = safe_zip_member(str(item.get("archive", "")))
        if len(archive_path.parts) != 2 or archive_path.parts[0] != "repositories":
            raise RecoveryError(f"unexpected archive path in ledger: {item.get('archive')!r}")
        if archive_path.name in archive_names:
            raise RecoveryError(f"duplicate archive filename in ledger: {archive_path.name}")
        archive_names.add(archive_path.name)
        digest = str(item.get("sha256", "")).lower()
        if not re.fullmatch(r"[a-f0-9]{64}", digest):
            raise RecoveryError(f"invalid SHA-256 in ledger for {source_id}")
        if int(item.get("archive_bytes", -1)) < 0:
            raise RecoveryError(f"invalid archive size in ledger for {source_id}")
    atomic_bytes(metadata_dir / "acquisition-ledger-2026-12-17.json", raw_ledger)
    return payload


def existing_archives(destination: Path, ledger: dict) -> dict:
    """Load already promoted archives after rechecking their ledger digests."""
    seen = {}
    for record in ledger["repositories"]:
        name = PurePosixPath(record["archive"]).name
        archive_root = destination / "archives"
        source_dir = archive_root / str(record["id"])
        target = source_dir / name
        if archive_root.is_symlink() or source_dir.is_symlink() or target.is_symlink():
            raise RecoveryError(f"symlink in existing archive path: {target}")
        if not target.exists():
            continue
        expected_bytes = int(record["archive_bytes"])
        expected_digest = str(record["sha256"]).lower()
        if not target.is_file() or target.stat().st_size != expected_bytes:
            raise RecoveryError(f"existing archive has an unexpected type or size: {target}")
        actual_digest = sha256_file(target)
        if actual_digest != expected_digest:
            raise RecoveryError(f"existing archive has a conflicting digest; refusing overwrite: {target}")
        seen[name] = {
            "id": record["id"],
            "repo": record["repo"],
            "bytes": expected_bytes,
            "sha256": actual_digest,
        }
    return seen


def extract_verified_archives(
    artifact_zip: Path,
    ledger_by_name: dict,
    destination: Path,
    seen: dict,
) -> list[dict]:
    extracted = []
    batch_seen = set()
    with zipfile.ZipFile(artifact_zip) as archive:
        for info in archive.infolist():
            if not info.filename.startswith("SOURCE_ACQUISITION/repositories/"):
                continue
            if not info.filename.endswith(".tar.gz") or info.is_dir():
                continue
            path = safe_zip_member(info.filename)
            if len(path.parts) != 3:
                raise RecoveryError(f"unexpected repository archive path: {info.filename}")
            mode = (info.external_attr >> 16) & 0o170000
            if mode == stat.S_IFLNK:
                raise RecoveryError(f"symbolic link in acquisition artifact: {info.filename}")
            name = path.name
            record = ledger_by_name.get(name)
            if not record:
                raise RecoveryError(f"archive not present in integrity ledger: {name}")
            if name in batch_seen:
                raise RecoveryError(f"duplicate repository archive inside artifact: {name}")
            batch_seen.add(name)
            expected_bytes = int(record.get("archive_bytes", record.get("source_bytes", -1)))
            if info.file_size != expected_bytes:
                raise RecoveryError(f"archive size mismatch for {name}: {info.file_size}/{expected_bytes}")
            if name in seen:
                existing = seen[name]
                if existing.get("sha256") != str(record["sha256"]).lower() or int(existing.get("bytes", -1)) != expected_bytes:
                    raise RecoveryError(f"existing archive conflicts with ledger: {name}")
                continue
            archive_root = destination / "archives"
            target_dir = archive_root / str(record["id"])
            if archive_root.is_symlink() or target_dir.is_symlink():
                raise RecoveryError(f"symlink in destination archive path: {target_dir}")
            target_dir.mkdir(parents=True, exist_ok=True)
            target = target_dir / name
            if target.is_symlink():
                raise RecoveryError(f"symlink target rejected: {target}")
            temporary = target.with_suffix(target.suffix + ".part")
            digest = hashlib.sha256()
            written = 0
            with archive.open(info, "r") as source, temporary.open("wb") as output:
                while True:
                    chunk = source.read(CHUNK_SIZE)
                    if not chunk:
                        break
                    written += len(chunk)
                    digest.update(chunk)
                    output.write(chunk)
                output.flush()
                os.fsync(output.fileno())
            actual = digest.hexdigest()
            expected = str(record["sha256"]).lower()
            if written != expected_bytes or actual != expected:
                temporary.unlink(missing_ok=True)
                raise RecoveryError(f"source archive SHA-256 mismatch: {record['id']} ({actual})")
            if target.exists():
                if sha256_file(target) != expected:
                    temporary.unlink(missing_ok=True)
                    raise RecoveryError(f"destination exists with different bytes; refusing overwrite: {target}")
                temporary.unlink(missing_ok=True)
            else:
                os.replace(temporary, target)
            seen[name] = {"id": record["id"], "repo": record["repo"], "bytes": written, "sha256": actual}
            extracted.append(seen[name])
    return extracted


def run(args: argparse.Namespace) -> dict:
    manifest_path = Path(args.manifest)
    manifest = read_json(manifest_path)
    artifacts = manifest.get("artifacts")
    ledger_record = manifest.get("acquisition_ledger")
    if not isinstance(artifacts, list) or len(artifacts) != 11 or not isinstance(ledger_record, dict):
        raise RecoveryError("recovery manifest must define one ledger artifact and exactly 11 source artifacts")
    expected_artifact_total = sum(int(item["size_in_bytes"]) for item in artifacts)
    if expected_artifact_total != int(manifest["artifact_total_size_bytes"]):
        raise RecoveryError("artifact total size does not match manifest")
    destination = Path(args.destination).expanduser().resolve()
    destination.mkdir(parents=True, exist_ok=True)
    staging = destination / ".staging"
    metadata_dir = destination / "metadata"
    metadata_dir.mkdir(parents=True, exist_ok=True)
    atomic_json(metadata_dir / "acquisition-artifact-manifest.json", manifest)
    token = resolve_token(args.token_env)

    if args.dry_run:
        for record in [ledger_record, *artifacts]:
            validate_artifact_metadata(args.repository, record, token)
        if expected_artifact_total > args.max_total_bytes:
            raise RecoveryError(
                f"artifact set requires {expected_artifact_total} bytes, above configured cap {args.max_total_bytes}"
            )
        return {
            "status": "PREFLIGHT_PASS",
            "destination": str(destination),
            "artifact_count": len(artifacts),
            "expected_source_archives": int(ledger_record["expected_repositories"]),
            "artifact_download_bytes": expected_artifact_total,
            "source_archive_bytes": int(ledger_record["expected_source_bytes"]),
            "expires_at": min(item["expires_at"] for item in artifacts),
        }

    validate_artifact_metadata(args.repository, ledger_record, token)
    ledger_zip = staging / "ledger.zip"
    download_artifact(args.repository, ledger_record, token, ledger_zip)
    ledger = load_ledger(ledger_zip, ledger_record, metadata_dir)
    ledger_zip.unlink(missing_ok=True)
    ledger_by_name = {PurePosixPath(item["archive"]).name: item for item in ledger["repositories"]}
    if len(ledger_by_name) != len(ledger["repositories"]):
        raise RecoveryError("ledger contains duplicate archive filenames")

    seen = existing_archives(destination, ledger)
    resumed_archives = len(seen)
    groups = {}
    for item in ledger["repositories"]:
        groups.setdefault(item["artifact_name"], []).append(item)
    artifact_names = {record["name"] for record in artifacts}
    if set(groups) != artifact_names:
        raise RecoveryError("artifact manifest and ledger batch names do not match")

    required_artifacts = []
    for record in artifacts:
        batch_records = groups[record["name"]]
        batch_names = {PurePosixPath(item["archive"]).name for item in batch_records}
        if not batch_names.issubset(seen):
            required_artifacts.append(record)
    required_artifact_bytes = sum(int(record["size_in_bytes"]) for record in required_artifacts)
    if required_artifact_bytes > args.max_total_bytes:
        raise RecoveryError(
            f"required artifact set is {required_artifact_bytes} bytes, above configured cap {args.max_total_bytes}"
        )
    for record in required_artifacts:
        validate_artifact_metadata(args.repository, record, token)

    artifact_results = []
    required_ids = {int(record["artifact_id"]) for record in required_artifacts}
    for index, record in enumerate(artifacts, start=1):
        batch_records = groups[record["name"]]
        if int(record["artifact_id"]) not in required_ids:
            artifact_results.append({
                "artifact_id": int(record["artifact_id"]),
                "name": record["name"],
                "source_archives": len(batch_records),
                "downloaded": False,
                "status": "ALREADY_RECOVERED",
            })
            print(f"[{index}/{len(artifacts)}] {record['name']}: already recovered; skipped", flush=True)
            continue
        artifact_zip = staging / f"{int(record['artifact_id'])}.zip"
        result = download_artifact(args.repository, record, token, artifact_zip)
        promoted = extract_verified_archives(artifact_zip, ledger_by_name, destination, seen)
        artifact_results.append({**result, "source_archives": len(batch_records), "promoted_now": len(promoted), "downloaded": True, "status": "VERIFIED"})
        if args.keep_artifact_zips:
            archive_dir = destination / "metadata" / "original-artifact-zips"
            archive_dir.mkdir(parents=True, exist_ok=True)
            os.replace(artifact_zip, archive_dir / artifact_zip.name)
        else:
            artifact_zip.unlink(missing_ok=True)
        print(f"[{index}/{len(artifacts)}] {record['name']}: {len(promoted)} new source archives verified", flush=True)

    expected_names = set(ledger_by_name)
    actual_names = set(seen)
    missing = sorted(expected_names - actual_names)
    unexpected = sorted(actual_names - expected_names)
    total_bytes = sum(item["bytes"] for item in seen.values())
    if missing or unexpected or len(seen) != int(ledger["expected_repositories"]):
        raise RecoveryError(f"source archive set mismatch; missing={missing}, unexpected={unexpected}")
    if total_bytes != int(ledger["total_source_bytes"]):
        raise RecoveryError(
            f"source archive byte total mismatch: {total_bytes}/{ledger['total_source_bytes']}"
        )

    report = {
        "schema_version": "1.0.0",
        "status": "PASS",
        "repository": args.repository,
        "recovered_at": datetime.now(timezone.utc).isoformat(),
        "expected_repositories": int(ledger["expected_repositories"]),
        "recovered_repositories": len(seen),
        "source_archive_bytes": total_bytes,
        "source_archive_gib": round(total_bytes / (1024 ** 3), 3),
        "artifact_download_bytes": sum(int(item.get("bytes", 0)) for item in artifact_results),
        "resumed_archives": resumed_archives,
        "artifacts": artifact_results,
        "repositories": sorted(seen.values(), key=lambda item: item["id"]),
        "execution_policy": {
            "source_code_executed": False,
            "source_code_installed": False,
            "archives_extracted": False,
            "redistribution_performed": False,
            "license_review_complete": False
        }
    }
    atomic_json(metadata_dir / "recovery-report.json", report)
    sums = "".join(
        f"{item['sha256']}  archives/{item['id']}/{next(r['archive'].split('/')[-1] for r in ledger['repositories'] if r['id']==item['id'])}\n"
        for item in sorted(seen.values(), key=lambda item: item["id"])
    )
    (metadata_dir / "SHA256SUMS").write_text(sums, encoding="utf-8")
    shutil.rmtree(staging, ignore_errors=True)
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repository", default=DEFAULT_REPOSITORY)
    parser.add_argument("--manifest", default=str(DEFAULT_MANIFEST))
    parser.add_argument("--destination", default="./EKTA_SOURCE_VAULT_2026-12-17")
    parser.add_argument("--token-env", default="GITHUB_TOKEN")
    parser.add_argument("--max-total-bytes", type=int, default=8 * 1024**3)
    parser.add_argument("--dry-run", action="store_true", help="Check artifact availability and metadata only")
    parser.add_argument("--keep-artifact-zips", action="store_true", help="Keep original Actions ZIPs in metadata/")
    args = parser.parse_args()
    try:
        result = run(args)
    except (RecoveryError, OSError, zipfile.BadZipFile, KeyError, ValueError) as exc:
        print(f"BLOCKED: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
