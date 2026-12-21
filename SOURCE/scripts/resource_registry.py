#!/usr/bin/env python3
"""Build and query EKTA's read-only, normalized resource registry projection."""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit

ROOT = Path(__file__).resolve().parents[2]
SOURCE_CATALOG = Path("SOURCE/registry/catalog.json")
DESIGN_MANIFEST = Path("resources/design/manifest.json")
OFFICE_MANIFEST = Path("resources/office/manifest.json")
ACQUISITION_INVENTORY = Path(
    "resources/acquisitions/github-actions/2026-12-20-resource-launch/inventory.json"
)
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")


class RegistryError(ValueError):
    """Raised when an authoritative input or registry projection is invalid."""


def read_json(path: Path):
    if path.is_symlink() or not path.is_file():
        raise RegistryError(f"required input is missing or not a regular file: {path}")
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise RegistryError(f"cannot read JSON input {path}: {exc}") from exc


def canonical_url(value):
    if not isinstance(value, str) or not value.strip():
        return None
    parts = urlsplit(value.strip())
    if parts.scheme not in ("http", "https") or not parts.netloc:
        return None
    host = parts.netloc.lower()
    path = parts.path.rstrip("/")
    if path.endswith(".git"):
        path = path[:-4]
    return urlunsplit((parts.scheme.lower(), host, path, "", ""))


def _license(value):
    if isinstance(value, dict):
        code = str(value.get("code", "UNKNOWN"))
        lowered = code.casefold()
        status = "UNVERIFIED" if any(
            marker in lowered for marker in ("unverified", "noassertion", "pending", "unknown")
        ) else "DECLARED"
        return {
            "declared": code,
            "model": value.get("model", "UNKNOWN"),
            "data": value.get("data", "UNKNOWN"),
            "documentation": value.get("documentation", "UNKNOWN"),
            "spdx_id": value.get("spdx_id"),
            "declaration_status": status,
        }
    text = str(value or "UNKNOWN")
    lowered = text.casefold()
    review_markers = (
        "unknown", "unverified", "noassertion", "pending",
        "per-resource", "per-project", "per-product",
        "check each", "check resource", "check repository",
        "proprietary", "free/paid", "custom terms",
    )
    status = "UNVERIFIED" if any(marker in lowered for marker in review_markers) else "DECLARED"
    return {
        "declared": text,
        "model": "UNKNOWN",
        "data": "UNKNOWN",
        "documentation": "UNKNOWN",
        "spdx_id": None,
        "declaration_status": status,
    }

def _record(record_id, authority, kind, name, category, url, license_value, **extra):
    return {
        "record_id": record_id,
        "authority": authority,
        "kind": kind,
        "name": str(name or record_id),
        "category": str(category or "uncategorized"),
        "url": url,
        "url_key": canonical_url(url),
        "license": _license(license_value),
        **extra,
    }


