#!/usr/bin/env python3
"""Clone source repositories only at immutable 40-character Git commit IDs."""
from __future__ import annotations
import argparse, json, re, shutil, subprocess, sys
from pathlib import Path

SHA = re.compile(r"^[0-9a-f]{40}$")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lock", required=True, type=Path)
    parser.add_argument("--dest", required=True, type=Path)
    args = parser.parse_args()
    if not shutil.which("git"):
        print("git executable not found", file=sys.stderr)
        return 2
    lock = json.loads(args.lock.read_text(encoding="utf-8"))
    repos = lock.get("repositories", [])
    if not repos:
        print("lock contains no repositories", file=sys.stderr)
        return 2
    errors = []
    args.dest.mkdir(parents=True, exist_ok=True)
    for item in repos:
        name, url, commit = item.get("name"), item.get("url"), item.get("commit")
        if not name or Path(name).name != name or not url or not url.startswith("https://") or not isinstance(commit, str) or not SHA.fullmatch(commit):
            errors.append(f"invalid or unpinned entry: {item!r}")
            continue
        target = args.dest / name
        if target.exists():
            errors.append(f"destination exists; refusing overwrite: {target}")
            continue
        subprocess.run(["git", "init", str(target)], check=True)
        subprocess.run(["git", "-C", str(target), "remote", "add", "origin", url], check=True)
        subprocess.run(["git", "-C", str(target), "fetch", "--depth", "1", "origin", commit], check=True)
        subprocess.run(["git", "-C", str(target), "checkout", "--detach", "FETCH_HEAD"], check=True)
        actual = subprocess.check_output(["git", "-C", str(target), "rev-parse", "HEAD"], text=True).strip()
        if actual != commit:
            errors.append(f"revision mismatch for {name}: expected {commit}, got {actual}")
    print(json.dumps({"cloned": len(repos) - len(errors), "errors": errors}, indent=2))
    return 1 if errors else 0

if __name__ == "__main__":
    raise SystemExit(main())
