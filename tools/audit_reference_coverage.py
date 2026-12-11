"""Validate EKTA's cross-domain reference discovery matrix (not source truth)."""
from __future__ import annotations

import argparse
from pathlib import Path
from urllib.parse import urlparse

import yaml

ROOT = Path(__file__).resolve().parents[1]
MATRIX = ROOT / "references" / "SOURCE_COVERAGE_MATRIX.yml"
REQUIRED_CLASSES = {"A", "B", "C", "D"}
MIN_SOURCES_PER_DOMAIN = 4


def audit(data: dict) -> list[str]:
    errors: list[str] = []
    if data.get("schema_version") != "1.0":
        errors.append("schema_version must be 1.0")
    if data.get("status") != "DISCOVERY_BASELINE":
        errors.append("status must remain DISCOVERY_BASELINE until reviewed")
    domains = data.get("domains")
    if not isinstance(domains, list) or not domains:
        return errors + ["domains must be a non-empty list"]

    seen_domain_ids: set[str] = set()
    seen_source_ids: set[str] = set()
    seen_urls: dict[str, str] = {}
    for domain in domains:
        domain_id = domain.get("id")
        if not domain_id or domain_id in seen_domain_ids:
            errors.append(f"missing or duplicate domain id: {domain_id!r}")
        seen_domain_ids.add(domain_id)
        sources = domain.get("sources", [])
        if len(sources) < MIN_SOURCES_PER_DOMAIN:
            errors.append(f"{domain_id}: expected at least {MIN_SOURCES_PER_DOMAIN} candidates")
        classes = set()
        for source in sources:
            sid, cls, url = source.get("id"), source.get("class"), source.get("url")
            if not sid or sid in seen_source_ids:
                errors.append(f"{domain_id}: missing or duplicate source id {sid!r}")
            seen_source_ids.add(sid)
            if cls not in {"A", "B", "C", "D", "E"}:
                errors.append(f"{sid}: invalid source class {cls!r}")
            else:
                classes.add(cls)
            parsed = urlparse(url or "")
            if parsed.scheme != "https" or not parsed.netloc:
                errors.append(f"{sid}: canonical URL must be HTTPS")
            if url in seen_urls:
                # Shared sources are allowed only as explicit repeated mappings.
                pass
            else:
                seen_urls[url] = sid
        if not REQUIRED_CLASSES.issubset(classes):
            errors.append(f"{domain_id}: missing discovery classes {sorted(REQUIRED_CLASSES - classes)}")
    if len(domains) != 11:
        errors.append(f"expected 11 engineering domains, found {len(domains)}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--matrix", type=Path, default=MATRIX)
    args = parser.parse_args()
    try:
        data = yaml.safe_load(args.matrix.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError) as exc:
        print(f"FAIL: cannot load reference matrix: {exc}")
        return 1
    errors = audit(data if isinstance(data, dict) else {})
    if errors:
        print("FAIL: reference coverage matrix")
        for error in errors:
            print(f"- {error}")
        return 1
    mappings = sum(len(d["sources"]) for d in data["domains"])
    unique = len({s["id"] for d in data["domains"] for s in d["sources"]})
    print(f"PASS: {len(data['domains'])} domains; {mappings} domain mappings; {unique} unique candidate IDs")
    print("LIMITATION: URL reachability, current editions, license and claim-level support are not validated.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
