#!/usr/bin/env python3
"""Build, verify and install a SHA-256 checked EKTA wheelhouse.

Build requires a connected package index. Verify and install are designed to run
with networking disabled. Only wheel artifacts are accepted in the bundle.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
from typing import Sequence

MANIFEST_NAME = "SHA256SUMS.json"
PROJECT_NAME = "ekta-runtime"
BUILD_REQUIREMENTS = ("setuptools>=84.1.0,<85.0.0", "wheel")


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def wheel_files(directory: Path) -> list[Path]:
    return sorted(
        path for path in directory.iterdir()
        if path.is_file() and path.suffix == ".whl"
    )


def build_bundle(root: Path, output: Path, profile: str) -> Path:
    root = root.resolve()
    output = output.resolve()
    if not (root / "pyproject.toml").is_file():
        raise FileNotFoundError(f"pyproject.toml not found under {root}")
    output.mkdir(parents=True, exist_ok=True)
    if wheel_files(output):
        raise FileExistsError(
            f"Wheelhouse is not empty: {output}. Choose a fresh output directory."
        )
    package = f".[{profile}]" if profile != "core" else "."
    command = [
        sys.executable, "-m", "pip", "download",
        "--only-binary=:all:", "--dest", str(output),
        package, *BUILD_REQUIREMENTS,
    ]
    subprocess.run(command, cwd=root, check=True)
    wheels = wheel_files(output)
    if not wheels:
        raise RuntimeError("pip completed but produced no wheel artifacts")
    manifest = {
        "schema_version": "1.0.0",
        "project": PROJECT_NAME,
        "profile": profile,
        "python": sys.version.split()[0],
        "artifact_format": "wheel",
        "hash_algorithm": "sha256",
        "artifacts": [
            {"file": path.name, "size": path.stat().st_size, "sha256": sha256_file(path)}
            for path in wheels
        ],
        "network_used_during_build": True,
        "license_review": "required_before_redistribution",
    }
    manifest_path = output / MANIFEST_NAME
    manifest_path.write_text(
        json.dumps(manifest, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    return manifest_path


def verify_bundle(directory: Path) -> list[str]:
    directory = directory.resolve()
    manifest_path = directory / MANIFEST_NAME
    if not manifest_path.is_file():
        raise FileNotFoundError(f"Missing bundle manifest: {manifest_path}")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest.get("hash_algorithm") != "sha256":
        raise ValueError("Unsupported or missing hash algorithm")
    artifacts = manifest.get("artifacts")
    if not isinstance(artifacts, list) or not artifacts:
        raise ValueError("Manifest contains no artifacts")
    errors: list[str] = []
    expected_names: set[str] = set()
    for item in artifacts:
        name = item.get("file")
        if not isinstance(name, str) or Path(name).name != name or not name.endswith(".whl"):
            errors.append(f"Invalid wheel filename in manifest: {name!r}")
            continue
        expected_names.add(name)
        artifact = directory / name
        if not artifact.is_file():
            errors.append(f"Missing artifact: {name}")
            continue
        if artifact.stat().st_size != item.get("size"):
            errors.append(f"Size mismatch: {name}")
            continue
        if sha256_file(artifact) != item.get("sha256"):
            errors.append(f"SHA-256 mismatch: {name}")
    actual_names = {path.name for path in wheel_files(directory)}
    for extra in sorted(actual_names - expected_names):
        errors.append(f"Unlisted wheel artifact: {extra}")
    return errors


def install_bundle(directory: Path, profile: str) -> None:
    errors = verify_bundle(directory)
    if errors:
        raise ValueError("Bundle verification failed: " + "; ".join(errors))
    package = PROJECT_NAME if profile == "core" else f"{PROJECT_NAME}[{profile}]"
    env = os.environ.copy()
    env["PIP_NO_INDEX"] = "1"
    env["PIP_FIND_LINKS"] = str(directory.resolve())
    command = [
        sys.executable, "-m", "pip", "install",
        "--no-index", "--find-links", str(directory.resolve()), package,
    ]
    subprocess.run(command, check=True, env=env)


def make_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)

    build = subparsers.add_parser("build", help="Download wheels and create a hash manifest")
    build.add_argument("--root", type=Path, default=Path.cwd())
    build.add_argument("--output", type=Path, default=Path("dist/ekta-wheelhouse"))
    build.add_argument("--profile", choices=("core", "dev"), default="core")

    verify = subparsers.add_parser("verify", help="Verify every wheel against SHA256SUMS.json")
    verify.add_argument("--wheelhouse", type=Path, default=Path("dist/ekta-wheelhouse"))

    install = subparsers.add_parser("install", help="Install only from a verified local wheelhouse")
    install.add_argument("--wheelhouse", type=Path, default=Path("dist/ekta-wheelhouse"))
    install.add_argument("--profile", choices=("core", "dev"), default="core")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = make_parser().parse_args(argv)
    try:
        if args.command == "build":
            manifest = build_bundle(args.root, args.output, args.profile)
            print(f"Bundle manifest written: {manifest}")
        elif args.command == "verify":
            errors = verify_bundle(args.wheelhouse)
            if errors:
                for error in errors:
                    print(f"ERROR: {error}", file=sys.stderr)
                return 1
            print(f"Verified {len(wheel_files(args.wheelhouse))} wheel artifacts.")
        elif args.command == "install":
            install_bundle(args.wheelhouse, args.profile)
            print(f"Installed {args.profile} profile from local wheelhouse.")
    except (OSError, ValueError, RuntimeError, subprocess.CalledProcessError) as exc:
        print(f"offline-bundle: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
