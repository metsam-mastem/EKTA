#!/usr/bin/env python3
"""Acquire a pinned Ganjoor schema-v4 snapshot into a local, non-Git archive."""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import tempfile
import time
from typing import Any, Callable
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

from ganjoor.manifest import (
    GanjoorManifestError,
    discover_content_paths,
    index_shard_paths,
    validate_manifest,
    validate_relative_path,
)

SOURCE_REPOSITORY = "ganjoor/ganjoor-data"
COMMIT_PATTERN = re.compile(r"^[0-9a-f]{40}$")
DEFAULT_TIMEOUT = 30
DEFAULT_MAX_FILE_BYTES = 64 * 1024 * 1024


class GanjoorAcquisitionError(RuntimeError):
    """Raised when a pinned source snapshot cannot be acquired and verified."""


def source_url(commit: str, relative_path: str) -> str:
    if not isinstance(commit, str) or not COMMIT_PATTERN.fullmatch(commit):
        raise GanjoorAcquisitionError("INVALID_SOURCE_COMMIT: expected immutable 40-character SHA")
    try:
        safe_path = validate_relative_path(relative_path)
    except GanjoorManifestError as exc:
        raise GanjoorAcquisitionError(str(exc)) from exc
    return f"https://raw.githubusercontent.com/{SOURCE_REPOSITORY}/{commit}/{safe_path}"


def fetch_http(url: str, timeout: int = DEFAULT_TIMEOUT, max_bytes: int = DEFAULT_MAX_FILE_BYTES) -> bytes:
    parsed = urlsplit(url)
    if parsed.scheme != "https" or parsed.hostname != "raw.githubusercontent.com":
        raise GanjoorAcquisitionError("UNTRUSTED_SOURCE_HOST")
    request = Request(url, headers={"User-Agent": "EKTA-GKI/0.1.0", "Accept": "application/json"})
    with urlopen(request, timeout=timeout) as response:
        final = urlsplit(response.geturl())
        if final.scheme != "https" or final.hostname != "raw.githubusercontent.com":
            raise GanjoorAcquisitionError("UNTRUSTED_REDIRECT_TARGET")
        payload = response.read(max_bytes + 1)
    if len(payload) > max_bytes:
        raise GanjoorAcquisitionError(f"FILE_SIZE_LIMIT_EXCEEDED: {url}")
    return payload


