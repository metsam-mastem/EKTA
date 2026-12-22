#!/usr/bin/env python3
"""Safe Git remote inspection and explicitly gated remote operations.

Read-only by default. Mutating local refs (fetch) and publishing (push) require --apply.
Credentials are delegated to Git/SSH credential helpers and are never accepted as CLI values.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

GIT_URL_RE = re.compile(r"^(?:git@github\.com:[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+\.git|https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+(?:\.git)?)$")


class RemoteError(RuntimeError):
    pass


def run_git(repo: Path, *args: str, check: bool = True) -> subprocess.CompletedProcess[str]:
    result = subprocess.run(
        ["git", "-C", str(repo), *args],
        text=True, capture_output=True, check=False,
    )
    if check and result.returncode:
        message = result.stderr.strip() or result.stdout.strip() or "git command failed"
        raise RemoteError(message)
    return result


def repository_root(path: str) -> Path:
    candidate = Path(path).expanduser().resolve()
    result = subprocess.run(
        ["git", "-C", str(candidate), "rev-parse", "--show-toplevel"],
        text=True, capture_output=True, check=False,
    )
    if result.returncode:
        raise RemoteError(f"Not a Git working tree: {candidate}")
    return Path(result.stdout.strip()).resolve()


def validate_remote_url(url: str) -> str:
    if not GIT_URL_RE.fullmatch(url):
        raise RemoteError("Only canonical github.com SSH or HTTPS repository URLs are accepted.")
    return url


def list_remotes(repo: Path) -> list[dict[str, str]]:
    result = run_git(repo, "remote", "-v")
    entries: dict[tuple[str, str], str] = {}
    for line in result.stdout.splitlines():
        parts = line.split()
        if len(parts) == 3:
            entries[(parts[0], parts[2])] = parts[1]
    return [{"name": name, "url": url, "direction": direction}
            for (name, direction), url in sorted(entries.items())]


def validate_remote_name(name: str) -> str:
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", name):
        raise RemoteError("Remote name contains unsupported characters.")
    return name


def require_remote(repo: Path, name: str) -> None:
    validate_remote_name(name)
    result = run_git(repo, "remote", "get-url", name, check=False)
    if result.returncode:
        raise RemoteError(f"Remote does not exist: {name}")


def configure_remote(repo: Path, name: str, url: str, apply: bool) -> str:
    validate_remote_name(name)
    validate_remote_url(url)
    existing = run_git(repo, "remote", "get-url", name, check=False)
    if existing.returncode == 0:
        if existing.stdout.strip() == url:
            return f"UNCHANGED: {name} already points to {url}"
        if not apply:
            return f"DRY-RUN: would set {name} URL to {url}"
        run_git(repo, "remote", "set-url", name, url)
        return f"UPDATED: {name}"
    if not apply:
        return f"DRY-RUN: would add {name} -> {url}"
    run_git(repo, "remote", "add", name, url)
    return f"ADDED: {name}"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", default=".", help="Repository path (default: current directory)")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("inspect", help="List fetch/push remotes without changing repository state")
    configure = sub.add_parser("configure", help="Add/update a GitHub remote (dry-run unless --apply)")
    configure.add_argument("--name", default="origin")
    configure.add_argument("--url", required=True)
    configure.add_argument("--apply", action="store_true")
    fetch = sub.add_parser("fetch", help="Fetch remote refs (requires --apply)")
    fetch.add_argument("--remote", default="origin")
    fetch.add_argument("--prune", action="store_true")
    fetch.add_argument("--apply", action="store_true")
    push = sub.add_parser("push", help="Push current branch (requires --apply)")
    push.add_argument("--remote", default="origin")
    push.add_argument("--branch", default=None)
    push.add_argument("--set-upstream", action="store_true")
    push.add_argument("--apply", action="store_true")
    args = parser.parse_args(argv)

    try:
        repo = repository_root(args.repo)
        if args.command == "inspect":
            payload = {
                "repository": str(repo),
                "branch": run_git(repo, "branch", "--show-current").stdout.strip(),
                "remotes": list_remotes(repo),
                "status": run_git(repo, "status", "--short", "--branch").stdout.splitlines(),
            }
            print(json.dumps(payload, indent=2))
            return 0
        if args.command == "configure":
            print(configure_remote(repo, args.name, args.url, args.apply))
            return 0
        if args.command == "fetch":
            require_remote(repo, args.remote)
            if not args.apply:
                print(f"DRY-RUN: would fetch {args.remote}" + (" with prune" if args.prune else ""))
                return 0
            cmd = ["fetch"]
            if args.prune:
                cmd.append("--prune")
            cmd.append(args.remote)
            result = run_git(repo, *cmd)
            print(result.stderr.strip() or f"FETCHED: {args.remote}")
            return 0
        if args.command == "push":
            require_remote(repo, args.remote)
            if not args.apply:
                raise RemoteError("Push is disabled without explicit --apply.")
            branch = args.branch or run_git(repo, "branch", "--show-current").stdout.strip()
            if not branch:
                raise RemoteError("Detached HEAD: specify --branch explicitly.")
            checked_branch = run_git(repo, "check-ref-format", "--branch", branch, check=False)
            if checked_branch.returncode:
                raise RemoteError(f"Invalid branch name: {branch}")
            cmd = ["push"]
            if args.set_upstream:
                cmd.append("--set-upstream")
            cmd.extend([args.remote, branch])
            result = run_git(repo, *cmd)
            print(result.stderr.strip() or f"PUSHED: {args.remote}/{branch}")
            return 0
    except RemoteError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
