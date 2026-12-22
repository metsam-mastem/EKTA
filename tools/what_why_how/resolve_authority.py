"""Read-only typed resolver for existing EKTA authority records.

This adapter resolves IDs in existing source/evidence/resource authorities. It
never writes canonical records and does not infer relations between records.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any

AUTHORITY_PATHS = {
    "source": "SOURCE/registry/catalog.json",
    "evidence": "docs/APP_ATLAS/catalog/evidence.jsonl",
    "repository_resource": "docs/APP_ATLAS/catalog/repository-resources.jsonl",
}
ID_FIELDS = {
    "source": "id",
    "evidence": "evidence_id",
    "repository_resource": "resource_id",
}


def _load_records(root: Path, record_type: str) -> tuple[list[dict[str, Any]], str, str]:
    relative = AUTHORITY_PATHS[record_type]
    raw = (root / relative).read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if relative.endswith(".jsonl"):
        records = []
        for line_number, line in enumerate(raw.decode("utf-8").splitlines(), 1):
            if not line.strip():
                continue
            item = json.loads(line)
            if not isinstance(item, dict):
                raise ValueError(f"{relative}:{line_number}: expected object")
            records.append({**item, "_locator": {"line": line_number}})
    else:
        document = json.loads(raw.decode("utf-8"))
        values = document.get("resources", [])
        if not isinstance(values, list):
            raise ValueError(f"{relative}: resources must be an array")
        records = [
            {**item, "_locator": {"json_pointer": f"/resources/{index}"}}
            for index, item in enumerate(values) if isinstance(item, dict)
        ]
    return records, relative, digest


def resolve_authority(root: Path, record_type: str, canonical_id: str,
                      source_revision: str | None = None) -> dict[str, Any]:
    if record_type not in AUTHORITY_PATHS:
        raise ValueError(f"unsupported record_type: {record_type}")
    if not canonical_id or not canonical_id.strip():
        raise ValueError("canonical_id must be non-empty")

    records, path, digest = _load_records(root.resolve(), record_type)
    id_field = ID_FIELDS[record_type]
    matches = [row for row in records if str(row.get(id_field, "")) == canonical_id]
    status = "NOT_FOUND" if not matches else ("AMBIGUOUS" if len(matches) > 1 else "RESOLVED")
    result: dict[str, Any] = {
        "contract": "EKTA_TYPED_AUTHORITY_RESOLUTION",
        "contract_version": "0.1.0",
        "record_type": record_type,
        "canonical_id": canonical_id,
        "status": status,
        "match_count": len(matches),
        "source_revision": source_revision,
        "provenance": {
            "source_path": path,
            "content_sha256": digest,
            "locator": matches[0]["_locator"] if len(matches) == 1 else None,
        },
        "canonical_write_performed": False,
        "network_access_performed": False,
    }
    if status == "RESOLVED":
        record = {key: value for key, value in matches[0].items() if key != "_locator"}
        result["record"] = record
    elif status == "AMBIGUOUS":
        result["candidate_locators"] = [row["_locator"] for row in matches]
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--type", choices=sorted(AUTHORITY_PATHS), required=True)
    parser.add_argument("--id", required=True)
    parser.add_argument("--source-revision")
    args = parser.parse_args()
    try:
        result = resolve_authority(args.root, args.type, args.id, args.source_revision)
    except (OSError, UnicodeDecodeError, json.JSONDecodeError, ValueError) as exc:
        parser.exit(2, f"ERROR: {exc}\\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["status"] == "RESOLVED" else 1


if __name__ == "__main__":
    raise SystemExit(main())
