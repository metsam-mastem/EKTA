#!/usr/bin/env python3
"""Validate the YEKSOO Engineering Enablement capability registry (read-only)."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

import yaml
from jsonschema import Draft202012Validator, FormatChecker

SCHEMA_PATH = Path("schemas/engineering-enablement-registry.schema.json")
REGISTRY_PATH = Path("enablement/registry.yml")
_SHA_RE = re.compile(r"^[0-9a-f]{40}$")
_MATURITY_WITH_EVIDENCE = {"PARTIAL", "IMPLEMENTED", "VERIFIED", "ACCEPTED", "RELEASED"}


def _inside_root(root: Path, relative: str) -> tuple[bool, Path]:
    candidate = (root / relative).resolve()
    try:
        candidate.relative_to(root)
    except ValueError:
        return False, candidate
    return True, candidate


def validate_registry(repo_root: Path, registry_path: Path = REGISTRY_PATH) -> list[str]:
    """Return registry validation errors without mutating repository files."""
    root = repo_root.resolve()
    schema_file = root / SCHEMA_PATH
    source_file = root / registry_path
    if not schema_file.is_file():
        return [f"schema not found: {SCHEMA_PATH.as_posix()}"]
    if not source_file.is_file():
        return [f"registry not found: {registry_path.as_posix()}"]

    try:
        schema = json.loads(schema_file.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        return [f"invalid schema: {exc}"]
    try:
        data: Any = yaml.safe_load(source_file.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError) as exc:
        return [f"cannot read registry: {exc}"]

    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    errors: list[str] = []
    for issue in sorted(validator.iter_errors(data), key=lambda item: tuple(str(x) for x in item.absolute_path)):
        location = "/" + "/".join(str(part) for part in issue.absolute_path)
        errors.append(f"{location}: {issue.message}")
    if not isinstance(data, dict):
        return errors or ["registry root must be an object"]

    components = data.get("components", [])
    if not isinstance(components, list):
        return errors
    seen_ids: set[str] = set()
    for index, component in enumerate(components):
        if not isinstance(component, dict):
            continue
        component_id = component.get("id")
        if isinstance(component_id, str):
            if component_id in seen_ids:
                errors.append(f"/components/{index}/id: duplicate capability ID {component_id}")
            seen_ids.add(component_id)
        status = component.get("status")
        evidence = component.get("evidence", [])
        if isinstance(status, str) and status in _MATURITY_WITH_EVIDENCE and not evidence:
            errors.append(f"/components/{index}/evidence: {status} requires revision-bound evidence")

        paths = component.get("canonical_paths", [])
        if isinstance(paths, list):
            for path_index, relative in enumerate(paths):
                if not isinstance(relative, str):
                    continue
                contained, candidate = _inside_root(root, relative)
                if not contained:
                    errors.append(f"/components/{index}/canonical_paths/{path_index}: path escapes repository root")
                elif not candidate.is_file():
                    errors.append(f"/components/{index}/canonical_paths/{path_index}: file not found: {relative}")

        for evidence_index, item in enumerate(evidence if isinstance(evidence, list) else []):
            if not isinstance(item, dict):
                continue
            revision = item.get("revision")
            if not isinstance(revision, str) or not _SHA_RE.fullmatch(revision):
                errors.append(f"/components/{index}/evidence/{evidence_index}/revision: expected 40 lowercase hex characters")
            evidence_path = item.get("path")
            if isinstance(evidence_path, str):
                contained, candidate = _inside_root(root, evidence_path)
                if not contained:
                    errors.append(f"/components/{index}/evidence/{evidence_index}/path: path escapes repository root")
                elif not candidate.is_file():
                    errors.append(f"/components/{index}/evidence/{evidence_index}/path: file not found: {evidence_path}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd(), help="repository root (default: current directory)")
    parser.add_argument("--registry", type=Path, default=REGISTRY_PATH, help="registry path relative to repository root")
    args = parser.parse_args()
    errors = validate_registry(args.root, args.registry)
    if errors:
        print(f"YEKSOO enablement registry: FAIL ({len(errors)} issue(s))")
        for error in errors:
            print(f"- {error}")
        return 1
    print("YEKSOO enablement registry: PASS")
    print(f"Schema: {SCHEMA_PATH.as_posix()}")
    print(f"Registry: {args.registry.as_posix()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
