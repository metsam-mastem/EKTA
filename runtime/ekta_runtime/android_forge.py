"""Local-first JARYAN Android Forge V0.1 CLI foundation.

This module deliberately provides safe project contracts and environment
inspection before enabling native build execution.
"""
from __future__ import annotations

import argparse
import json
import os
import platform
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import jsonschema

ROOT = Path(__file__).resolve().parents[2]
SCHEMA_PATH = ROOT / "schemas" / "android-forge-project.schema.json"

_ENGINE_REGISTRY: list[dict[str, Any]] = [
    {
        "id": "android-native",
        "name": "Android Native (Kotlin + Gradle)",
        "frameworks": ["Kotlin", "Android SDK", "Gradle"],
        "implementation_status": "SCAFFOLD_ONLY",
        "capabilities": ["manifest", "validate", "doctor", "source-scaffold"],
    },
    {
        "id": "flutter",
        "name": "Flutter",
        "frameworks": ["Flutter", "Dart", "Android SDK"],
        "implementation_status": "PLANNED",
        "capabilities": ["registry"],
    },
    {
        "id": "react-native-expo",
        "name": "React Native / Expo",
        "frameworks": ["Node.js", "React Native", "Expo", "Android SDK"],
        "implementation_status": "PLANNED",
        "capabilities": ["registry"],
    },
    {
        "id": "capacitor",
        "name": "Capacitor",
        "frameworks": ["Node.js", "Capacitor", "Android SDK"],
        "implementation_status": "PLANNED",
        "capabilities": ["registry"],
    },
]


def list_engines() -> list[dict[str, Any]]:
    """Return a copy of the supported engine registry."""
    return [dict(item, frameworks=list(item["frameworks"]), capabilities=list(item["capabilities"])) for item in _ENGINE_REGISTRY]


def validate_manifest(manifest: dict[str, Any], schema_path: Path = SCHEMA_PATH) -> list[str]:
    """Return JSON Schema diagnostics; an empty list means schema-valid."""
    schema = json.loads(Path(schema_path).read_text(encoding="utf-8"))
    validator = jsonschema.Draft202012Validator(
        schema, format_checker=jsonschema.FormatChecker()
    )
    errors = sorted(validator.iter_errors(manifest), key=lambda error: list(error.absolute_path))
    return [
        f"{'.'.join(str(part) for part in error.absolute_path) or '$'}: {error.message}"
        for error in errors
    ]


def _tool_version(command: str, args: list[str]) -> dict[str, Any]:
    executable = shutil.which(command)
    if not executable:
        return {"available": False, "path": None, "version": None}
    try:
        completed = subprocess.run(
            [executable, *args],
            check=False,
            capture_output=True,
            text=True,
            timeout=8,
            shell=False,
        )
        output = (completed.stdout or completed.stderr).strip().splitlines()
        return {
            "available": completed.returncode == 0,
            "path": executable,
            "version": output[0][:240] if output else None,
            "exit_code": completed.returncode,
        }
    except (OSError, subprocess.TimeoutExpired) as exc:
        return {"available": True, "path": executable, "version": None, "error": str(exc)}


def doctor() -> dict[str, Any]:
    """Inspect common local Android build prerequisites without modifying host state."""
    sdk = os.environ.get("ANDROID_HOME") or os.environ.get("ANDROID_SDK_ROOT")
    sdk_path = Path(sdk).expanduser() if sdk else None
    return {
        "status": "INSPECTED",
        "host": {
            "os": platform.platform(),
            "architecture": platform.machine(),
            "python": platform.python_version(),
        },
        "tools": {
            "java": _tool_version("java", ["-version"]),
            "gradle": _tool_version("gradle", ["--version"]),
            "adb": _tool_version("adb", ["version"]),
            "flutter": _tool_version("flutter", ["--version"]),
            "node": _tool_version("node", ["--version"]),
            "npm": _tool_version("npm", ["--version"]),
        },
        "android-sdk": {
            "configured": bool(sdk_path),
            "path": str(sdk_path) if sdk_path else None,
            "exists": sdk_path.is_dir() if sdk_path else False,
        },
        "note": "Inspection only. No packages, SDKs, licenses, devices or environment variables were changed.",
    }


