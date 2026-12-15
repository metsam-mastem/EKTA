#!/usr/bin/env python3
"""Validate the repository-authored PowerBox P30 engineering assets.

This validates file integrity and internal consistency only. It does not validate
mechanical fit, electrical safety, CAD manufacturability, or product performance.
"""
from __future__ import annotations

import csv
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PROJECT = ROOT / "docs/INVENTION_FACTORY/products/powerbox-p30"
ASSETS = ROOT / "assets/powerbox-p30"
CAD = ROOT / "cad/powerbox-p30/p30-enclosure-concept.scad"


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def main() -> int:
    required_docs = [
        "README.md", "MECHANICAL_DESIGN.fa.md", "ELECTRICAL_ARCHITECTURE.fa.md",
        "BOM.csv", "VERIFICATION_PLAN.fa.md", "SOURCE_REGISTER.md",
        "DECISION_LOG.fa.md", "CONVERSATION_ARCHIVE.fa.md",
        "ASSET_INGESTION.fa.md", "PROGRESS.md",
    ]
    for name in required_docs:
        require((PROJECT / name).is_file(), f"missing project file: {name}")

    with (PROJECT / "BOM.csv").open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        required_columns = {
            "item_id", "category", "description", "quantity",
            "target_specification", "status", "selection_gate", "notes",
        }
        require(required_columns.issubset(reader.fieldnames or []), "BOM columns incomplete")
        rows = list(reader)
        require(len(rows) >= 15, "BOM unexpectedly short")
        ids = [row["item_id"] for row in rows]
        require(len(ids) == len(set(ids)), "duplicate BOM item_id")

    for name in ("p30-exploded.svg", "p30-layout.svg"):
        path = ASSETS / name
        require(path.is_file(), f"missing SVG asset: {name}")
        root = ET.parse(path).getroot()
        require(root.tag.endswith("svg"), f"invalid SVG root: {name}")
        require(root.find("{http://www.w3.org/2000/svg}title") is not None,
                f"SVG title missing: {name}")
        require(root.find("{http://www.w3.org/2000/svg}desc") is not None,
                f"SVG description missing: {name}")

    require((ROOT / "tools/powerbox_p30/ingest_original_assets.py").is_file(),
            "missing byte-preserving original asset ingestion tool")
    require(CAD.is_file(), "missing OpenSCAD concept file")
    scad = CAD.read_text(encoding="utf-8")
    expected = {
        "tub_inner_x": 300,
        "tub_inner_y": 220,
        "tub_inner_z": 70,
        "tray_x": 286,
        "tray_y": 206,
    }
    for key, value in expected.items():
        match = re.search(rf"^\s*{key}\s*=\s*(\d+)\s*;", scad, re.MULTILINE)
        require(match is not None, f"missing CAD parameter: {key}")
        require(int(match.group(1)) == value, f"unexpected CAD parameter: {key}")
    require("NOT RELEASED FOR FABRICATION" in scad,
            "CAD must retain fabrication status warning")

    manifest = (ASSETS / "ASSET_MANIFEST.md").read_text(encoding="utf-8")
    require("Binary not uploaded" in manifest,
            "asset manifest must not imply original binary files are present")

    print("PowerBox P30 repository asset validation: PASS")
    print(f"Validated {len(rows)} BOM rows, 2 SVG files, CAD envelope and project files.")
    print("This is repository consistency validation, not hardware safety validation.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, ET.ParseError) as exc:
        print(f"PowerBox P30 validation: FAIL: {exc}", file=sys.stderr)
        raise SystemExit(1)
