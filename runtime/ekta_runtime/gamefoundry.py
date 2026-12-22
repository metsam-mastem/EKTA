"""Read-only GameFoundry catalog and local toolchain discovery.

This module deliberately does not install, execute or update any discovered tool.
Run with: PYTHONPATH=runtime python -m ekta_runtime.gamefoundry [list|doctor]
"""
from __future__ import annotations

import argparse
import json
import shutil
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
REGISTRY = ROOT / "registry" / "gamefoundry" / "engines.json"


def load_registry(path: Path = REGISTRY) -> dict[str, Any]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("schema_version") != "1.0.0":
        raise ValueError("Unsupported GameFoundry registry schema_version")
    engines = data.get("engines")
    if not isinstance(engines, list):
        raise ValueError("Registry engines must be a list")
    seen: set[str] = set()
    for item in engines:
        if not isinstance(item, dict) or not item.get("id") or not item.get("name"):
            raise ValueError("Every engine needs a stable id and name")
        if item["id"] in seen:
            raise ValueError(f"Duplicate engine id: {item['id']}")
        seen.add(item["id"])
        if not isinstance(item.get("executables", []), list):
            raise ValueError(f"Invalid executable probes for {item['id']}")
    return data


def discover(registry: dict[str, Any] | None = None) -> list[dict[str, Any]]:
    """Report executable names found on PATH; never invoke them."""
    catalog = registry or load_registry()
    results = []
    for engine in catalog["engines"]:
        found = [name for name in engine.get("executables", []) if shutil.which(name)]
        results.append({
            "id": engine["id"],
            "name": engine["name"],
            "family": engine["family"],
            "status": "DETECTED" if found else "NOT_INSTALLED",
            "found_executables": found,
            "targets": engine.get("targets", []),
            "url": engine.get("url"),
        })
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description="EKTA GameFoundry catalog and safe toolchain doctor")
    parser.add_argument("command", choices=("list", "doctor"), nargs="?", default="list")
    parser.add_argument("--json", action="store_true", help="emit machine-readable JSON")
    args = parser.parse_args()
    catalog = load_registry()
    rows = discover(catalog) if args.command == "doctor" else [
        {"id": e["id"], "name": e["name"], "family": e["family"],
         "status": "CATALOGED", "targets": e.get("targets", []), "url": e.get("url")}
        for e in catalog["engines"]
    ]
    if args.json:
        print(json.dumps(rows, indent=2, ensure_ascii=False))
        return
    for row in rows:
        suffix = ", ".join(row.get("found_executables", [])) or "—"
        print(f'{row["status"]:14} {row["id"]:12} {row["name"]}  [{suffix}]')


if __name__ == "__main__":
    main()
