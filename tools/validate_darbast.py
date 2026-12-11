#!/usr/bin/env python3
"""Validate DARBAST Context Frame examples against schema and temporal invariants."""
from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

import jsonschema

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "schemas" / "darbast-context-frame.schema.json"
DEFAULT_EXAMPLES = ROOT / "examples" / "darbast"


def _parse_aware(value: Any, field: str, findings: list[str]) -> datetime | None:
    if not isinstance(value, str) or not value.strip():
        findings.append(f"{field} must be a non-empty ISO 8601 timestamp")
        return None
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        findings.append(f"{field} must be a valid ISO 8601 timestamp")
        return None
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        findings.append(f"{field} must include a timezone offset")
        return None
    return parsed


def validate_frame(frame: dict[str, Any]) -> list[str]:
    """Return deterministic cross-field findings for a parsed Context Frame."""
    findings: list[str] = []
    if not isinstance(frame, dict):
        return ["context frame must be an object"]
    dimensions = frame.get("dimensions")
    temporal = dimensions.get("temporal") if isinstance(dimensions, dict) else None
    if not isinstance(temporal, dict):
        return ["dimensions.temporal must be an object"]
    start = _parse_aware(temporal.get("valid_from"), "valid_from", findings)
    recorded = _parse_aware(temporal.get("recorded_at"), "recorded_at", findings)
    end_value = temporal.get("valid_to")
    end = _parse_aware(end_value, "valid_to", findings) if end_value is not None else None
    if start is not None and end is not None and end <= start:
        findings.append("valid_to must be later than valid_from")
    if recorded is not None and start is not None and recorded < start:
        # Record time and valid time are independent axes; this is not necessarily invalid.
        # Intentionally no ordering constraint is imposed.
        pass
    return findings


def validate_path(path: Path, schema: dict[str, Any]) -> list[str]:
    try:
        frame = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"LOAD_ERROR: {exc}"]
    validator = jsonschema.Draft202012Validator(
        schema, format_checker=jsonschema.FormatChecker()
    )
    findings = [
        f"SCHEMA {error.json_path}: {error.message}"
        for error in validator.iter_errors(frame)
    ]
    findings.extend(f"SEMANTIC: {item}" for item in validate_frame(frame))
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="*", type=Path, help="Context Frame JSON paths")
    args = parser.parse_args()
    paths = args.paths or sorted(DEFAULT_EXAMPLES.glob("*.json"))
    if not paths:
        print("BLOCKED: no DARBAST Context Frame examples found")
        return 2
    try:
        schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
        jsonschema.Draft202012Validator.check_schema(schema)
    except (OSError, json.JSONDecodeError, jsonschema.SchemaError) as exc:
        print(f"SCHEMA_ERROR: {exc}")
        return 2
    failed = False
    for path in paths:
        findings = validate_path(path, schema)
        if findings:
            failed = True
            print(f"FAIL: {path}")
            for finding in findings:
                print(f"  - {finding}")
        else:
            print(f"PASS: {path}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
