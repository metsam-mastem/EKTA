#!/usr/bin/env python3
"""Validate a SHEED-FORGE job manifest against the repository schema."""
from __future__ import annotations
import argparse
import json
import re
import sys
from pathlib import Path
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "schemas" / "sheed-forge-job.schema.json"
ALLOWED_MANIFEST_ROOT = (ROOT / "projects" / "sheed-forge" / "manifests").resolve()

def validate_manifest(path: Path) -> list[str]:
    resolved = path.resolve()
    if ALLOWED_MANIFEST_ROOT not in resolved.parents:
        return ["manifest path must be inside projects/sheed-forge/manifests"]
    try:
        manifest = json.loads(resolved.read_text(encoding="utf-8"))
        schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"cannot read manifest/schema: {exc}"]
    errors = sorted(Draft202012Validator(schema).iter_errors(manifest),
                    key=lambda e: list(map(str, e.absolute_path)))
    messages = []
    for error in errors:
        loc = ".".join(str(x) for x in error.absolute_path) or "$"
        messages.append(f"{loc}: {error.message}")
    if not errors:
        job_id = manifest.get("job_id", "")
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{2,63}", job_id):
            messages.append("job_id contains unsafe characters")
    return messages

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", required=True, type=Path)
    args = parser.parse_args()
    errors = validate_manifest(args.manifest)
    if errors:
        for error in errors:
            print(f"FAIL: {error}", file=sys.stderr)
        return 1
    print(f"PASS: {args.manifest} matches SHEED-FORGE schema 1.0.0")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