class SnapshotStore:
    """Atomic, path-safe, idempotent storage for one immutable source revision."""

    def __init__(self, output_root: Path, commit: str):
        if not COMMIT_PATTERN.fullmatch(commit):
            raise GanjoorAcquisitionError("INVALID_SOURCE_COMMIT")
        self.output_root = output_root.expanduser().resolve()
        self.snapshot_root = self.output_root / commit
        self.snapshot_root.mkdir(parents=True, exist_ok=True)
        self.entries: dict[str, dict[str, Any]] = {}

    def _target(self, relative_path: str) -> Path:
        try:
            validate_relative_path(relative_path)
        except GanjoorManifestError as exc:
            raise GanjoorAcquisitionError(str(exc)) from exc
        target = self.snapshot_root.joinpath(*relative_path.split("/"))
        cursor = self.snapshot_root
        for part in relative_path.split("/")[:-1]:
            cursor = cursor / part
            if cursor.is_symlink():
                raise GanjoorAcquisitionError(f"SYMLINK_PATH_REJECTED: {relative_path}")
        if target.is_symlink():
            raise GanjoorAcquisitionError(f"SYMLINK_PATH_REJECTED: {relative_path}")
        try:
            target.resolve(strict=False).relative_to(self.snapshot_root.resolve())
        except ValueError as exc:
            raise GanjoorAcquisitionError(f"PATH_ESCAPE_REJECTED: {relative_path}") from exc
        return target

    def write(self, relative_path: str, payload: bytes, source: str) -> dict[str, Any]:
        target = self._target(relative_path)
        digest = hashlib.sha256(payload).hexdigest()
        target.parent.mkdir(parents=True, exist_ok=True)
        if target.exists():
            if not target.is_file():
                raise GanjoorAcquisitionError(f"NON_FILE_TARGET: {relative_path}")
            existing = hashlib.sha256(target.read_bytes()).hexdigest()
            if existing != digest:
                raise GanjoorAcquisitionError(f"IMMUTABLE_SNAPSHOT_CONFLICT: {relative_path}")
        else:
            fd, temp_name = tempfile.mkstemp(prefix=".gki-", dir=target.parent)
            try:
                with os.fdopen(fd, "wb") as stream:
                    stream.write(payload)
                    stream.flush()
                    os.fsync(stream.fileno())
                os.replace(temp_name, target)
            except Exception:
                try:
                    os.unlink(temp_name)
                except OSError:
                    pass
                raise
        entry = {
            "path": relative_path,
            "source_url": source,
            "size_bytes": len(payload),
            "sha256": digest,
        }
        self.entries[relative_path] = entry
        return entry

    def write_json(self, relative_path: str, value: Any) -> dict[str, Any]:
        payload = (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode("utf-8")
        return self.write(relative_path, payload, "generated://ekta-gki")


def _parse_json(payload: bytes, path: str) -> Any:
    try:
        return json.loads(payload.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise GanjoorAcquisitionError(f"INVALID_JSON: {path}: {exc}") from exc


def _fetch_with_retry(
    url: str,
    fetch_bytes: Callable[[str], bytes],
    retries: int,
) -> bytes:
    last_error: Exception | None = None
    for attempt in range(retries + 1):
        try:
            return fetch_bytes(url)
        except (HTTPError, URLError, TimeoutError, OSError, GanjoorAcquisitionError) as exc:
            last_error = exc
            if attempt < retries:
                time.sleep(min(2 ** attempt, 8))
    raise GanjoorAcquisitionError(f"FETCH_FAILED: {url}: {last_error}") from last_error


def _download_batch(
    paths: list[str],
    commit: str,
    store: SnapshotStore,
    fetch_bytes: Callable[[str], bytes],
    workers: int,
    retries: int,
    validator: Callable[[str, Any], None] | None = None,
    *,
    collect_results: bool = True,
) -> list[Any]:
    results: list[Any] = []
    def one(path: str) -> tuple[str, Any]:
        url = source_url(commit, path)
        payload = _fetch_with_retry(url, fetch_bytes, retries)
        store.write(path, payload, url)
        parsed = _parse_json(payload, path)
        if validator:
            validator(path, parsed)
        return path, parsed

    # Bounded batches avoid creating 140k simultaneous futures.
    batch_size = max(workers * 8, 32)
    with ThreadPoolExecutor(max_workers=workers) as pool:
        for offset in range(0, len(paths), batch_size):
            batch = paths[offset:offset + batch_size]
            for _path, parsed in pool.map(one, batch):
                if collect_results:
                    results.append(parsed)
    return results


def _inside_git_worktree(path: Path) -> bool:
    resolved = path.expanduser().resolve()
    for parent in (resolved, *resolved.parents):
        if (parent / ".git").exists():
            return True
    return False


def build_rights_ledger(sources: list[Any], source_commit: str) -> list[dict[str, Any]]:
    """Record declared source metadata without inferring redistribution permission."""
    if not isinstance(sources, list):
        raise GanjoorAcquisitionError("INVALID_LITERARY_SOURCE_LEDGER")
    ledger: list[dict[str, Any]] = [{
        "source_key": f"{SOURCE_REPOSITORY}@{source_commit}",
        "license": None,
        "attribution": "Ganjoor public data export; see the upstream repository README and API documentation.",
        "source_url": f"https://github.com/{SOURCE_REPOSITORY}",
        "redistribution_allowed": None,
        "rights_status": "rights_unverified",
    }]
    seen: set[str] = set()
    for item in sources:
        if not isinstance(item, dict):
            raise GanjoorAcquisitionError("INVALID_LITERARY_SOURCE_RECORD")
        key = item.get("Key")
        if not isinstance(key, str) or not key.strip() or key in seen:
            raise GanjoorAcquisitionError("INVALID_OR_DUPLICATE_SOURCE_KEY")
        seen.add(key)
        license_name = item.get("License")
        authors = item.get("Authors")
        url = item.get("Url")
        ledger.append({
            "source_key": key,
            "license": license_name if isinstance(license_name, str) and license_name.strip() else None,
            "attribution": authors if isinstance(authors, str) and authors.strip() else None,
            "source_url": url if isinstance(url, str) and url.strip() else None,
            "redistribution_allowed": None,
            "rights_status": "rights_unverified",
        })
    return ledger


def acquire_snapshot(
    commit: str,
    output_root: Path,
    *,
    local_only: bool,
    workers: int = 8,
    retries: int = 3,
    fetch_bytes: Callable[[str], bytes] = fetch_http,
) -> dict[str, Any]:
    """Acquire and validate the published public corpus without publishing it."""
    if not local_only:
        raise GanjoorAcquisitionError(
            "RIGHTS_GATE_BLOCKED: this adapter supports local-only acquisition; redistribution is not approved"
        )
    if not COMMIT_PATTERN.fullmatch(commit):
        raise GanjoorAcquisitionError("INVALID_SOURCE_COMMIT")
    if _inside_git_worktree(output_root):
        raise GanjoorAcquisitionError("GIT_WORKTREE_TARGET_BLOCKED: choose an external local archive path")
    if isinstance(workers, bool) or workers < 1 or workers > 32:
        raise GanjoorAcquisitionError("INVALID_WORKER_COUNT")
    if isinstance(retries, bool) or retries < 0 or retries > 8:
        raise GanjoorAcquisitionError("INVALID_RETRY_COUNT")

    store = SnapshotStore(output_root, commit)
    manifest_path = "manifest.json"
    manifest_url = source_url(commit, manifest_path)
    manifest_bytes = _fetch_with_retry(manifest_url, fetch_bytes, retries)
    store.write(manifest_path, manifest_bytes, manifest_url)
    manifest_raw = _parse_json(manifest_bytes, manifest_path)
    try:
        manifest = validate_manifest(manifest_raw)
    except GanjoorManifestError as exc:
        raise GanjoorAcquisitionError(f"MANIFEST_REJECTED: {exc}") from exc

    parsed_cache: dict[str, Any] = {}
    def fetch_json(path: str) -> Any:
        if path not in parsed_cache:
            url = source_url(commit, path)
            payload = _fetch_with_retry(url, fetch_bytes, retries)
            store.write(path, payload, url)
            parsed_cache[path] = _parse_json(payload, path)
        return parsed_cache[path]

    discovered = discover_content_paths(manifest, fetch_json)
    static_names = (
        "Locations", "People", "PersonRelations", "PersonAffiliations",
        "GeoTags", "LiteraryDevices", "LiteraryConcepts", "LiteraryTagSources",
    )
    static_payloads = {name: fetch_json(manifest.format_path(name)) for name in static_names}

    def require_array(name: str) -> list[Any]:
        value = static_payloads[name]
        if not isinstance(value, list):
            raise GanjoorAcquisitionError(f"EXPECTED_ARRAY: {name}")
        return value

    expected_counts = {
        "Locations": "LocationsCount",
        "People": "PeopleCount",
        "GeoTags": "GeoTagsCount",
        "LiteraryDevices": "LiteraryDevicesCount",
        "LiteraryConcepts": "LiteraryConceptsCount",
    }
    for name, count_field in expected_counts.items():
        actual = len(require_array(name))
        expected = manifest.raw[count_field]
        if actual != expected:
            raise GanjoorAcquisitionError(f"SOURCE_COUNT_MISMATCH: {name}: {expected} != {actual}")

    people = require_array("People")
    devices = require_array("LiteraryDevices")
    person_ids = [item.get("Id") for item in people if isinstance(item, dict)]
    device_ids = [item.get("Id") for item in devices if isinstance(item, dict)]
    if len(person_ids) != len(people) or len(device_ids) != len(devices):
        raise GanjoorAcquisitionError("INVALID_REFERENCE_ENTITY_ID")
    if len(set(person_ids)) != len(person_ids) or len(set(device_ids)) != len(device_ids):
        raise GanjoorAcquisitionError("DUPLICATE_REFERENCE_ENTITY_ID")

    index_paths = [
        manifest.format_path("PoetIdIndex"),
        *[
            manifest.format_path("CatIdIndexShard", bucket=bucket)
            for bucket in index_shard_paths(discovered["category_ids"], manifest.id_index_shard_size)
        ],
        *[
            manifest.format_path("PoemIdIndexShard", bucket=bucket)
            for bucket in index_shard_paths(discovered["poem_ids"], manifest.id_index_shard_size)
        ],
        *[
            manifest.format_path("PersonTagsIndexShard", bucket=bucket)
            for bucket in index_shard_paths(person_ids, manifest.person_index_shard_size)
        ],
        *[
            manifest.format_path("LiteraryTagsByDevice", deviceId=device_id)
            for device_id in sorted(device_ids)
        ],
    ]
    index_paths = list(dict.fromkeys(index_paths))
    index_payloads = _download_batch(index_paths, commit, store, fetch_bytes, workers, retries)
    index_by_path = dict(zip(index_paths, index_payloads))

    def verify_index(
        template_name: str,
        ids: list[int],
        shard_size: int,
        expected_urls: dict[int, str],
    ) -> None:
        for bucket in index_shard_paths(ids, shard_size):
            path = manifest.format_path(template_name, bucket=bucket)
            payload = index_by_path[path]
            if not isinstance(payload, dict):
                raise GanjoorAcquisitionError(f"INVALID_INDEX_OBJECT: {path}")
            expected = {str(value) for value in ids if value // shard_size == bucket}
            if set(payload) != expected:
                raise GanjoorAcquisitionError(f"INDEX_ID_MISMATCH: {path}")
            for key, value in payload.items():
                if value != expected_urls[int(key)]:
                    raise GanjoorAcquisitionError(f"INDEX_PATH_MISMATCH: {path}:{key}")

    category_urls = {item["id"]: item["full_url"] for item in discovered["category_refs"]}
    poem_urls = {item["id"]: item["full_url"] for item in discovered["poem_refs"]}
    verify_index("CatIdIndexShard", discovered["category_ids"], manifest.id_index_shard_size, category_urls)
    verify_index("PoemIdIndexShard", discovered["poem_ids"], manifest.id_index_shard_size, poem_urls)

    poet_index_path = manifest.format_path("PoetIdIndex")
    poet_index = index_by_path[poet_index_path]
    expected_poet_urls = {str(item["id"]): item["full_url"] for item in discovered["poet_refs"]}
    if poet_index != expected_poet_urls:
        raise GanjoorAcquisitionError("POET_INDEX_ID_OR_PATH_MISMATCH")

    poem_expected = {item["path"]: item for item in discovered["poem_refs"]}
    def validate_poem(path: str, payload: Any) -> None:
        expected = poem_expected[path]
        if not isinstance(payload, dict):
            raise GanjoorAcquisitionError(f"INVALID_POEM_OBJECT: {path}")
        if payload.get("Id") != expected["id"] or payload.get("CatId") != expected["category_id"]:
            raise GanjoorAcquisitionError(f"POEM_REFERENCE_MISMATCH: {path}")
        if not isinstance(payload.get("Verses"), list) or not isinstance(payload.get("Sections"), list):
            raise GanjoorAcquisitionError(f"POEM_STRUCTURE_MISSING: {path}")

    _download_batch(
        discovered["poems"], commit, store, fetch_bytes, workers, retries, validate_poem,
        collect_results=False,
    )

    known_poem_ids = set(discovered["poem_ids"])
    known_category_ids = set(discovered["category_ids"])
    known_person_ids = set(person_ids)
    known_location_ids = {item["Id"] for item in require_array("Locations") if isinstance(item, dict) and isinstance(item.get("Id"), int)}
    person_tag_total = 0
    for path in index_paths:
        if "/person-tags/" not in path:
            continue
        payload = index_by_path[path]
        if not isinstance(payload, dict):
            raise GanjoorAcquisitionError(f"INVALID_PERSON_TAG_INDEX: {path}")
        try:
            bucket = int(path.rsplit("/", 1)[1].removesuffix(".json"))
        except ValueError as exc:
            raise GanjoorAcquisitionError(f"INVALID_PERSON_TAG_SHARD_NAME: {path}") from exc
        for person_key, records in payload.items():
            if not person_key.isdigit():
                raise GanjoorAcquisitionError(f"INVALID_PERSON_TAG_KEY: {path}:{person_key}")
            person_id = int(person_key)
            if person_id not in known_person_ids or person_id // manifest.person_index_shard_size != bucket:
                raise GanjoorAcquisitionError(f"PERSON_TAG_PERSON_REFERENCE_MISMATCH: {path}:{person_key}")
            if not isinstance(records, list):
                raise GanjoorAcquisitionError(f"INVALID_PERSON_TAG_LIST: {path}:{person_key}")
            for record in records:
                if not isinstance(record, dict) or record.get("PoemId") not in known_poem_ids:
                    raise GanjoorAcquisitionError(f"PERSON_TAG_POEM_REFERENCE_MISMATCH: {path}:{person_key}")
                if record.get("PersonMention") not in ("Participant", "Allusion"):
                    raise GanjoorAcquisitionError(f"INVALID_PERSON_MENTION: {path}:{person_key}")
                if isinstance(record.get("CoupletIndex"), bool) or not isinstance(record.get("CoupletIndex"), int) or record["CoupletIndex"] < -1:
                    raise GanjoorAcquisitionError(f"INVALID_PERSON_TAG_COUPLET_INDEX: {path}:{person_key}")
            person_tag_total += len(records)

    for tag in require_array("GeoTags"):
        if not isinstance(tag, dict) or tag.get("PoemId") not in known_poem_ids or tag.get("LocationId") not in known_location_ids:
            raise GanjoorAcquisitionError("GEOTAG_REFERENCE_MISMATCH")
        if isinstance(tag.get("CoupletIndex"), bool) or not isinstance(tag.get("CoupletIndex"), int) or tag["CoupletIndex"] < -1:
            raise GanjoorAcquisitionError("INVALID_GEOTAG_COUPLET_INDEX")

    for relation_name in ("PersonRelations", "PersonAffiliations"):
        for relation in require_array(relation_name):
            if not isinstance(relation, dict) or relation.get("Person1Id") not in known_person_ids or relation.get("Person2Id") not in known_person_ids:
                raise GanjoorAcquisitionError(f"{relation_name.upper()}_PERSON_REFERENCE_MISMATCH")
            evidence = relation.get("Evidence", [])
            if not isinstance(evidence, list):
                raise GanjoorAcquisitionError(f"INVALID_{relation_name.upper()}_EVIDENCE")
            for item in evidence:
                if not isinstance(item, dict) or item.get("PoemId") not in known_poem_ids or item.get("MasterCatId") not in known_category_ids:
                    raise GanjoorAcquisitionError(f"{relation_name.upper()}_EVIDENCE_REFERENCE_MISMATCH")

    if person_tag_total != manifest.raw["PersonTagsCount"]:
        raise GanjoorAcquisitionError(
            f"SOURCE_COUNT_MISMATCH: PersonTags: {manifest.raw['PersonTagsCount']} != {person_tag_total}"
        )

    literary_tag_total = 0
    for device_id in device_ids:
        path = manifest.format_path("LiteraryTagsByDevice", deviceId=device_id)
        payload = index_by_path[path]
        if not isinstance(payload, list):
            raise GanjoorAcquisitionError(f"INVALID_LITERARY_TAG_INDEX: {path}")
        literary_tag_total += len(payload)
    if literary_tag_total != manifest.raw["LiteraryTagsCount"]:
        raise GanjoorAcquisitionError(
            f"SOURCE_COUNT_MISMATCH: LiteraryTags: {manifest.raw['LiteraryTagsCount']} != {literary_tag_total}"
        )

    # Reconcile poem files against the declared count and preserve the source-level acquisition ledger.
    if len(discovered["poems"]) != manifest.poems_count:
        raise GanjoorAcquisitionError("POEM_COUNT_MISMATCH")
    artifact_entries = sorted(store.entries.values(), key=lambda item: item["path"])
    rights_ledger = build_rights_ledger(require_array("LiteraryTagSources"), commit)
    report = {
        "status": "PASS",
        "source_repository": SOURCE_REPOSITORY,
        "source_commit": commit,
        "schema_version": manifest.schema_version,
        "generated_at_utc": manifest.raw["GeneratedAtUtc"],
        "acquired_at_utc": datetime.now(timezone.utc).isoformat(),
        "manifest_sha256": hashlib.sha256(manifest_bytes).hexdigest(),
        "rights_status": "RIGHTS_UNVERIFIED_LOCAL_ONLY",
        "redistribution_status": "BLOCKED",
        "rights_ledger": rights_ledger,
        "counts": {
            "poets": len(discovered["poets"]),
            "categories": len(discovered["categories"]),
            "poems": len(discovered["poems"]),
            "people": len(people),
            "locations": len(require_array("Locations")),
            "geotags": len(require_array("GeoTags")),
            "person_tags": person_tag_total,
            "literary_devices": len(devices),
            "literary_concepts": len(require_array("LiteraryConcepts")),
            "literary_tags": literary_tag_total,
        },
        "artifact_count": len(artifact_entries),
        "total_bytes": sum(item["size_bytes"] for item in artifact_entries),
        "artifacts": artifact_entries,
        "notice": "Local acquisition does not grant redistribution rights. Do not copy this snapshot into EKTA Git or publish derived corpus payloads until rights review is complete.",
    }
    store.write_json("acquisition-manifest.json", report)
    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--commit", required=True, help="Pinned 40-character upstream commit SHA")
    parser.add_argument("--output", required=True, type=Path, help="Local archive root outside the EKTA Git worktree")
    parser.add_argument("--local-only", action="store_true", help="Acknowledge local-only acquisition; no redistribution")
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument("--retries", type=int, default=3)
    args = parser.parse_args(argv)
    try:
        report = acquire_snapshot(
            args.commit, args.output, local_only=args.local_only,
            workers=args.workers, retries=args.retries,
        )
    except (GanjoorAcquisitionError, GanjoorManifestError, OSError) as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 1
    print(json.dumps({
        "status": report["status"],
        "source_commit": report["source_commit"],
        "counts": report["counts"],
        "artifact_count": report["artifact_count"],
        "total_bytes": report["total_bytes"],
        "redistribution_status": report["redistribution_status"],
    }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
