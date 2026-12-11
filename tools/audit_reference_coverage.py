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
MAPPING_STATUSES = {"MAPPED", "PARTIAL", "UNMAPPED"}


def _canonical_taxonomy_ids() -> tuple[set[str], set[str]]:
    domains = yaml.safe_load((ROOT / "taxonomy" / "domains.yml").read_text(encoding="utf-8"))
    territories = yaml.safe_load((ROOT / "taxonomy" / "territories.yml").read_text(encoding="utf-8"))
    domain_ids = {item["id"] for item in domains.get("domains", []) if isinstance(item, dict) and isinstance(item.get("id"), str)}
    territory_ids = {item["id"] for item in territories.get("territories", []) if isinstance(item, dict) and isinstance(item.get("id"), str)}
    return domain_ids, territory_ids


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
    canonical_domain_ids, canonical_territory_ids = _canonical_taxonomy_ids()
    for domain in domains:
        domain_id = domain.get("id")
        if not domain_id or domain_id in seen_domain_ids:
            errors.append(f"missing or duplicate domain id: {domain_id!r}")
        seen_domain_ids.add(domain_id)
        mapping_status = domain.get("mapping_status")
        mapped_domains = domain.get("canonical_domain_ids", [])
        mapped_territories = domain.get("canonical_territory_ids", [])
        unmapped_scope = domain.get("unmapped_scope", [])
        if mapping_status not in MAPPING_STATUSES:
            errors.append(f"{domain_id}: mapping_status must be one of {sorted(MAPPING_STATUSES)}")
        if not isinstance(mapped_domains, list) or not isinstance(mapped_territories, list) or not isinstance(unmapped_scope, list):
            errors.append(f"{domain_id}: canonical mappings and unmapped_scope must be lists")
            mapped_domains, mapped_territories, unmapped_scope = [], [], []
        unknown_domains = sorted(set(mapped_domains) - canonical_domain_ids)
        unknown_territories = sorted(set(mapped_territories) - canonical_territory_ids)
        if unknown_domains:
            errors.append(f"{domain_id}: unknown canonical domain IDs {unknown_domains}")
        if unknown_territories:
            errors.append(f"{domain_id}: unknown canonical territory IDs {unknown_territories}")
        has_mapping = bool(mapped_domains or mapped_territories)
        if mapping_status == "MAPPED" and (not has_mapping or unmapped_scope):
            errors.append(f"{domain_id}: MAPPED requires canonical IDs and no unmapped_scope")
        elif mapping_status == "PARTIAL" and (not has_mapping or not unmapped_scope):
            errors.append(f"{domain_id}: PARTIAL requires canonical IDs and explicit unmapped_scope")
        elif mapping_status == "UNMAPPED" and (has_mapping or not unmapped_scope):
            errors.append(f"{domain_id}: UNMAPPED requires no canonical IDs and explicit unmapped_scope")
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
    sources = [source for domain in data["domains"] for source in domain["sources"]]
    mappings = len(sources)
    unique_ids = len({source["id"] for source in sources})
    unique_urls = len({source["url"] for source in sources})
    repeated_url_mappings = mappings - unique_urls
    print(
        f"PASS: {len(data['domains'])} coverage groups; {mappings} domain mappings; "
        f"{unique_ids} unique candidate IDs; {unique_urls} unique URLs; "
        f"{repeated_url_mappings} repeated URL mappings"
    )
    print("LIMITATION: URL reachability, current editions, license and claim-level support are not validated.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
