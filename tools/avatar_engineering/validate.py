#!/usr/bin/env python3
"""Validate EKTA AI Avatar metadata and derived registry consistency (stdlib only)."""
from __future__ import annotations
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
REQUIRED_SOURCES = {
    "liveportrait", "sadtalker", "musetalk", "wav2lip", "ani-portrait",
    "livetalking", "open-avatar-chat", "echomimic", "echomimic-v2", "video-retalking",
}


def read_json(relative: str):
    path = ROOT / relative
    if not path.is_file() or path.is_symlink():
        raise ValueError(f"missing or unsafe file: {relative}")
    return json.loads(path.read_text(encoding="utf-8"))


def validate() -> list[str]:
    checks = []
    catalog = read_json("SOURCE/registry/catalog.json")
    resources = catalog.get("resources")
    if not isinstance(resources, list):
        raise ValueError("SOURCE catalog resources must be an array")
    ids = [item.get("id") for item in resources]
    if len(ids) != len(set(ids)):
        raise ValueError("duplicate SOURCE catalog IDs")
    if catalog.get("count") != len(resources):
        raise ValueError("SOURCE catalog count does not match resource count")
    missing = REQUIRED_SOURCES - set(ids)
    if missing:
        raise ValueError(f"missing avatar sources: {sorted(missing)}")
    checks.append(f"PASS SOURCE catalog: {len(resources)} unique records; 10 avatar sources present")

    snapshot = read_json("SOURCE/registry/resource-registry.snapshot.json")
    snapshot_source_ids = {
        record.get("source_id") for record in snapshot.get("records", [])
        if record.get("authority") == "SOURCE_CATALOG"
    }
    if snapshot_source_ids != set(ids):
        raise ValueError("resource snapshot SOURCE IDs do not match canonical catalog")
    summary = snapshot.get("summary", {})
    if summary.get("source_catalog_actual_count") != len(resources):
        raise ValueError("resource snapshot source count is stale")
    if summary.get("record_count") != len(snapshot.get("records", [])):
        raise ValueError("resource snapshot record_count is stale")
    checks.append(f"PASS resource projection: {len(snapshot.get('records', []))} records; SOURCE authority synchronized")

    atlases = read_json("registry/atlases.json")
    entry = next((x for x in atlases.get("entries", []) if x.get("atlas_id") == "EKTA-ATL-000013"), None)
    if not entry:
        raise ValueError("AI Avatar atlas entry EKTA-ATL-000013 is missing")
    if not (ROOT / entry["entry_document"]).is_file():
        raise ValueError("AI Avatar atlas entry document is missing")
    checks.append("PASS atlas registry: EKTA-ATL-000013 resolves to its entry document")

    profile_data = read_json("data/avatar/platform-profiles.json")
    profile_ids = [p.get("profile_id") for p in profile_data.get("profiles", [])]
    if len(profile_ids) != len(set(profile_ids)):
        raise ValueError("duplicate avatar profile IDs")
    for profile in profile_data.get("profiles", []):
        if not isinstance(profile.get("width"), int) or not isinstance(profile.get("height"), int):
            raise ValueError(f"invalid canvas dimensions: {profile.get('profile_id')}")
        if profile["width"] < 1 or profile["height"] < 1:
            raise ValueError(f"non-positive canvas dimensions: {profile.get('profile_id')}")
    for path in (
        "schemas/avatar-brief.schema.json",
        "schemas/avatar-prompt-plan.schema.json",
        "schemas/avatar-engine-profile.schema.json",
    ):
        read_json(path)
    checks.append(f"PASS schemas and canvas profiles: 3 schemas; {len(profile_ids)} unique profiles")

    from tools.avatar_engineering.prompt_compiler import compile_prompt, validate_brief
    example = read_json("examples/avatar/brief.json")
    validate_brief(example)
    plan = compile_prompt(example)
    if plan["execution"]["performed"] is not False or len(plan["variants"]) != example["variations"]:
        raise ValueError("prompt compiler output contract failed")
    checks.append("PASS CPU planner smoke test: valid example, bounded variations, PLAN_ONLY")
    return checks


def main() -> int:
    try:
        for item in validate():
            print(item)
    except Exception as exc:
        print(f"FAIL {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
