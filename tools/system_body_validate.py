#!/usr/bin/env python3
"""Validate the structural integrity of an EKTA SOMA Body Genome JSON file.

This standard-library validator checks core invariants. It is not a complete
JSON Schema implementation and does not prove semantic, security or runtime
compatibility.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

BODY_ID = re.compile(r"^[a-z0-9][a-z0-9._-]{2,127}$")
ORGAN_ID = re.compile(r"^[a-z0-9][a-z0-9._-]{1,127}$")
ORGAN_STATUSES = {"proposed", "specified", "implemented", "tested", "verified", "deprecated"}
BODY_KINDS = {"software", "ai", "hardware", "cyber_physical", "mechanical", "industrial", "business", "spatial", "system_of_systems", "other"}
LIFECYCLE_STAGES = {"design", "prototype", "verification", "release_candidate", "production", "commercial", "maintenance", "retired"}
COMPATIBILITY = {"compatible", "adapter_required", "conditional", "incompatible", "unknown"}


def validate_body(body: Any) -> list[str]:
    errors: list[str] = []
    if not isinstance(body, dict):
        return ["root: expected a JSON object"]

    required = ("schema_version", "identity", "mission", "boundary", "constitution", "organs", "connections", "lifecycle")
    for key in required:
        if key not in body:
            errors.append(f"root: missing required field '{key}'")
    if errors:
        return errors

    if body["schema_version"] != "0.1.0":
        errors.append("schema_version: expected '0.1.0'")

    identity = body["identity"]
    if not isinstance(identity, dict):
        errors.append("identity: expected an object")
        identity = {}
    for key in ("id", "name", "version", "kind"):
        if key not in identity:
            errors.append(f"identity: missing '{key}'")
    if "id" in identity and (not isinstance(identity["id"], str) or not BODY_ID.fullmatch(identity["id"])):
        errors.append("identity.id: invalid stable identifier")
    if "kind" in identity and (not isinstance(identity["kind"], str) or identity["kind"] not in BODY_KINDS):
        errors.append("identity.kind: unsupported body kind")

    if not isinstance(body["mission"], str) or not body["mission"].strip():
        errors.append("mission: expected a non-empty string")

    boundary = body["boundary"]
    if not isinstance(boundary, dict):
        errors.append("boundary: expected an object")
        boundary = {}
    for key in ("includes", "excludes", "external_interfaces"):
        if not isinstance(boundary.get(key), list):
            errors.append(f"boundary.{key}: expected an array")

    constitution = body["constitution"]
    if not isinstance(constitution, dict):
        errors.append("constitution: expected an object")
        constitution = {}
    for key in ("invariants", "policies"):
        if not isinstance(constitution.get(key), list):
            errors.append(f"constitution.{key}: expected an array")

    organs = body["organs"]
    if not isinstance(organs, list) or not organs:
        errors.append("organs: expected a non-empty array")
        organs = []
    organ_ids: set[str] = set()
    for index, organ in enumerate(organs):
        prefix = f"organs[{index}]"
        if not isinstance(organ, dict):
            errors.append(f"{prefix}: expected an object")
            continue
        for key in ("id", "name", "responsibility", "implementation", "status"):
            if key not in organ:
                errors.append(f"{prefix}: missing '{key}'")
        organ_id = organ.get("id")
        if not isinstance(organ_id, str) or not ORGAN_ID.fullmatch(organ_id):
            errors.append(f"{prefix}.id: invalid organ identifier")
        elif organ_id in organ_ids:
            errors.append(f"{prefix}.id: duplicate organ identifier '{organ_id}'")
        else:
            organ_ids.add(organ_id)
        if not isinstance(organ.get("status"), str) or organ.get("status") not in ORGAN_STATUSES:
            errors.append(f"{prefix}.status: unsupported status")

    connections = body["connections"]
    if not isinstance(connections, list):
        errors.append("connections: expected an array")
        connections = []
    connection_ids: set[str] = set()
    for index, connection in enumerate(connections):
        prefix = f"connections[{index}]"
        if not isinstance(connection, dict):
            errors.append(f"{prefix}: expected an object")
            continue
        for key in ("id", "from", "to", "mechanism", "contract"):
            if key not in connection:
                errors.append(f"{prefix}: missing '{key}'")
        cid = connection.get("id")
        if isinstance(cid, str):
            if cid in connection_ids:
                errors.append(f"{prefix}.id: duplicate connection identifier '{cid}'")
            connection_ids.add(cid)
        for endpoint in ("from", "to"):
            value = connection.get(endpoint)
            if not isinstance(value, str) or value not in organ_ids:
                errors.append(f"{prefix}.{endpoint}: unknown organ '{value}'")
        if "compatibility" in connection and (not isinstance(connection["compatibility"], str) or connection["compatibility"] not in COMPATIBILITY):
            errors.append(f"{prefix}.compatibility: unsupported compatibility state")

    lifecycle = body["lifecycle"]
    if not isinstance(lifecycle, dict):
        errors.append("lifecycle: expected an object")
        lifecycle = {}
    if not isinstance(lifecycle.get("stage"), str) or lifecycle.get("stage") not in LIFECYCLE_STAGES:
        errors.append("lifecycle.stage: unsupported lifecycle stage")
    if not isinstance(lifecycle.get("change_policy"), str) or not lifecycle["change_policy"].strip():
        errors.append("lifecycle.change_policy: expected a non-empty string")

    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path, help="Path to a Body Genome JSON manifest")
    args = parser.parse_args(argv)
    try:
        body = json.loads(args.manifest.read_text(encoding="utf-8"))
    except OSError as exc:
        print(f"ERROR: cannot read {args.manifest}: {exc}", file=sys.stderr)
        return 2
    except json.JSONDecodeError as exc:
        print(f"ERROR: invalid JSON at line {exc.lineno}, column {exc.colno}: {exc.msg}", file=sys.stderr)
        return 2

    errors = validate_body(body)
    if errors:
        print("SOMA Body Genome: FAIL")
        for error in errors:
            print(f"- {error}")
        return 1
    print("SOMA Body Genome: PASS (structural checks only)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
