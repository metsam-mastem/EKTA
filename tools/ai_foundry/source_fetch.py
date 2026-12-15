#!/usr/bin/env python3
"""Clone source repositories only at immutable 40-character Git commit IDs."""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from urllib.parse import urlsplit

SHA = re.compile(r"^[0-9a-f]{40}$")
SAFE_NAME = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,99}$")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lock", required=True, type=Path)
    parser.add_argument("--dest", required=True, type=Path)
    args = parser.parse_args()
    if not shutil.which("git"):
        print("git executable not found", file=sys.stderr)
        return 2
    try:
        lock = json.loads(args.lock.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"cannot read lock: {exc}", file=sys.stderr)
        return 2
    repos = lock.get("repositories", []) if isinstance(lock, dict) else []
    if not isinstance(repos, list) or not repos:
        print("lock contains no repositories", file=sys.stderr)
        return 2

    errors = []
    validated = []
    seen = set()
    for item in repos:
        if not isinstance(item, dict):
            errors.append("repository entry must be an object")
            continue
        name, url, commit = item.get("name"), item.get("url"), item.get("commit")
        try:
            parsed = urlsplit(url) if isinstance(url, str) else None
        except ValueError:
            parsed = None
        valid_url = bool(
            parsed and parsed.scheme == "https" and parsed.hostname
            and not parsed.username and not parsed.password
            and not parsed.query and not parsed.fragment
        )
        if (
            not isinstance(name, str) or not SAFE_NAME.fullmatch(name) or name in (".", "..")
            or name in seen or not valid_url
            or not isinstance(commit, str) or not SHA.fullmatch(commit)
        ):
            errors.append(f"invalid, duplicate, or unpinned repository entry: {item!r}")
            continue
        seen.add(name)
        validated.append((name, url, commit))

    if errors:
        print(json.dumps({"cloned": 0, "errors": errors}, indent=2))
        return 1

    args.dest.mkdir(parents=True, exist_ok=True)
    destination = args.dest.resolve()
    cloned = 0
    for name, url, commit in validated:
        target = destination / name
        if target.exists() or target.is_symlink():
            errors.append(f"destination exists; refusing overwrite: {target}")
            continue
        try:
            with tempfile.TemporaryDirectory(prefix=".ekta-source-", dir=destination) as temp:
                staging = Path(temp) / name
                commands = [
                    ["git", "init", "--quiet", str(staging)],
                    ["git", "-C", str(staging), "remote", "add", "origin", url],
                    ["git", "-C", str(staging), "fetch", "--depth", "1", "origin", commit],
                    ["git", "-C", str(staging), "checkout", "--quiet", "--detach", "FETCH_HEAD"],
                ]
                for command in commands:
                    subprocess.run(command, check=True, capture_output=True, text=True, timeout=300)
                actual = subprocess.check_output(
                    ["git", "-C", str(staging), "rev-parse", "HEAD"],
                    text=True, stderr=subprocess.PIPE, timeout=30,
                ).strip()
                if actual != commit:
                    raise ValueError(f"revision mismatch: expected {commit}, got {actual}")
                if target.exists() or target.is_symlink():
                    raise FileExistsError(f"destination appeared during acquisition: {target}")
                staging.rename(target)
                cloned += 1
        except (OSError, subprocess.SubprocessError, ValueError) as exc:
            errors.append(f"{name}: acquisition failed: {exc}")
    print(json.dumps({"cloned": cloned, "errors": errors}, indent=2))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