def build_registry(root: Path = ROOT):
    source = read_json(root / SOURCE_CATALOG)
    design = read_json(root / DESIGN_MANIFEST)
    office = read_json(root / OFFICE_MANIFEST)
    acquisition_path = root / ACQUISITION_INVENTORY
    acquisition = read_json(acquisition_path) if acquisition_path.is_file() else None

    source_records = source.get("resources")
    design_records = design.get("assets")
    office_software = office.get("software")
    office_templates = office.get("template_catalogs")
    office_candidates = office.get("direct_downloads")
    if not isinstance(source_records, list) or not isinstance(design_records, list):
        raise RegistryError("SOURCE catalog.resources and design.assets must be arrays")
    if not all(isinstance(x, list) for x in (office_software, office_templates, office_candidates)):
        raise RegistryError("office software, template_catalogs and direct_downloads must be arrays")

    acquired_by_repo = {}
    durable_storage = acquisition.get("durable_storage") if acquisition else None
    if acquisition:
        for asset in acquisition.get("assets", []):
            repo = asset.get("repository")
            if repo:
                acquired_by_repo[repo.casefold()] = asset

    records = []
    for item in source_records:
        records.append(_record(
            f"source:{item['id']}", "SOURCE_CATALOG", "external-source",
            item.get("name"), item.get("category"), item.get("upstream_url"),
            item.get("license"),
            source_id=item.get("id"), revision=item.get("commit") or item.get("version"),
            acquisition_mode=item.get("acquisition_mode"),
            offline_state=item.get("offline_state"),
            review_state=item.get("review_state"),
            license_reviewed=item.get("review_state") in ("LICENSE_REVIEWED", "VERSION_PINNED", "ACQUIRED", "HASH_VERIFIED", "SECURITY_REVIEWED", "TESTED", "ADAPTER_APPROVED", "INTEGRATED"),
            checksum=item.get("checksum"),
            platforms=item.get("platforms", []),
            manifest_path=str(SOURCE_CATALOG),
        ))

    for item in design_records:
        repo = item.get("repository")
        acquired = acquired_by_repo.get(str(repo or "").casefold())
        records.append(_record(
            f"design:{item['id']}", "DESIGN_MANIFEST", item.get("kind", "design-resource"),
            item.get("title"), f"design.{item.get('topic', 'uncategorized')}",
            item.get("source_url") or item.get("download_url"), item.get("license"),
            source_id=item.get("id"), repository=repo, revision=item.get("branch"),
            manifest_download_status=item.get("download_status"),
            license_verified=bool(item.get("license_verified", False)),
            license_reviewed=bool(item.get("license_verified", False)),
            acquisition=({
                "state": (
                    "DURABLE_RELEASE_PUBLISHED"
                    if isinstance(durable_storage, dict) and durable_storage.get("state") == "PUBLISHED"
                    else "ACQUIRED_AND_INSPECTED_TEMPORARY"
                ),
                "archive": acquired.get("file"),
                "bytes": acquired.get("bytes"),
                "sha256": acquired.get("sha256"),
                "license_file_present": acquired.get("license_file_present"),
                "artifact_id": acquisition.get("source", {}).get("artifact_id"),
                "artifact_name": acquisition.get("source", {}).get("artifact_name"),
                "workflow_run_id": acquisition.get("source", {}).get("run_id"),
                "artifact_expires_at": acquisition.get("source", {}).get("artifact_expires_at"),
                "durable_release": ({
                    "provider": durable_storage.get("provider"),
                    "tag": durable_storage.get("tag"),
                    "url": durable_storage.get("release_url"),
                    "published_at": durable_storage.get("published_at"),
                    "package_sha256": durable_storage.get("package_sha256"),
                    "package_bytes": durable_storage.get("package_size_bytes"),
                    "package_url": next((
                        asset.get("download_url") for asset in durable_storage.get("assets", [])
                        if asset.get("name", "").endswith(".zip")
                    ), None),
                } if isinstance(durable_storage, dict) and durable_storage.get("state") == "PUBLISHED" else None),
                "extraction": "NOT_PERFORMED",
                "execution": "NOT_EXECUTED",
            } if acquired else {"state": item.get("download_status", "UNKNOWN")}),
            manifest_path=str(DESIGN_MANIFEST),
        ))

    for item in office_software:
        records.append(_record(
            f"office:software:{item['id']}", "OFFICE_MANIFEST", "office-software",
            item.get("name"), f"office.{item.get('kind', 'software')}",
            item.get("official_page"), item.get("license"),
            source_id=item.get("id"), direct_url=item.get("direct_url"),
            acquisition_state=item.get("download_mode", "UNKNOWN"),
            manifest_path=str(OFFICE_MANIFEST),
        ))

    for item in office_templates:
        records.append(_record(
            f"office:template:{item['id']}", "OFFICE_MANIFEST", "template-catalog",
            item.get("name"), "office.templates", item.get("url"),
            "Per-resource terms; review each item",
            source_id=item.get("id"), formats=item.get("scope", []),
            acquisition_state=item.get("download", "UNKNOWN"),
            manifest_path=str(OFFICE_MANIFEST),
        ))

    for item in office_candidates:
        records.append(_record(
            f"office:candidate:{item['id']}", "OFFICE_MANIFEST", "template-candidate",
            item.get("title"), f"office.{item.get('topic', 'candidate')}",
            item.get("official_page"), item.get("license"),
            source_id=item.get("id"), asset_type=item.get("asset_type"),
            direct_url=item.get("direct_url"), acquisition_state=item.get("status"),
            manifest_path=str(OFFICE_MANIFEST),
        ))

    records.sort(key=lambda x: x["record_id"])
    duplicate_map = defaultdict(list)
    for record in records:
        if record["url_key"]:
            duplicate_map[record["url_key"]].append(record["record_id"])
    duplicate_groups = [
        {"url_key": key, "record_ids": sorted(ids)}
        for key, ids in sorted(duplicate_map.items()) if len(ids) > 1
    ]

    acquired_assets = acquisition.get("assets", []) if acquisition else []
    acquisition_runs = (
        acquisition.get("acquisition_runs", [])
        if acquisition and isinstance(acquisition.get("acquisition_runs"), list)
        else ([{
            "source": acquisition.get("source", {}),
            "assets": acquired_assets,
            "durable_storage": durable_storage,
        }] if acquisition else [])
    )
    authority_counts = Counter(x["authority"] for x in records)
    unreviewed_licenses = sum(not x.get("license_reviewed", False) for x in records)
    actual_source_count = len(source_records)
    declared_source_count = source.get("count")
    return {
        "schema_version": "1.0.0",
        "registry_id": "ekta.source.resource-registry",
        "registry_type": "derived_read_only_projection",
        "source_authorities": {
            "source_catalog": str(SOURCE_CATALOG),
            "design_manifest": str(DESIGN_MANIFEST),
            "office_manifest": str(OFFICE_MANIFEST),
            "acquisition_inventory": str(ACQUISITION_INVENTORY) if acquisition else None,
            "asset_identity_registry": "registry/asset-intelligence/registry.json",
            "acquisition_engine": "SOURCE/scripts/resource_engine.py",
        },
        "summary": {
            "record_count": len(records),
            "unique_url_count": len(duplicate_map),
            "duplicate_url_group_count": len(duplicate_groups),
            "unreviewed_license_count": unreviewed_licenses,
            "authority_counts": dict(sorted(authority_counts.items())),
            "source_catalog_declared_count": declared_source_count,
            "source_catalog_actual_count": actual_source_count,
            "source_catalog_count_status": (
                "PASS" if declared_source_count == actual_source_count else "FAIL"
            ),
            "design_asset_count": len(design_records),
            "office_software_count": len(office_software),
            "office_template_catalog_count": len(office_templates),
            "office_template_candidate_count": len(office_candidates),
            "acquisition_run_count": len(acquisition_runs),
            "acquired_archive_count": len(acquired_assets),
            "acquired_payload_bytes": sum(x.get("bytes", 0) for x in acquired_assets),
        },
        "duplicate_groups": duplicate_groups,
        "acquisitions": [{
            "workflow_run_id": run.get("source", {}).get("run_id"),
            "artifact_id": run.get("source", {}).get("artifact_id"),
            "artifact_name": run.get("source", {}).get("artifact_name"),
            "artifact_size_bytes": run.get("source", {}).get("artifact_size_bytes"),
            "artifact_sha256": run.get("source", {}).get("artifact_sha256"),
            "artifact_expires_at": run.get("source", {}).get("artifact_expires_at"),
            "assets": run.get("assets", []),
            "durable_storage": run.get("durable_storage"),
            "extraction": "NOT_PERFORMED",
            "execution": "NOT_EXECUTED",
        } for run in acquisition_runs],
        "records": records,
    }


