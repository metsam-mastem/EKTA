#!/usr/bin/env python3
"""Validate EKTA cross-cutting claim, evidence, traceability and fabric schemas."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import jsonschema

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_FILES = (
    "claim.schema.json",
    "evidence.schema.json",
    "traceability-link.schema.json",
    "engineering-fabric-participant.schema.json",
)


def validate() -> list[str]:
    errors: list[str] = []
    for filename in SCHEMA_FILES:
        path = ROOT / "schemas" / filename
        try:
            schema = json.loads(path.read_text(encoding="utf-8"))
            jsonschema.Draft202012Validator.check_schema(schema)
            if schema.get("$schema") != "https://json-schema.org/draft/2020-12/schema":
                errors.append(f"{path.relative_to(ROOT)}: unexpected JSON Schema dialect")
            if not schema.get("title"):
                errors.append(f"{path.relative_to(ROOT)}: missing schema title")
        except (OSError, json.JSONDecodeError, jsonschema.SchemaError) as exc:
            errors.append(f"{path.relative_to(ROOT)}: {exc}")
    return errors


if __name__ == "__main__":
    problems = validate()
    if problems:
        print("\n".join(f"ERROR: {problem}" for problem in problems))
        sys.exit(1)
    print(f"PASS: {len(SCHEMA_FILES)} EKTA cross-cutting schemas are valid Draft 2020-12 contracts")