def create_project(
    manifest: dict[str, Any],
    destination: Path,
    schema_path: Path = SCHEMA_PATH,
    workspace_root: Path | None = None,
) -> dict[str, str]:
    """Create a minimal, non-overwriting project contract and source scaffold."""
    errors = validate_manifest(manifest, schema_path)
    if errors:
        raise ValueError("Invalid project manifest: " + "; ".join(errors))

    destination = Path(destination).expanduser()
    if workspace_root is not None:
        root = Path(workspace_root).expanduser().resolve()
        target = destination.resolve()
        if target == root or root not in target.parents:
            raise ValueError("Project destination must be a child of the configured workspace root.")
    if destination.exists():
        raise FileExistsError(f"Destination already exists; refusing to overwrite: {destination}")

    engine_id = manifest["engine"]["id"]
    engine = next((item for item in _ENGINE_REGISTRY if item["id"] == engine_id), None)
    if engine is None:
        raise ValueError(f"Unknown engine: {engine_id}")
    if engine["implementation_status"] != "SCAFFOLD_ONLY":
        raise NotImplementedError(f"Scaffolding is not implemented for engine: {engine_id}")

    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.mkdir()
    try:
        rendered = json.dumps(manifest, ensure_ascii=False, indent=2) + "\n"
        (destination / "forge.project.json").write_text(rendered, encoding="utf-8")
        readme = (
            f"# {manifest['name']}\n\n"
            f"Project ID: `{manifest['project_id']}`\n\n"
            f"Package ID: `{manifest['package_id']}`\n\n"
            "Generated by JARYAN Android Forge V0.1 local scaffold.\n\n"
            "Build files and a verified APK are not generated by this scaffold-only adapter yet.\n"
        )
        (destination / "README.md").write_text(readme, encoding="utf-8")
        source = destination / "app" / "src" / "main" / "java"
        package_path = Path(*manifest["package_id"].split("."))
        kotlin_dir = source / package_path
        kotlin_dir.mkdir(parents=True)
        (kotlin_dir / "MainActivity.kt").write_text(
            "package " + manifest["package_id"] + "\n\n"
            "/* Android entry-point placeholder. The Gradle application module is not yet generated. */\n"
            "class MainActivity\n",
            encoding="utf-8",
        )
        (destination / ".gitignore").write_text(
            ".gradle/\nbuild/\nlocal.properties\n*.jks\n*.keystore\n.env\n",
            encoding="utf-8",
        )
    except Exception:
        shutil.rmtree(destination, ignore_errors=True)
        raise
    return {"status": "created", "path": str(destination), "engine": engine_id}


def _load_manifest(path: Path) -> dict[str, Any]:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="jaf", description="JARYAN Android Forge local CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("doctor", help="inspect local Android build prerequisites")
    engines = sub.add_parser("engines", help="list available engine adapters")
    engines.add_argument("action", choices=["list"], nargs="?", default="list")

    project = sub.add_parser("project", help="project operations")
    project_sub = project.add_subparsers(dest="project_action", required=True)
    init = project_sub.add_parser("init", help="create a project manifest and source scaffold")
    init.add_argument("--manifest", type=Path, required=True)
    init.add_argument("--path", type=Path, required=True)
    validate = project_sub.add_parser("validate", help="validate an existing project manifest")
    validate.add_argument("path", type=Path)

    args = parser.parse_args(argv)
    if args.command == "doctor":
        print(json.dumps(doctor(), ensure_ascii=False, indent=2))
        return 0
    if args.command == "engines":
        print(json.dumps(list_engines(), ensure_ascii=False, indent=2))
        return 0
    if args.command == "project" and args.project_action == "validate":
        manifest_path = args.path / "forge.project.json" if args.path.is_dir() else args.path
        errors = validate_manifest(_load_manifest(manifest_path))
        print(json.dumps({"valid": not errors, "errors": errors}, ensure_ascii=False, indent=2))
        return 0 if not errors else 1
    if args.command == "project" and args.project_action == "init":
        result = create_project(_load_manifest(args.manifest), args.path)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
