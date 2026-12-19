#!/usr/bin/env python3
"""Dependency-free structural validator for EKTA registry and JSON manifests."""
from __future__ import annotations
import argparse
import json
import re
import sys
from pathlib import Path

REPO_RE = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")
ID_RE = re.compile(r"^ekta\.[a-z0-9][a-z0-9.-]+$")
KINDS = {"application","service","library","engine","framework","agent","firmware","hardware-design","dataset","knowledge-base","research","tool","platform","meta","project","unclassified","knowledge-platform"}
LIFECYCLES = {"proposed","active","maintenance","deprecated","archived","review"}
MATURITIES = {"concept","design","experimental","implemented","verified","production","existing","unknown"}

def parse_registry(path: Path):
    records, current = [], None
    for line_no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        m = re.match(r'^\\s+- id:\\s*["\']?([^"\']+)["\']?\\s*$', line)
        if m:
            if current: records.append(current)
            current = {"id": m.group(1).strip(), "_line": line_no}
            continue
        if current:
            m = re.match(r'^\\s+(name|repository|kind|lifecycle|maturity|manifest_status):\\s*(.*?)\\s*$', line)
            if m:
                value = m.group(2).strip().strip('"').strip("'")
                current[m.group(1)] = None if value in {"null", "~"} else value
    if current: records.append(current)
    return records

def validate_registry(path: Path):
    errors, records = [], parse_registry(path)
    if not records: return ["registry has no records"]
    seen_ids, seen_repos = set(), set()
    for r in records:
        prefix = f"line {r['_line']} ({r.get('id','?')})"
        for key in ("id","name","repository","kind","lifecycle","maturity","manifest_status"):
            if key not in r: errors.append(f"{prefix}: missing {key}")
        rid, repo = r.get("id"), r.get("repository")
        if rid and not ID_RE.fullmatch(rid): errors.append(f"{prefix}: invalid id")
        if rid in seen_ids: errors.append(f"{prefix}: duplicate id {rid}")
        seen_ids.add(rid)
        if repo is not None:
            if not REPO_RE.fullmatch(repo): errors.append(f"{prefix}: invalid repository {repo}")
            if repo in seen_repos: errors.append(f"{prefix}: duplicate repository {repo}")
            seen_repos.add(repo)
        if r.get("kind") not in KINDS: errors.append(f"{prefix}: unsupported kind")
        if r.get("lifecycle") not in LIFECYCLES: errors.append(f"{prefix}: unsupported lifecycle")
        if r.get("maturity") not in MATURITIES: errors.append(f"{prefix}: unsupported maturity")
    return errors

def validate_manifest(path: Path):
    errors=[]
    try: data=json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc: return [f"cannot read JSON manifest: {exc}"]
    required={"schema_version","id","name","kind","lifecycle","maturity","ownership","interfaces","dependencies"}
    missing=required-data.keys()
    if missing: errors.append("missing required fields: "+", ".join(sorted(missing)))
    if data.get("schema_version")!="1.0": errors.append("schema_version must be 1.0")
    if not isinstance(data.get("id"),str) or not ID_RE.fullmatch(data["id"]): errors.append("id is invalid")
    if not isinstance(data.get("name"),str) or len(data["name"])<2: errors.append("name must contain at least 2 characters")
    if data.get("kind") not in KINDS-{"project","unclassified"}: errors.append("kind is unsupported")
    if data.get("lifecycle") not in {"proposed","active","maintenance","deprecated","archived"}: errors.append("lifecycle is unsupported")
    if data.get("maturity") not in {"concept","design","experimental","implemented","verified","production"}: errors.append("maturity is unsupported")
    own=data.get("ownership")
    if not isinstance(own,dict) or not isinstance(own.get("team_or_owner"),str) or not own["team_or_owner"].strip(): errors.append("ownership.team_or_owner is required")
    if not isinstance(data.get("interfaces"),list): errors.append("interfaces must be an array")
    if not isinstance(data.get("dependencies"),list): errors.append("dependencies must be an array")
    repo=data.get("repository")
    if repo is not None and (not isinstance(repo,str) or not REPO_RE.fullmatch(repo)): errors.append("repository must be owner/name")
    return errors

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest="command",required=True)
    for command in ("registry","manifest"):
        p=sub.add_parser(command); p.add_argument("path",type=Path)
    args=parser.parse_args()
    errors=validate_registry(args.path) if args.command=="registry" else validate_manifest(args.path)
    if errors:
        print("\\n".join(f"ERROR: {e}" for e in errors)); return 1
    print(f"OK: {args.command} validation passed ({args.path})"); return 0
if __name__=="__main__": raise SystemExit(main())
