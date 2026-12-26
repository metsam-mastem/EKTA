#!/usr/bin/env python3
"""Safely rewrite canonical GitHub repository references after a repository rename.

Dry-run by default. Requires a clean Git working tree and --apply to modify files.
Only the exact owner/repository identity is rewritten; project/product names are not.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path


class MigrationError(RuntimeError):
    pass


def git(root: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", "-C", str(root), *args],
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode:
        raise MigrationError(result.stderr.strip() or "Git command failed")
    return result.stdout


def repo_root(path: str) -> Path:
    candidate = Path(path).expanduser().resolve()
    return Path(git(candidate, "rev-parse", "--show-toplevel").strip()).resolve()


def tracked_paths(root: Path) -> list[Path]:
    raw = subprocess.run(
        ["git", "-C", str(root), "ls-files", "-z"],
        capture_output=True,
        check=True,
    ).stdout
    paths = []
    for item in raw.split(b"\0"):
        if not item:
            continue
        rel = Path(os.fsdecode(item))
        unresolved = root / rel
        if unresolved.is_symlink():
            continue
        candidate = unresolved.resolve()
        if root not in candidate.parents and candidate != root:
            raise MigrationError(f"tracked path escapes repository root: {rel}")
        if candidate.is_file():
            paths.append(candidate)
    return paths


def replace_reference(text: str, old_ref: str, new_ref: str) -> tuple[str, int]:
    count = text.count(old_ref)
    if not count:
        return text, 0
    return text.replace(old_ref, new_ref), count


def scan(
    root: Path,
    old_ref: str,
    new_ref: str,
    exclude_paths: set[str] | None = None,
    exclude_prefixes: set[str] | None = None,
) -> list[dict]:
    results = []
    excluded = exclude_paths or set()
    prefixes = {prefix.rstrip("/") for prefix in (exclude_prefixes or set())}
    for path in tracked_paths(root):
        relative_path = path.relative_to(root).as_posix()
        if relative_path in excluded or any(relative_path == prefix or relative_path.startswith(prefix + "/") for prefix in prefixes):
            continue
        try:
            raw = path.read_bytes()
        except OSError as exc:
            raise MigrationError(f"cannot read {path}: {exc}") from exc
        if b"\0" in raw or len(raw) > 4 * 1024 * 1024:
            continue
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError:
            continue
        updated, count = replace_reference(text, old_ref, new_ref)
        if count:
            results.append({
                "path": str(path.relative_to(root)),
                "occurrences": count,
                "updated_content": updated,
            })
    return results


def atomic_write(path: Path, content: str) -> None:
    mode = path.stat().st_mode
    fd, temp_name = tempfile.mkstemp(prefix=path.name + ".", suffix=".tmp", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as stream:
            stream.write(content)
            stream.flush()
            os.fsync(stream.fileno())
        os.chmod(temp_name, mode & 0o777)
        os.replace(temp_name, path)
    except Exception:
        try:
            os.unlink(temp_name)
        except OSError:
            pass
        raise


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=".")
    parser.add_argument("--old-owner", default="metsam-mastem")
    parser.add_argument("--old-name", default="EKTA")
    parser.add_argument("--new-owner", default="metsam-mastem")
    parser.add_argument("--new-name", default="HEXA")
    parser.add_argument("--apply", action="store_true", help="Write changes; default is dry-run")
    parser.add_argument("--allow-dirty", action="store_true", help="Allow pre-existing working-tree changes")
    parser.add_argument("--exclude", action="append", default=[], help="Exact tracked relative path to preserve unchanged; repeatable")
    parser.add_argument("--exclude-prefix", action="append", default=[], help="Tracked relative path prefix to preserve unchanged; repeatable")
    args = parser.parse_args(argv)
    try:
        root = repo_root(args.root)
        dirty = git(root, "status", "--porcelain").strip()
        if dirty and not args.allow_dirty:
            raise MigrationError("working tree is not clean; commit/stash changes or use --allow-dirty after backup")
        old_ref = f"{args.old_owner}/{args.old_name}"
        new_ref = f"{args.new_owner}/{args.new_name}"
        if old_ref == new_ref:
            raise MigrationError("old and new repository identities are identical")
        matches = scan(root, old_ref, new_ref, set(args.exclude), set(args.exclude_prefix))
        report = {
            "repository_root": str(root),
            "old_reference": old_ref,
            "new_reference": new_ref,
            "mode": "APPLY" if args.apply else "DRY_RUN",
            "files": [{"path": item["path"], "occurrences": item["occurrences"]} for item in matches],
            "files_changed": len(matches),
            "occurrences": sum(item["occurrences"] for item in matches),
        }
        if args.apply:
            for item in matches:
                atomic_write(root / item["path"], item["updated_content"])
            report["status"] = "APPLIED"
        else:
            report["status"] = "DRY_RUN"
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0
    except (MigrationError, OSError) as exc:
        print(f"BLOCKED: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
