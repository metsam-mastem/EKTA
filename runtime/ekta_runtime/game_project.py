"""Static, non-executing validation for EKTA GameFoundry project manifests."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def validate_project(project_dir: Path) -> dict[str, Any]:
    root = project_dir.resolve()
    manifest_path = root / "game.project.json"
    if not manifest_path.is_file():
        raise ValueError("Missing game.project.json")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest.get("schema_version") != "1.0":
        raise ValueError("Unsupported or missing project schema_version")
    game_id = manifest.get("game_id")
    if not isinstance(game_id, str) or not game_id.strip():
        raise ValueError("game_id must be a non-empty string")
    engine = manifest.get("engine")
    if not isinstance(engine, dict) or not engine.get("adapter_id"):
        raise ValueError("engine.adapter_id is required")
    targets = manifest.get("targets")
    if not isinstance(targets, list) or not targets:
        raise ValueError("targets must be a non-empty list")
    entry = manifest.get("entry_scene") or manifest.get("entry_point")
    if not isinstance(entry, str) or not entry:
        raise ValueError("entry_scene or entry_point is required")
    entry_path = (root / entry).resolve()
    if root not in entry_path.parents or not entry_path.is_file():
        raise ValueError("Entry point must be an existing file inside the project directory")
    if entry_path.stat().st_size > 2_000_000:
        raise ValueError("Entry point exceeds the 2 MB static-validation limit")
    report = {
        "status": "VALID",
        "game_id": game_id,
        "adapter_id": engine["adapter_id"],
        "targets": targets,
        "entry_point": entry,
        "entry_bytes": entry_path.stat().st_size,
        "executed_project_code": False,
    }
    return report


def main() -> None:
    parser = argparse.ArgumentParser(description="Statically validate an EKTA game project")
    parser.add_argument("project", type=Path)
    args = parser.parse_args()
    try:
        report = validate_project(args.project)
    except (ValueError, OSError, json.JSONDecodeError) as exc:
        parser.error(str(exc))
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
