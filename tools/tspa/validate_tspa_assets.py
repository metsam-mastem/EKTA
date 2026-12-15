#!/usr/bin/env python3
"""Validate the TSPA starter visual asset bundle using Python's standard library."""
from __future__ import annotations

import csv
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ATLAS = ROOT / "docs" / "TEXTURE_PATTERN_ATLAS"
ASSET_ROOT = ROOT / "assets" / "texture-patterns"


def main() -> int:
    errors: list[str] = []
    manifest_path = ATLAS / "visual-asset-index.json"
    catalog_path = ATLAS / "PATTERN_CATALOG.csv"
    schema_path = ATLAS / "schemas" / "pattern-record.schema.json"
    template_path = ATLAS / "templates" / "surface-specimen.template.json"

    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        json.loads(schema_path.read_text(encoding="utf-8"))
        json.loads(template_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        errors.append(f"JSON bundle: {exc}")
        manifest = {"assets": []}

    entries = manifest.get("assets", [])
    if not entries:
        errors.append("Manifest contains no assets.")

    for entry in entries:
        rel = entry.get("path", "")
        path = ROOT / rel
        if not path.is_file():
            errors.append(f"Missing asset: {rel}")
            continue
        try:
            root = ET.parse(path).getroot()
            if root.tag.split("}")[-1] != "svg":
                errors.append(f"Not an SVG root element: {rel}")
            if not root.find(".//{http://www.w3.org/2000/svg}title") is not None:
                errors.append(f"Missing accessible SVG title: {rel}")
            if not root.find(".//{http://www.w3.org/2000/svg}desc") is not None:
                errors.append(f"Missing accessible SVG description: {rel}")
        except ET.ParseError as exc:
            errors.append(f"Malformed SVG {rel}: {exc}")

    try:
        with catalog_path.open(encoding="utf-8", newline="") as stream:
            rows = list(csv.DictReader(stream))
        if not rows:
            errors.append("Pattern catalogue has no data rows.")
        for row in rows:
            if not (ROOT / row["asset_path"]).is_file():
                errors.append(f"Catalogue references missing asset: {row['asset_path']}")
    except (OSError, KeyError, csv.Error) as exc:
        errors.append(f"CSV catalogue: {exc}")

    if errors:
        print("FAIL")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"PASS: {len(entries)} SVG assets parsed; JSON files parsed; {len(rows)} catalogue rows checked.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
