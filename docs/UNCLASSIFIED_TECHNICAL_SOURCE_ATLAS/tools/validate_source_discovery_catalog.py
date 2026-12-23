#!/usr/bin/env python3
"""Offline structural validator for EKTA's public technical source discovery seed catalog.

This validator checks catalog shape and cross-references only. It does not access
remote sites or establish declassification, copyright, scientific validity, or
full-text availability.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "data" / "source-discovery-catalog.json"
UKA_FIELDS = {f"UKA-{i:02d}" for i in range(1, 21)}
ACCESS = {"PUBLIC_UNCLASSIFIED", "OFFICIALLY_DECLASSIFIED", "PUBLIC_RESEARCH",
          "PUBLIC_METADATA_ONLY", "MIXED_COLLECTION"}
API = {"AVAILABLE", "WEB_DISCOVERY", "UNKNOWN"}
FULL_TEXT = {"AVAILABLE", "MIXED_PUBLIC_AVAILABILITY", "METADATA_ONLY", "UNKNOWN"}
RIGHTS = {"ITEM_LEVEL_REVIEW", "PUBLIC_DOMAIN_WHERE_APPLICABLE",
          "OPEN_LICENSE_WHERE_DECLARED", "UNKNOWN"}


def validate(data: dict) -> list[str]:
    errors: list[str] = []
    required_top = {"catalog_id", "version", "created_on", "status", "authority",
                    "canonical_source_identity", "access_policy", "sources"}
    missing = required_top - set(data)
    if missing:
        errors.append(f"missing top-level keys: {sorted(missing)}")
    if data.get("catalog_id") != "EKTA-UNCLASSIFIED-SOURCE-DISCOVERY":
        errors.append("invalid catalog_id")
    if not re.fullmatch(r"\d+\.\d+\.\d+", str(data.get("version", ""))):
        errors.append("invalid semantic version")
    if data.get("status") not in {"PROPOSED", "IMPLEMENTED_DISCOVERY_SEED", "VALIDATED"}:
        errors.append("invalid catalog status")
    sources = data.get("sources")
    if not isinstance(sources, list) or not sources:
        return errors + ["sources must be a non-empty array"]

    seen: set[str] = set()
    required = {"seed_key", "name", "publisher", "url", "access_class", "coverage",
                "domains", "discovery_interface", "api_state", "full_text_state",
                "rights_state", "limitations", "source_class"}
    for index, item in enumerate(sources):
        prefix = f"sources[{index}]"
        if not isinstance(item, dict):
            errors.append(f"{prefix} must be an object")
            continue
        absent = required - set(item)
        if absent:
            errors.append(f"{prefix} missing keys: {sorted(absent)}")
        key = item.get("seed_key")
        if not isinstance(key, str) or not re.fullmatch(r"[A-Z0-9][A-Z0-9-]{1,63}", key):
            errors.append(f"{prefix} invalid seed_key")
        elif key in seen:
            errors.append(f"{prefix} duplicate seed_key: {key}")
        else:
            seen.add(key)
        parsed = urlparse(str(item.get("url", "")))
        if parsed.scheme != "https" or not parsed.netloc:
            errors.append(f"{prefix} url must be absolute HTTPS")
        if item.get("access_class") not in ACCESS:
            errors.append(f"{prefix} invalid access_class")
        if item.get("api_state") not in API:
            errors.append(f"{prefix} invalid api_state")
        if item.get("full_text_state") not in FULL_TEXT:
            errors.append(f"{prefix} invalid full_text_state")
        if item.get("rights_state") not in RIGHTS:
            errors.append(f"{prefix} invalid rights_state")
        coverage = item.get("coverage")
        if not isinstance(coverage, list) or not coverage:
            errors.append(f"{prefix} coverage must be non-empty")
        elif len(coverage) != len(set(coverage)) or not set(coverage).issubset(UKA_FIELDS):
            errors.append(f"{prefix} coverage contains duplicates or unknown UKA fields")
        for field in ("domains", "limitations"):
            if not isinstance(item.get(field), list):
                errors.append(f"{prefix} {field} must be an array")
        for field in ("name", "publisher", "discovery_interface", "source_class"):
            if not isinstance(item.get(field), str) or not item[field].strip():
                errors.append(f"{prefix} {field} must be a non-empty string")
    return errors


def main() -> int:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else CATALOG
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"FAIL: cannot load catalog: {exc}")
        return 1
    errors = validate(data)
    if errors:
        print("FAIL: source discovery catalog")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"PASS: {len(data['sources'])} source entries; unique keys; HTTPS URLs; valid UKA crosswalk references")
    print("LIMITATION: structural validation only; remote URLs, rights and source contents were not tested")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
