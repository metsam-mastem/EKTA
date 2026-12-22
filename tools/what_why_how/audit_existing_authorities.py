"""Read-only integrity and cross-reference audit for existing EKTA authorities."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any


DEFAULT_SOURCES = {
    "source_catalog": "SOURCE/registry/catalog.json",
    "source_registry_snapshot": "SOURCE/registry/resource-registry.snapshot.json",
    "delivery_registry": "config/delivery/delivery-registry.json",
    "app_evidence": "docs/APP_ATLAS/catalog/evidence.jsonl",
    "app_repository_resources": "docs/APP_ATLAS/catalog/repository-resources.jsonl",
}


def _read_json(root: Path, relative: str) -> tuple[Any, bytes]:
    raw = (root / relative).read_bytes()
    return json.loads(raw.decode("utf-8")), raw


def _read_jsonl(root: Path, relative: str) -> tuple[list[dict], bytes]:
    raw = (root / relative).read_bytes()
    rows = []
    for line_no, line in enumerate(raw.decode("utf-8").splitlines(), 1):
        if not line.strip():
            continue
        value = json.loads(line)
        if not isinstance(value, dict):
            raise ValueError(f"{relative}:{line_no}: expected a JSON object")
        rows.append(value)
    return rows, raw


def _duplicates(values: list[str]) -> list[str]:
    seen, duplicates = set(), []
    for value in values:
        if value in seen and value not in duplicates:
            duplicates.append(value)
        seen.add(value)
    return duplicates


def audit_existing_authorities(root: Path, source_revision: str | None = None) -> dict:
    root = root.resolve()
    parsed: dict[str, Any] = {}
    files: dict[str, dict] = {}

    for key, relative in DEFAULT_SOURCES.items():
        reader = _read_jsonl if relative.endswith(".jsonl") else _read_json
        value, raw = reader(root, relative)
        parsed[key] = value
        files[key] = {
            "path": relative,
            "bytes": len(raw),
            "sha256": hashlib.sha256(raw).hexdigest(),
            "format": "jsonl" if relative.endswith(".jsonl") else "json",
        }

    catalog = parsed["source_catalog"]
    snapshot = parsed["source_registry_snapshot"]
    delivery = parsed["delivery_registry"]
    evidence = parsed["app_evidence"]
    repo_resources = parsed["app_repository_resources"]

    catalog_rows = catalog.get("resources", [])
    evidence_ids = [str(row.get("evidence_id", "")) for row in evidence]
    resource_ids = [str(row.get("resource_id", "")) for row in repo_resources]
    catalog_ids = [str(row.get("id", "")) for row in catalog_rows]

    evidence_id_set = {value for value in evidence_ids if value}
    unresolved_evidence = []
    for row in repo_resources:
        for evidence_id in row.get("evidence_ids", []):
            if evidence_id not in evidence_id_set:
                unresolved_evidence.append({
                    "resource_id": row.get("resource_id"),
                    "evidence_id": evidence_id,
                })

    checks = [
        {"id": "source-catalog-unique-ids", "passed": not _duplicates(catalog_ids),
         "detail": f"{len(catalog_rows)} source catalog records"},
        {"id": "app-evidence-unique-ids", "passed": not _duplicates(evidence_ids),
         "detail": f"{len(evidence)} evidence records"},
        {"id": "app-resource-unique-ids", "passed": not _duplicates(resource_ids),
         "detail": f"{len(repo_resources)} repository-resource records"},
        {"id": "app-resource-evidence-links", "passed": not unresolved_evidence,
         "detail": f"{len(unresolved_evidence)} unresolved evidence references"},
        {"id": "delivery-registry-profiles-present", "passed": bool(delivery.get("profiles")),
         "detail": f"{len(delivery.get('profiles', []))} delivery profiles"},
        {"id": "delivery-registry-classes-present", "passed": bool(delivery.get("artifact_classes")),
         "detail": f"{len(delivery.get('artifact_classes', []))} artifact classes"},
    ]

    return {
        "report_type": "EKTA_READ_ONLY_AUTHORITY_AUDIT",
        "report_version": "0.1.0",
        "source_revision": source_revision,
        "canonical_write_performed": False,
        "network_access_performed": False,
        "sources": files,
        "inventory": {
            "source_catalog_records": len(catalog_rows),
            "source_registry_snapshot_records": snapshot.get("summary", {}).get("record_count"),
            "app_evidence_records": len(evidence),
            "app_repository_resource_records": len(repo_resources),
            "delivery_profiles": len(delivery.get("profiles", [])),
            "delivery_artifact_classes": len(delivery.get("artifact_classes", [])),
        },
        "checks": checks,
        "findings": {
            "duplicate_source_catalog_ids": _duplicates(catalog_ids),
            "duplicate_evidence_ids": _duplicates(evidence_ids),
            "duplicate_repository_resource_ids": _duplicates(resource_ids),
            "unresolved_evidence_references": unresolved_evidence,
        },
        "summary": {
            "passed": sum(1 for check in checks if check["passed"]),
            "failed": sum(1 for check in checks if not check["passed"]),
            "status": "PASS" if all(check["passed"] for check in checks) else "REVIEW_REQUIRED",
        },
        "limitations": [
            "This is a structural and referential audit, not a truth, license, security or freshness certification.",
            "The source-registry snapshot is inspected as a derived projection; its source authorities remain authoritative.",
            "Knowledge Intelligence and Delivery documents describe proposed or candidate capabilities; this audit does not assert that generalized runtimes exist.",
            "No canonical registry or source file is modified.",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--source-revision")
    parser.add_argument("--output", type=Path, help="Optional report path; canonical sources remain read-only.")
    args = parser.parse_args()
    try:
        report = audit_existing_authorities(args.root, args.source_revision)
    except (OSError, UnicodeDecodeError, json.JSONDecodeError, ValueError) as exc:
        parser.exit(2, f"ERROR: {exc}\n")
    rendered = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")
    return 0 if report["summary"]["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
