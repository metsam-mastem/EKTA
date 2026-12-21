#!/usr/bin/env python3
"""Validate the AI Systems Engineering Atlas catalog, sources and visual assets."""
from __future__ import annotations

import csv
from datetime import date
import json
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

from jsonschema import validate as validate_json_schema

ROOT = Path(__file__).resolve().parents[1]
ATLAS = ROOT / "docs" / "APP_ATLAS" / "AI_SYSTEMS_REFERENCE"
CATALOG = ATLAS / "system-catalog.json"
SCHEMA = ROOT / "schemas" / "ai-system-component.schema.json"
SOURCE_REGISTER = ATLAS / "SOURCE_REGISTER.csv"
SVG_DIR = ROOT / "assets" / "ai-systems-atlas"
CHAPTERS = [
    "README.md",
    "01_SYSTEM_REFERENCE_ARCHITECTURE.md",
    "02_COMPONENT_TAXONOMY.md",
    "03_MODEL_AND_INFERENCE_SYSTEMS.md",
    "04_MULTIMODAL_SYSTEMS.md",
    "05_AGENTIC_SYSTEMS.md",
    "06_DATA_MEMORY_AND_KNOWLEDGE.md",
    "07_INFRASTRUCTURE_AND_DEPLOYMENT.md",
    "08_SECURITY_SAFETY_AND_GOVERNANCE.md",
    "09_EVALUATION_AND_OPERATIONS.md",
    "10_PROVIDER_COMPARISON.md",
    "11_IMPLEMENTATION_GUIDE.md",
    "12_MEDIA_AND_VISUAL_ATLAS.md",
    "13_ROADMAP_AND_ACCEPTANCE.md",
]
SVG_FILES = [
    "agent-loop.svg",
    "animated-request-flow.svg",
    "control-data-plane.svg",
    "multimodal-pipeline.svg",
    "request-lifecycle.svg",
    "system-layers.svg",
]


def validate_catalog_data(catalog: dict, source_ids: set[str]) -> list[str]:
    errors: list[str] = []
    components = catalog.get("components", [])
    component_ids = [item.get("id") for item in components if isinstance(item, dict)]
    if len(component_ids) != len(set(component_ids)):
        errors.append("duplicate component IDs")
    known_components = set(component_ids)
    for item in components:
        if not isinstance(item, dict):
            errors.append(f"invalid component entry: {item!r}")
            continue
        for source_id in item.get("source_ids", []):
            if source_id not in source_ids:
                errors.append(f"unknown source ID {source_id!r} on component {item.get('id')!r}")
    for relation in catalog.get("relationships", []):
        if not isinstance(relation, dict):
            errors.append(f"invalid relationship entry: {relation!r}")
            continue
        if relation.get("source") not in known_components:
            errors.append(f"unknown relationship source: {relation.get('source')!r}")
        if relation.get("target") not in known_components:
            errors.append(f"unknown relationship target: {relation.get('target')!r}")
        for source_id in relation.get("source_ids", []):
            if source_id not in source_ids:
                errors.append(f"unknown source ID {source_id!r} on relationship")
    return errors


def validate_repository(root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    atlas = root / "docs" / "APP_ATLAS" / "AI_SYSTEMS_REFERENCE"
    catalog_path = atlas / "system-catalog.json"
    schema_path = root / "schemas" / "ai-system-component.schema.json"
    register_path = atlas / "SOURCE_REGISTER.csv"

    for name in CHAPTERS:
        if not (atlas / name).is_file():
            errors.append(f"missing atlas chapter: {name}")
    if not schema_path.is_file() or not catalog_path.is_file() or not register_path.is_file():
        return errors + ["catalog, schema or source register is missing"]

    try:
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
        validate_json_schema(instance=catalog, schema=schema)
    except Exception as exc:
        errors.append(f"catalog schema validation failed: {exc}")
        return errors

    source_ids: set[str] = set()
    try:
        with register_path.open(newline="", encoding="utf-8") as stream:
            rows = list(csv.DictReader(stream))
        for row in rows:
            source_id = row.get("source_id", "").strip()
            if not source_id or source_id in source_ids:
                errors.append(f"missing or duplicate source ID: {source_id!r}")
            source_ids.add(source_id)
            if not row.get("url", "").startswith("https://"):
                errors.append(f"source must use HTTPS: {source_id}")
            try:
                date.fromisoformat(row.get("accessed_on", ""))
            except ValueError:
                errors.append(f"invalid access date: {source_id}")
        if len(rows) < 10:
            errors.append(f"source register unexpectedly short: {len(rows)}")
    except (OSError, csv.Error) as exc:
        errors.append(f"source register could not be read: {exc}")

    errors.extend(validate_catalog_data(catalog, source_ids))

    for name in SVG_FILES:
        path = root / "assets" / "ai-systems-atlas" / name
        try:
            svg = ET.parse(path).getroot()
            if not svg.tag.endswith("svg"):
                errors.append(f"invalid SVG root: {name}")
            ns = "{http://www.w3.org/2000/svg}"
            if svg.find(f"{ns}title") is None:
                errors.append(f"SVG title missing: {name}")
            if svg.find(f"{ns}desc") is None:
                errors.append(f"SVG description missing: {name}")
        except (OSError, ET.ParseError) as exc:
            errors.append(f"invalid or missing SVG {name}: {exc}")
    return errors


def main() -> int:
    errors = validate_repository()
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print("AI Systems Engineering Atlas validation: PASS")
    print(f"Validated {len(CHAPTERS)} chapters, {len(SVG_FILES)} SVGs, catalog relationships and source register.")
    print("Catalog status remains proposed; this is consistency validation, not system implementation validation.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
