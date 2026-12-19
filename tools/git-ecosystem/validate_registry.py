#!/usr/bin/env python3
"""Dependency-free structural validator for EKTA registry and JSON manifests."""
from __future__ import annotations
import argparse
import json
import re
from pathlib import Path

KINDS = {"application","service","library","engine","framework","agent","firmware",
         "hardware-design","dataset","knowledge-base","research","tool","platform",
         "meta","project","unclassified","knowledge-platform"}
LIFECYCLES = {"proposed","active","maintenance","deprecated","archived","review"}
MATURITIES = {"concept","design","experimental","implemented","verified","production","existing","unknown"}

def valid_id(value):
    return isinstance(value, str) and value.startswith("ekta.") and bool(re.fullmatch(r"[a-z0-9][a-z0-9.-]+", value[5:]))

def valid_repo(value):
    if not isinstance(value, str) or value.count("/") != 1:
        return False
    owner, name = value.split("/", 1)
    return bool(owner and name and re.fullmatch(r"[A-Za-z0-9_.-]+", owner) and re.fullmatch(r"[A-Za-z0-9_.-]+", name))

def parse_registry(path):
    records, current = [], None
    for line_no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        stripped = line.strip()
        if stripped.startswith("- id:"):
            if current is not None:
                records.append(current)
            value = stripped.split(":", 1)[1].strip().strip('"').strip("'")
            current = {"id": value, "_line": line_no}
        elif current is not None and ":" in stripped:
            key, value = stripped.split(":", 1)
            key, value = key.strip(), value.strip()
            if key in {"name","repository","kind","lifecycle","maturity","manifest_status"}:
                value = value.strip('"').strip("'")
                current[key] = None if value in {"null","~"} else value
    if current is not None:
        records.append(current)
    return records

def validate_registry(path):
    errors, records = [], parse_registry(path)
    if not records:
        return ["registry has no records"]
    seen_ids, seen_repos = set(), set()
    for record in records:
        prefix = f"line {record['_line']} ({record.get('id','?')})"
        for key in ("id","name","repository","kind","lifecycle","maturity","manifest_status"):
            if key not in record:
                errors.append(f"{prefix}: missing {key}")
        rid, repo = record.get("id"), record.get("repository")
        if not valid_id(rid):
            errors.append(f"{prefix}: invalid id")
        if rid in seen_ids:
            errors.append(f"{prefix}: duplicate id {rid}")
        seen_ids.add(rid)
        if repo is not None:
            if not valid_repo(repo):
                errors.append(f"{prefix}: invalid repository {repo}")
            if repo in seen_repos:
                errors.append(f"{prefix}: duplicate repository {repo}")
            seen_repos.add(repo)
        if record.get("kind") not in KINDS:
            errors.append(f"{prefix}: unsupported kind")
        if record.get("lifecycle") not in LIFECYCLES:
            errors.append(f"{prefix}: unsupported lifecycle")
        if record.get("maturity") not in MATURITIES:
            errors.append(f"{prefix}: unsupported maturity")
    return errors

def validate_manifest(path):
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"cannot read JSON manifest: {exc}"]
    errors = []
    required = {"schema_version","id","name","kind","lifecycle","maturity","ownership","interfaces","dependencies"}
    missing = required - data.keys() if isinstance(data, dict) else required
    if missing:
        errors.append("missing required fields: " + ", ".join(sorted(missing)))
    if not isinstance(data, dict):
        return errors
    if data.get("schema_version") != "1.0":
        errors.append("schema_version must be 1.0")
    if not valid_id(data.get("id")):
        errors.append("id is invalid")
    if not isinstance(data.get("name"), str) or len(data["name"]) < 2:
        errors.append("name must contain at least 2 characters")
    if data.get("kind") not in KINDS - {"project","unclassified","knowledge-platform"}:
        errors.append("kind is unsupported")
    if data.get("lifecycle") not in {"proposed","active","maintenance","deprecated","archived"}:
        errors.append("lifecycle is unsupported")
    if data.get("maturity") not in {"concept","design","experimental","implemented","verified","production"}:
        errors.append("maturity is unsupported")
    owner = data.get("ownership")
    if not isinstance(owner, dict) or not isinstance(owner.get("team_or_owner"), str) or not owner["team_or_owner"].strip():
        errors.append("ownership.team_or_owner is required")
    if not isinstance(data.get("interfaces"), list):
        errors.append("interfaces must be an array")
    if not isinstance(data.get("dependencies"), list):
        errors.append("dependencies must be an array")
    if data.get("repository") is not None and not valid_repo(data["repository"]):
        errors.append("repository must be owner/name")
    return errors

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    for command in ("registry","manifest"):
        child = sub.add_parser(command)
        child.add_argument("path", type=Path)
    args = parser.parse_args()
    errors = validate_registry(args.path) if args.command == "registry" else validate_manifest(args.path)
    if errors:
        print("\\n".join(f"ERROR: {error}" for error in errors))
        return 1
    print(f"OK: {args.command} validation passed ({args.path})")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
