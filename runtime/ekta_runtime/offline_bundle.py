#!/usr/bin/env python3
"""Build, verify and install a SHA-256 checked EKTA wheelhouse.

Build requires a connected package index. Verify and install are designed to
run without an index. A checksum manifest provides integrity checking, not
artifact authenticity or redistribution permission.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath, PureWindowsPath
import platform
import re
import subprocess
import sys
from typing import Sequence

MANIFEST_NAME = "SHA256SUMS.json"
PROJECT_NAME = "ekta-runtime"
BUILD_REQUIREMENTS = ("setuptools>=84.1.0,<85.0.0", "wheel")
_SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
_ALLOWED_PROFILES = {"core", "dev"}


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def wheel_files(directory: Path) -> list[Path]:
    return sorted(
        path for path in directory.iterdir()
        if path.is_file() and not path.is_symlink() and path.suffix == ".whl"
    )


def build_bundle(root: Path, output: Path, profile: str) -> Path:
    root = Path(root).resolve()
    requested_output = Path(output)
    if requested_output.is_symlink():
        raise ValueError(f"Refusing symlink output directory: {requested_output}")
    output = requested_output.resolve()
    if profile not in _ALLOWED_PROFILES:
        raise ValueError(f"Unsupported profile: {profile}")
    if not (root / "pyproject.toml").is_file():
        raise FileNotFoundError(f"pyproject.toml not found under {root}")
    if output == root:
        raise ValueError("Wheelhouse output cannot be the repository root")
    output.mkdir(parents=True, exist_ok=True)
    if any(output.iterdir()):
        raise FileExistsError(
            f"Wheelhouse must be empty; refusing to mix or overwrite artifacts: {output}"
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
        "platform": platform.platform(),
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
    with manifest_path.open("x", encoding="utf-8") as stream:
        json.dump(manifest, stream, indent=2, sort_keys=True)
        stream.write("\n")
    return manifest_path


def _safe_wheel_name(name: object) -> bool:
    if not isinstance(name, str) or not name or "\\" in name or "/" in name or ":" in name:
        return False
    posix = PurePosixPath(name)
    windows = PureWindowsPath(name)
    return (
        posix.name == name and windows.name == name
        and name not in {".", ".."} and name.endswith(".whl")
    )


def verify_bundle(directory: Path) -> list[str]:
    requested = Path(directory)
    if requested.is_symlink():
        raise ValueError(f"Wheelhouse directory cannot be a symlink: {requested}")
    directory = requested.resolve()
    if not directory.is_dir():
        raise FileNotFoundError(f"Wheelhouse directory not found: {directory}")
    manifest_path = directory / MANIFEST_NAME
    if manifest_path.is_symlink() or not manifest_path.is_file():
        raise FileNotFoundError(f"Missing regular bundle manifest: {manifest_path}")

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest.get("schema_version") != "1.0.0":
        raise ValueError("Unsupported or missing manifest schema_version")
    if manifest.get("project") != PROJECT_NAME:
        raise ValueError("Manifest project does not match EKTA runtime")
    if manifest.get("artifact_format") != "wheel":
        raise ValueError("Unsupported or missing artifact format")
    if manifest.get("hash_algorithm") != "sha256":
        raise ValueError("Unsupported or missing hash algorithm")
    if manifest.get("profile") not in _ALLOWED_PROFILES:
        raise ValueError("Unsupported or missing wheelhouse profile")

    artifacts = manifest.get("artifacts")
    if not isinstance(artifacts, list) or not artifacts:
        raise ValueError("Manifest contains no artifacts")
    errors: list[str] = []
    expected_names: set[str] = set()
    for item in artifacts:
        if not isinstance(item, dict):
            errors.append(f"Invalid artifact entry: {item!r}")
            continue
        name = item.get("file")
        size = item.get("size")
        digest = item.get("sha256")
        if not _safe_wheel_name(name):
            errors.append(f"Invalid wheel filename in manifest: {name!r}")
            continue
        if name in expected_names:
            errors.append(f"Duplicate wheel filename in manifest: {name}")
            continue
        expected_names.add(name)
        if isinstance(size, bool) or not isinstance(size, int) or size < 0:
            errors.append(f"Invalid size in manifest: {name}")
            continue
        if not isinstance(digest, str) or not _SHA256_RE.fullmatch(digest):
            errors.append(f"Invalid SHA-256 value in manifest: {name}")
            continue
        artifact = directory / name
        if artifact.is_symlink():
            errors.append(f"Symlink artifact is not allowed: {name}")
            continue
        if not artifact.is_file():
            errors.append(f"Missing artifact: {name}")
            continue
        if artifact.stat().st_size != size:
            errors.append(f"Size mismatch: {name}")
            continue
        if sha256_file(artifact) != digest:
            errors.append(f"SHA-256 mismatch: {name}")

    actual_files: set[str] = set()
    for path in directory.iterdir():
        if path.name == MANIFEST_NAME:
            continue
        if path.is_symlink():
            errors.append(f"Symlink in wheelhouse is not allowed: {path.name}")
        elif path.is_dir():
            errors.append(f"Unexpected directory in wheelhouse: {path.name}")
        elif path.is_file():
            actual_files.add(path.name)
    for extra in sorted(actual_files - expected_names):
        errors.append(f"Unlisted file in wheelhouse: {extra}")
    return errors


def install_bundle(directory: Path, profile: str) -> None:
    if profile not in _ALLOWED_PROFILES:
        raise ValueError(f"Unsupported profile: {profile}")
    errors = verify_bundle(directory)
    if errors:
        raise ValueError("Bundle verification failed: " + "; ".join(errors))
    manifest = json.loads((Path(directory) / MANIFEST_NAME).read_text(encoding="utf-8"))
    if manifest.get("profile") != profile:
        raise ValueError(
            f"Wheelhouse profile mismatch: requested {profile}, found {manifest.get('profile')}"
        )
    package = PROJECT_NAME if profile == "core" else f"{PROJECT_NAME}[{profile}]"
    env = os.environ.copy()
    env["PIP_NO_INDEX"] = "1"
    env["PIP_FIND_LINKS"] = str(Path(directory).resolve())
    env["PIP_DISABLE_PIP_VERSION_CHECK"] = "1"
    command = [
        sys.executable, "-m", "pip", "install",
        "--no-index", "--find-links", str(Path(directory).resolve()), package,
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
