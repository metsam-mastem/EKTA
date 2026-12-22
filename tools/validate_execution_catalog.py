"""Validate EKTA's machine-readable executable capability catalog.

This validator is read-only: it validates declarations and repository paths but
never imports or executes catalog targets.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import yaml
from jsonschema import Draft202012Validator

ENTRY_STATUSES = {"PROPOSED", "RESEARCHED", "IMPLEMENTED", "VERIFIED", "VALIDATED", "NOT_RUN", "BLOCKED", "DEPRECATED"}
VERIFICATION_STATUSES = {"PASS", "FAIL", "NOT RUN", "BLOCKED"}
INTERFACE_KINDS = {"python-module", "python-cli", "http-api", "shell-command", "manual-procedure", "hardware-procedure"}
MAPPING_STATUSES = {"MAPPED", "PARTIAL", "UNMAPPED"}
WRITE_MODES = {"local-file-write", "local-project-write"}


def _load_taxonomy_ids(root: Path) -> tuple[set[str], set[str]]:
    domains = yaml.safe_load((root / "taxonomy" / "domains.yml").read_text(encoding="utf-8"))
    territories = yaml.safe_load((root / "taxonomy" / "territories.yml").read_text(encoding="utf-8"))
    domain_ids = {item["id"] for item in domains.get("domains", []) if isinstance(item, dict) and isinstance(item.get("id"), str)}
    territory_ids = {item["id"] for item in territories.get("territories", []) if isinstance(item, dict) and isinstance(item.get("id"), str)}
    return domain_ids, territory_ids


def validate_catalog(root: Path, catalog_path: Path) -> dict[str, Any]:
    errors: list[dict[str, str]] = []
    try:
        payload = json.loads(catalog_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return {"status": "FAIL", "entry_count": 0, "errors": [{"code": "catalog_read_error", "message": str(exc)}]}

    if not isinstance(payload, dict):
        return {"status": "FAIL", "entry_count": 0, "errors": [{"code": "invalid_catalog", "message": "Catalog root must be a JSON object"}]}

    schema_path = root / "schemas" / "execution-capability-catalog.schema.json"
    try:
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
        schema_validator = Draft202012Validator(schema, format_checker=Draft202012Validator.FORMAT_CHECKER)
        for error in schema_validator.iter_errors(payload):
            location = "/".join(str(part) for part in error.absolute_path) or "$"
            errors.append({"code": "schema_validation", "message": f"{location}: {error.message}"})
    except Exception as exc:
        errors.append({"code": "schema_load_error", "message": str(exc)})

    try:
        canonical_domain_ids, canonical_territory_ids = _load_taxonomy_ids(root)
    except (OSError, yaml.YAMLError, KeyError, TypeError) as exc:
        canonical_domain_ids, canonical_territory_ids = set(), set()
        errors.append({"code": "taxonomy_load_error", "message": str(exc)})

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

        mapped_domains = entry.get("canonical_domain_ids", [])
        mapped_territories = entry.get("canonical_territory_ids", [])
        mapping_status = entry.get("mapping_status")
        unmapped_scope = entry.get("unmapped_scope", [])
        if not isinstance(mapped_domains, list) or not isinstance(mapped_territories, list) or not isinstance(unmapped_scope, list):
            errors.append({"code": "invalid_taxonomy_mapping", "message": f"{prefix} taxonomy mappings and unmapped_scope must be arrays"})
            mapped_domains, mapped_territories, unmapped_scope = [], [], []
        mapped_domains = [value for value in mapped_domains if isinstance(value, str)]
        mapped_territories = [value for value in mapped_territories if isinstance(value, str)]
        unknown_domains = sorted(set(mapped_domains) - canonical_domain_ids)
        unknown_territories = sorted(set(mapped_territories) - canonical_territory_ids)
        if unknown_domains:
            errors.append({"code": "unknown_canonical_domain", "message": f"{prefix} unknown canonical domain IDs: {unknown_domains}"})
        if unknown_territories:
            errors.append({"code": "unknown_canonical_territory", "message": f"{prefix} unknown canonical territory IDs: {unknown_territories}"})
        has_mapping = bool(mapped_domains or mapped_territories)
        if mapping_status not in MAPPING_STATUSES:
            errors.append({"code": "invalid_mapping_status", "message": f"{prefix}.mapping_status is not allowed"})
        elif mapping_status == "MAPPED" and (not has_mapping or unmapped_scope):
            errors.append({"code": "invalid_mapping_status", "message": f"{prefix} MAPPED requires canonical IDs and no unmapped_scope"})
        elif mapping_status == "PARTIAL" and (not has_mapping or not unmapped_scope):
            errors.append({"code": "invalid_mapping_status", "message": f"{prefix} PARTIAL requires canonical IDs and explicit unmapped_scope"})
        elif mapping_status == "UNMAPPED" and (has_mapping or not unmapped_scope):
            errors.append({"code": "invalid_mapping_status", "message": f"{prefix} UNMAPPED requires no canonical IDs and explicit unmapped_scope"})

        side_effects = entry.get("side_effects", [])
        execution_mode = entry.get("execution_mode")
        required_approval = entry.get("required_approval")
        if side_effects and required_approval is not True:
            errors.append({"code": "approval_required_for_side_effects", "message": f"{prefix} non-empty side_effects requires required_approval=true"})
        if execution_mode in WRITE_MODES and required_approval is not True:
            errors.append({"code": "approval_required_for_write_mode", "message": f"{prefix} {execution_mode} requires required_approval=true"})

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
