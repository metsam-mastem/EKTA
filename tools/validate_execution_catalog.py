"""Validate EKTA's machine-readable executable capability catalog.

This validator is intentionally read-only: it checks declarations and repository
paths but never imports or executes catalog targets.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

ENTRY_STATUSES = {"PROPOSED", "RESEARCHED", "IMPLEMENTED", "VERIFIED", "VALIDATED", "NOT_RUN", "BLOCKED", "DEPRECATED"}
VERIFICATION_STATUSES = {"PASS", "FAIL", "NOT RUN", "BLOCKED"}
INTERFACE_KINDS = {"python-module", "python-cli", "http-api", "shell-command", "manual-procedure", "hardware-procedure"}


def validate_catalog(root: Path, catalog_path: Path) -> dict[str, Any]:
    errors: list[dict[str, str]] = []
    try:
        payload = json.loads(catalog_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return {"status": "FAIL", "entry_count": 0, "errors": [
            {"code": "catalog_read_error", "message": str(exc)}
        ]}

    if not isinstance(payload, dict):
        return {"status": "FAIL", "entry_count": 0, "errors": [
            {"code": "invalid_catalog", "message": "Catalog root must be a JSON object"}
        ]}

    if not payload.get("catalog_version") or not payload.get("catalog_id"):
        errors.append({"code": "missing_catalog_identity", "message": "catalog_version and catalog_id are required"})

    entries = payload.get("entries")
    if not isinstance(entries, list):
        entries = []
        errors.append({"code": "invalid_entries", "message": "entries must be a JSON array"})

    seen: set[str] = set()
    for index, entry in enumerate(entries):
        prefix = f"entries[{index}]"
        if not isinstance(entry, dict):
            errors.append({"code": "invalid_entry", "message": f"{prefix} must be an object"})
            continue

        capability_id = entry.get("id")
        if not isinstance(capability_id, str) or not capability_id.strip():
            errors.append({"code": "missing_id", "message": f"{prefix}.id is required"})
        elif capability_id in seen:
            errors.append({"code": "duplicate_id", "message": f"Duplicate capability ID: {capability_id}"})
        else:
            seen.add(capability_id)

        for field in ("title", "implementation"):
            if not isinstance(entry.get(field), str) or not entry[field].strip():
                errors.append({"code": "missing_field", "message": f"{prefix}.{field} is required"})

        if entry.get("status") not in ENTRY_STATUSES:
            errors.append({"code": "invalid_status", "message": f"{prefix}.status is not an allowed lifecycle status"})

        implementation = entry.get("implementation")
        if isinstance(implementation, str) and implementation.strip():
            candidate = (root / implementation).resolve()
            if not candidate.is_relative_to(root.resolve()):
                errors.append({"code": "unsafe_path", "message": f"{prefix}.implementation escapes repository root"})
            elif not candidate.is_file():
                errors.append({"code": "missing_implementation", "message": f"Implementation file not found: {implementation}"})

        interface = entry.get("interface")
        if not isinstance(interface, dict) or interface.get("kind") not in INTERFACE_KINDS:
            errors.append({"code": "invalid_interface", "message": f"{prefix}.interface.kind is missing or unsupported"})
        elif not isinstance(interface.get("target"), str) or not interface["target"].strip():
            errors.append({"code": "missing_interface_target", "message": f"{prefix}.interface.target is required"})

        verification = entry.get("verification")
        if not isinstance(verification, dict) or verification.get("status") not in VERIFICATION_STATUSES:
            errors.append({"code": "invalid_verification", "message": f"{prefix}.verification.status is missing or unsupported"})
        elif not isinstance(verification.get("evidence"), list):
            errors.append({"code": "invalid_evidence", "message": f"{prefix}.verification.evidence must be an array"})

    return {
        "status": "PASS" if not errors else "FAIL",
        "catalog_id": payload.get("catalog_id"),
        "catalog_version": payload.get("catalog_version"),
        "entry_count": len(entries),
        "validated_entry_count": len(seen),
        "errors": errors,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate EKTA executable capability declarations")
    parser.add_argument("--root", type=Path, default=Path.cwd(), help="EKTA repository root")
    parser.add_argument("--catalog", type=Path, default=Path("execution-lab/execution-capabilities.json"))
    args = parser.parse_args()
    root = args.root.resolve()
    catalog_path = args.catalog if args.catalog.is_absolute() else root / args.catalog
    result = validate_catalog(root, catalog_path)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
