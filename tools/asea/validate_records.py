#!/usr/bin/env python3
"""Validate ASEA example records against their versioned JSON Schemas."""
from __future__ import annotations

import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[2]
SCHEMA_DIR = ROOT / "schemas" / "asea"
EXAMPLE_DIR = ROOT / "docs" / "APPLIED_SYSTEMS_ENGINEERING_ATLAS" / "examples"
SCHEMA_BY_TYPE = {
    "SystemCase": "system-case.schema.json",
    "InterfaceContract": "interface-contract.schema.json",
    "VerificationRecord": "verification-record.schema.json",
}


def validate() -> list[str]:
    errors: list[str] = []
    schemas = {}
    for record_type, filename in SCHEMA_BY_TYPE.items():
        path = SCHEMA_DIR / filename
        try:
            schema = json.loads(path.read_text(encoding="utf-8"))
            Draft202012Validator.check_schema(schema)
            schemas[record_type] = Draft202012Validator(schema, format_checker=FormatChecker())
        except (OSError, json.JSONDecodeError, ValueError) as exc:
            errors.append(f"{path.relative_to(ROOT)}: invalid schema: {exc}")

    for path in sorted(EXAMPLE_DIR.glob("*.json")):
        try:
            record = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"{path.relative_to(ROOT)}: invalid JSON: {exc}")
            continue
        record_type = record.get("record_type") if isinstance(record, dict) else None
        validator = schemas.get(record_type)
        if validator is None:
            errors.append(f"{path.relative_to(ROOT)}: unknown or missing record_type {record_type!r}")
            continue
        for issue in sorted(validator.iter_errors(record), key=lambda item: list(item.path)):
            location = ".".join(str(part) for part in issue.path) or "record"
            errors.append(f"{path.relative_to(ROOT)}: schema error at {location}: {issue.message}")

    return errors


if __name__ == "__main__":
    problems = validate()
    if problems:
        print("\n".join(f"ERROR: {problem}" for problem in problems))
        sys.exit(1)
    print("PASS: ASEA schemas and example records are valid")
