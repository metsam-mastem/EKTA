"""Audit implementation-path declarations in EKTA's canonical processing-engine catalog.

This check is read-only. It validates existing engine contracts and declared
module paths; it does not import, load, or execute any declared implementation.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import yaml
from jsonschema import Draft202012Validator, SchemaError


def validate_engine_implementations(root: Path) -> dict[str, Any]:
    root = root.resolve()
    schema_path = root / "schemas" / "processing-engine.schema.json"
    catalog_path = root / "orchestration" / "processing-engines.yml"
    errors: list[dict[str, str]] = []

    try:
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
    except (OSError, json.JSONDecodeError, SchemaError, ValueError) as exc:
        return {"status": "FAIL", "engine_count": 0, "errors": [
            {"code": "schema_error", "message": str(exc)}
        ]}

    try:
        catalog = yaml.safe_load(catalog_path.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError) as exc:
        return {"status": "FAIL", "engine_count": 0, "errors": [
            {"code": "catalog_read_error", "message": str(exc)}
        ]}

    if not isinstance(catalog, dict) or not isinstance(catalog.get("engines"), list):
        return {"status": "FAIL", "engine_count": 0, "errors": [
            {"code": "invalid_catalog", "message": "Canonical processing-engine catalog must contain an engines array"}
        ]}

    validator = Draft202012Validator(schema)
    engines = catalog["engines"]
    seen: set[str] = set()
    for index, engine in enumerate(engines):
        prefix = f"engines[{index}]"
        if not isinstance(engine, dict):
            errors.append({"code": "invalid_engine", "message": f"{prefix} must be an object"})
            continue

        for issue in validator.iter_errors(engine):
            errors.append({
                "code": "schema_validation",
                "message": f"{prefix}: {issue.message}",
            })

        engine_id = engine.get("engine_id")
        if isinstance(engine_id, str):
            if engine_id in seen:
                errors.append({"code": "duplicate_engine_id", "message": f"Duplicate engine ID: {engine_id}"})
            seen.add(engine_id)

        implementation = engine.get("implementation")
        if not isinstance(implementation, dict):
            continue
        implementation_status = implementation.get("status")
        modules = implementation.get("modules")
        if not isinstance(modules, list):
            continue

        if implementation_status == "NOT_IMPLEMENTED" and modules:
            errors.append({
                "code": "status_module_conflict",
                "message": f"{prefix}: NOT_IMPLEMENTED must not declare implementation modules",
            })
        if implementation_status in {"PARTIAL", "IMPLEMENTED"} and not modules:
            errors.append({
                "code": "missing_implementation_mapping",
                "message": f"{prefix}: {implementation_status} requires at least one implementation path",
            })

        for module_index, relative in enumerate(modules):
            location = f"{prefix}.implementation.modules[{module_index}]"
            if not isinstance(relative, str) or not relative.strip():
                errors.append({"code": "invalid_module_path", "message": f"{location} must be a non-empty path"})
                continue
            candidate_path = Path(relative)
            if candidate_path.is_absolute():
                errors.append({"code": "unsafe_module_path", "message": f"{location} must be repository-relative"})
                continue
            candidate = (root / candidate_path).resolve()
            if not candidate.is_relative_to(root):
                errors.append({"code": "unsafe_module_path", "message": f"{location} escapes repository root"})
            elif not candidate.is_file():
                errors.append({"code": "missing_module", "message": f"{location} does not exist: {relative}"})

    return {
        "status": "PASS" if not errors else "FAIL",
        "catalog_path": "orchestration/processing-engines.yml",
        "engine_count": len(engines),
        "validated_engine_count": len(seen),
        "errors": errors,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    result = validate_engine_implementations(args.root)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
