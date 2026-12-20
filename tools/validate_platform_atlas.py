#!/usr/bin/env python3
"""Validate GPCA seed catalogs using Python's standard library only."""
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "catalogs" / "platform-ecosystem"


def load(name):
    with (BASE / name).open(encoding="utf-8") as handle:
        return json.load(handle)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate():
    platforms = load("platforms.json")["records"]
    communities = load("communities.json")["records"]
    sources = load("sources.json")["records"]
    connectors = load("connectors.json")["records"]
    opportunities = load("opportunities.json")["records"]
    source_ids = {item["source_id"] for item in sources}
    platform_ids = [item["platform_id"] for item in platforms]
    community_ids = [item["community_id"] for item in communities]
    connector_ids = [item["connector_id"] for item in connectors]
    opportunity_ids = [item["opportunity_id"] for item in opportunities]

    for label, values in (("platform", platform_ids), ("community", community_ids),
                          ("connector", connector_ids), ("opportunity", opportunity_ids)):
        require(len(values) == len(set(values)), "duplicate " + label + " IDs")

    def valid_url(value):
        parsed = urlparse(value)
        return parsed.scheme == "https" and bool(parsed.netloc)

    for item in platforms:
        require(re.fullmatch(r"GPCA-PLT-\d{4}", item["platform_id"]) is not None, "invalid platform ID")
        require(valid_url(item["canonical_url"]), "invalid platform URL: " + item["name"])
        require(bool(item["domain"]), "missing platform domain: " + item["name"])
        require(set(item.get("source_ids", [])).issubset(source_ids), "unknown source reference: " + item["name"])

    for item in communities:
        require(re.fullmatch(r"GPCA-COM-\d{4}", item["community_id"]) is not None, "invalid community ID")
        require(valid_url(item["canonical_url"]), "invalid community URL: " + item["name"])
        require(set(item.get("source_ids", [])).issubset(source_ids), "unknown source reference: " + item["name"])

    platform_id_set = set(platform_ids)
    for item in connectors:
        require(re.fullmatch(r"GPCA-CON-\d{4}", item["connector_id"]) is not None, "invalid connector ID")
        require(item["platform_id"] in platform_id_set, "unknown connector platform: " + item["connector_id"])
        require(valid_url(item["documentation_url"]), "invalid connector documentation URL: " + item["connector_id"])
        require(item["access_mode"] == "READ_ONLY", "non-read-only seed connector: " + item["connector_id"])

    return {"platforms": len(platforms), "communities": len(communities),
            "sources": len(sources), "connectors": len(connectors),
            "opportunities": len(opportunities), "status": "PASS"}


if __name__ == "__main__":
    try:
        print(json.dumps(validate(), ensure_ascii=False, indent=2))
    except Exception as exc:
        print("VALIDATION_FAIL: " + str(exc), file=sys.stderr)
        raise SystemExit(1)
