"""Static, non-executing validation for EKTA GameFoundry project manifests."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def validate_project(project_dir: Path) -> dict[str, Any]:
    root = project_dir.resolve()
    if not root.is_dir():
        raise ValueError("Project directory does not exist or is not a directory")
    manifest_path = root / "game.project.json"
    if not manifest_path.is_file():
        raise ValueError("Missing game.project.json")
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ValueError(f"game.project.json is not valid UTF-8 JSON: {exc}") from exc
    if not isinstance(manifest, dict):
        raise ValueError("Project manifest must be a JSON object")
    if manifest.get("schema_version") != "1.0":
        raise ValueError("Unsupported or missing project schema_version")
    game_id = manifest.get("game_id")
    if not isinstance(game_id, str) or not game_id.strip():
        raise ValueError("game_id must be a non-empty string")
    engine = manifest.get("engine")
    if not isinstance(engine, dict):
        raise ValueError("engine must be an object")
    adapter_id = engine.get("adapter_id")
    if not isinstance(adapter_id, str) or not adapter_id.strip():
        raise ValueError("engine.adapter_id must be a non-empty string")
    targets = manifest.get("targets")
    if (
        not isinstance(targets, list)
        or not targets
        or any(not isinstance(target, str) or not target.strip() for target in targets)
    ):
        raise ValueError("targets must be a non-empty list of non-empty strings")
    entry = manifest.get("entry_scene") or manifest.get("entry_point")
    if not isinstance(entry, str) or not entry.strip():
        raise ValueError("entry_scene or entry_point is required")
    entry_path = (root / entry).resolve()
    if root not in entry_path.parents or not entry_path.is_file():
        raise ValueError("Entry point must be an existing file inside the project directory")
    entry_size = entry_path.stat().st_size
    if entry_size > 2_000_000:
        raise ValueError("Entry point exceeds the 2 MB static-validation limit")
    return {
        "status": "VALID",
        "game_id": game_id,
        "adapter_id": adapter_id,
        "targets": targets,
        "entry_point": entry,
        "entry_bytes": entry_size,
        "executed_project_code": False,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Statically validate an EKTA game project")
    parser.add_argument("project", type=Path)
    args = parser.parse_args()
    try:
        report = validate_project(args.project)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
