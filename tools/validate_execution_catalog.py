"""Validate executable capabilities and their links to canonical processing engines.

This validator is read-only. It never imports or executes declared targets.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import yaml
from jsonschema import Draft202012Validator, SchemaError

ENTRY_STATUSES = {"PROPOSED", "RESEARCHED", "IMPLEMENTED", "VERIFIED", "VALIDATED", "NOT_RUN", "BLOCKED", "DEPRECATED"}
VERIFICATION_STATUSES = {"PASS", "FAIL", "NOT RUN", "BLOCKED"}
INTERFACE_KINDS = {"python-module", "python-cli", "http-api", "shell-command", "manual-procedure", "hardware-procedure"}


def _load_json(path: Path, code: str) -> tuple[Any | None, dict[str, str] | None]:
    try:
        return json.loads(path.read_text(encoding="utf-8")), None
    except (OSError, json.JSONDecodeError) as exc:
        return None, {"code": code, "message": str(exc)}


def validate_catalog(root: Path, catalog_path: Path) -> dict[str, Any]:
    root = root.resolve()
    errors: list[dict[str, str]] = []
    schema, failure = _load_json(root / "schemas" / "execution-capability-catalog.schema.json", "schema_read_error")
    if failure:
        return {"status": "FAIL", "entry_count": 0, "errors": [failure]}
    try:
        Draft202012Validator.check_schema(schema)
    except SchemaError as exc:
        return {"status": "FAIL", "entry_count": 0, "errors": [
            {"code": "schema_read_error", "message": str(exc)}
        ]}

    payload, failure = _load_json(catalog_path, "catalog_read_error")
    if failure:
        return {"status": "FAIL", "entry_count": 0, "errors": [failure]}
    if not isinstance(payload, dict):
        return {"status": "FAIL", "entry_count": 0, "errors": [
            {"code": "invalid_catalog", "message": "Catalog root must be a JSON object"}
        ]}

    for error in sorted(Draft202012Validator(schema).iter_errors(payload), key=lambda item: list(item.absolute_path)):
        location = ".".join(str(part) for part in error.absolute_path) or "$"
        errors.append({"code": "schema_validation", "message": f"{location}: {error.message}"})

    registry_path = root / "orchestration" / "processing-engines.yml"
    try:
        engine_payload = yaml.safe_load(registry_path.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError) as exc:
        return {"status": "FAIL", "entry_count": len(payload.get("entries", [])), "errors": [
            *errors, {"code": "processing_registry_read_error", "message": str(exc)}
        ]}
    raw_engines = engine_payload.get("engines", []) if isinstance(engine_payload, dict) else []
    engines = {
        engine.get("engine_id"): engine
        for engine in raw_engines
        if isinstance(engine, dict) and isinstance(engine.get("engine_id"), str)
    }

    entries = payload.get("entries")
    if not isinstance(entries, list):
        entries = []
        errors.append({"code": "invalid_entries", "message": "entries must be a JSON array"})

    seen: set[str] = set()
    mapped_count = 0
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
            if not candidate.is_relative_to(root):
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

        engine_ids = entry.get("processing_engine_ids", [])
        if not isinstance(engine_ids, list):
            continue
        if engine_ids:
            mapped_count += 1
        for engine_id in engine_ids:
            engine = engines.get(engine_id)
            if engine is None:
                errors.append({"code": "unknown_processing_engine", "message": f"{prefix} references undeclared processing engine: {engine_id}"})
                continue
            implementation_record = engine.get("implementation", {})
            if implementation_record.get("status") == "NOT_IMPLEMENTED":
                errors.append({"code": "unimplemented_processing_engine", "message": f"{prefix} references unimplemented engine: {engine_id}"})
                continue
            modules = implementation_record.get("modules", [])
            if not isinstance(implementation, str) or implementation not in modules:
                errors.append({
                    "code": "implementation_mapping_mismatch",
                    "message": f"{prefix} implementation {implementation!r} is not declared by processing engine {engine_id}",
                })

    return {
        "status": "PASS" if not errors else "FAIL",
        "catalog_id": payload.get("catalog_id"),
        "catalog_version": payload.get("catalog_version"),
        "entry_count": len(entries),
        "validated_entry_count": len(seen),
        "mapped_entry_count": mapped_count,
        "unmapped_entry_ids": [
            entry.get("id") for entry in entries
            if isinstance(entry, dict) and not entry.get("processing_engine_ids")
        ],
        "processing_engine_count": len(engines),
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