def validate_registry(data):
    errors = []
    if not isinstance(data, dict) or data.get("schema_version") != "1.0.0":
        return ["unsupported registry document or schema_version"]
    records = data.get("records")
    if not isinstance(records, list):
        return ["records must be an array"]
    seen = set()
    for i, record in enumerate(records):
        rid = record.get("record_id") if isinstance(record, dict) else None
        if not isinstance(rid, str) or not rid:
            errors.append(f"records[{i}].record_id is required")
            continue
        if rid in seen:
            errors.append(f"duplicate record_id: {rid}")
        seen.add(rid)
        if not record.get("name") or not record.get("authority"):
            errors.append(f"{rid}: name and authority are required")
        url = record.get("url")
        if url is not None and canonical_url(url) is None:
            errors.append(f"{rid}: URL must be absolute HTTP(S)")
        checksum = record.get("checksum")
        if checksum and not SHA256_RE.fullmatch(str(checksum).lower()):
            errors.append(f"{rid}: checksum must be SHA-256")
        acquired = record.get("acquisition", {})
        if isinstance(acquired, dict) and acquired.get("sha256"):
            if not SHA256_RE.fullmatch(str(acquired["sha256"]).lower()):
                errors.append(f"{rid}: acquisition SHA-256 is invalid")
    return errors


def search_registry(data, query):
    needle = query.casefold().strip()
    if not needle:
        return []
    matches = []
    for record in data.get("records", []):
        haystack = json.dumps(record, ensure_ascii=False, sort_keys=True)
        if needle in haystack.casefold():
            matches.append(record)
    return matches

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    build = sub.add_parser("build", help="build a read-only projection from canonical manifests")
    build.add_argument("--root", type=Path, default=ROOT)
    build.add_argument("--output", type=Path, default=Path("build/source-resource-registry.json"))
    validate = sub.add_parser("validate", help="validate an existing registry projection")
    validate.add_argument("input", type=Path)
    search = sub.add_parser("search", help="search a registry projection")
    search.add_argument("query")
    search.add_argument("--input", type=Path, default=Path("SOURCE/registry/resource-registry.snapshot.json"))
    args = parser.parse_args(argv)

    try:
        if args.command == "build":
            data = build_registry(args.root.resolve())
            errors = validate_registry(data)
            if errors:
                raise RegistryError("; ".join(errors))
            output = args.output if args.output.is_absolute() else args.root / args.output
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            print(json.dumps({"status": "PASS", "output": str(output), "summary": data["summary"]}, ensure_ascii=False))
            return 0
        data = read_json(args.input)
        if args.command == "validate":
            errors = validate_registry(data)
            if errors:
                print(json.dumps({"status": "FAIL", "errors": errors}, ensure_ascii=False))
                return 1
            print(json.dumps({"status": "PASS", "record_count": len(data["records"])}, ensure_ascii=False))
            return 0
        results = search_registry(data, args.query)
        print(json.dumps({"query": args.query, "count": len(results), "results": results}, ensure_ascii=False, indent=2))
        return 0
    except (RegistryError, OSError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
