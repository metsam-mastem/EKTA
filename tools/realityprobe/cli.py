#!/usr/bin/env python3
"""JARYAN RealityProbe 0.1.0 — bounded, read-only claim assessment."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

VERSION = "0.1.0"
MAX_ENTRIES = 5000
MAX_HASH_BYTES = 32 * 1024 * 1024
ALLOWED_CHECKS = {"filesystem.root_exists", "git.repository_state"}


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def load_claim(path: Path) -> dict[str, Any]:
    data = json.loads(path.read_text(encoding="utf-8"))
    required = {"claim_id", "subject", "statement", "scope", "acceptance_criteria", "required_checks"}
    missing = required - data.keys()
    if missing:
        raise ValueError(f"missing required fields: {', '.join(sorted(missing))}")
    if not isinstance(data["scope"], dict) or not isinstance(data["required_checks"], list):
        raise ValueError("scope must be an object and required_checks must be an array")
    if not isinstance(data["acceptance_criteria"], list) or not data["acceptance_criteria"]:
        raise ValueError("acceptance_criteria must be a non-empty array")
    if not all(isinstance(item, str) and item.strip() for item in data["acceptance_criteria"]):
        raise ValueError("each acceptance criterion must be a non-empty string")
    if not all(isinstance(item, str) for item in data["required_checks"]):
        raise ValueError("required_checks entries must be strings")
    unknown = set(data["required_checks"]) - ALLOWED_CHECKS
    if unknown:
        raise ValueError(f"unsupported checks: {', '.join(sorted(unknown))}")
    if not isinstance(data["claim_id"], str) or not data["claim_id"].strip():
        raise ValueError("claim_id must be a non-empty string")
    if not isinstance(data["statement"], str) or not data["statement"].strip():
        raise ValueError("statement must be a non-empty string")
    return data


def evidence_record(claim_id: str, source: str, method: str, payload: Any) -> dict[str, Any]:
    canonical = json.dumps(payload, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    return {
        "evidence_id": f"EV-{hashlib.sha256((claim_id + source + method).encode()).hexdigest()[:12]}",
        "claim_id": claim_id,
        "source": source,
        "method": method,
        "collected_at": utc_now(),
        "sha256": hashlib.sha256(canonical).hexdigest(),
        "tool": "JARYAN RealityProbe",
        "tool_version": VERSION,
        "payload": payload,
    }


def within_root(root: Path, candidate: Path) -> bool:
    try:
        candidate.resolve(strict=False).relative_to(root.resolve(strict=True))
        return True
    except (ValueError, FileNotFoundError, OSError):
        return False


def probe_filesystem(root: Path, claim_id: str) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    if not root.exists() or not root.is_dir():
        return {
            "check_id": "filesystem.root_exists",
            "status": "FAIL",
            "summary": "Target root does not exist or is not a directory.",
        }, []
    entries = []
    truncated = False
    for current, dirs, files in os.walk(root, followlinks=False):
        current_path = Path(current)
        dirs[:] = [d for d in dirs if not (current_path / d).is_symlink()]
        for name in sorted(dirs + files):
            if len(entries) >= MAX_ENTRIES:
                truncated = True
                break
            path = current_path / name
            if not within_root(root, path):
                continue
            try:
                stat = path.lstat()
                entry = {
                    "path": path.relative_to(root).as_posix(),
                    "kind": "symlink" if path.is_symlink() else ("directory" if path.is_dir() else "file"),
                    "size": stat.st_size,
                    "mtime_ns": stat.st_mtime_ns,
                }
                if path.is_file() and not path.is_symlink():
                    if stat.st_size > MAX_HASH_BYTES:
                        entry["digest_status"] = "SKIPPED_SIZE_LIMIT"
                    else:
                        h = hashlib.sha256()
                        with path.open("rb") as stream:
                            for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                                h.update(chunk)
                        entry["sha256"] = h.hexdigest()
                entries.append(entry)
            except (PermissionError, OSError) as exc:
                entries.append({
                    "path": path.relative_to(root).as_posix(),
                    "observation_error": type(exc).__name__,
                })
        if truncated:
            break
    payload = {
        "root": str(root.resolve()),
        "entry_count": len(entries),
        "truncated": truncated,
        "max_entries": MAX_ENTRIES,
        "max_hash_bytes": MAX_HASH_BYTES,
        "entries": entries,
    }
    ev = evidence_record(claim_id, str(root), "filesystem.metadata_and_digest", payload)
    return {
        "check_id": "filesystem.root_exists",
        "status": "PASS",
        "summary": "Target root exists; bounded metadata inventory collected.",
        "evidence_refs": [ev["evidence_id"]],
        "limitations": ["Inventory is capped; oversized files are not hashed."] if truncated else [],
    }, [ev]


def probe_git(root: Path, claim_id: str) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    git_env = {"PATH": os.environ.get("PATH", ""), "GIT_CONFIG_NOSYSTEM": "1", "GIT_OPTIONAL_LOCKS": "0"}
    try:
        def git_read(*args: str) -> str:
            return subprocess.run(
                ["git", "-c", "core.fsmonitor=false", "-C", str(root), *args],
                capture_output=True, text=True, timeout=5, check=True, env=git_env,
            ).stdout.strip()

        top = git_read("rev-parse", "--show-toplevel")
        head = git_read("rev-parse", "HEAD")
        branch = git_read("branch", "--show-current")
        dirty = bool(git_read("status", "--porcelain"))
    except (FileNotFoundError, subprocess.SubprocessError):
        return {
            "check_id": "git.repository_state",
            "status": "NOT_RUN",
            "summary": "Git metadata unavailable or target is not a readable Git repository.",
        }, []
    payload = {"repository_root": top, "head": head, "branch": branch, "dirty": dirty}
    ev = evidence_record(claim_id, top, "git.read_only_metadata", payload)
    return {
        "check_id": "git.repository_state",
        "status": "PASS",
        "summary": "Local Git metadata collected.",
        "evidence_refs": [ev["evidence_id"]],
    }, [ev]


def aggregate(checks: list[dict[str, Any]]) -> str:
    if not checks:
        return "UNVERIFIED"
    statuses = [c["status"] for c in checks]
    if "FAIL" in statuses:
        return "CONTRADICTED"
    if all(s == "PASS" for s in statuses):
        return "VERIFIED"
    if all(s in {"NOT_RUN", "BLOCKED"} for s in statuses):
        return "BLOCKED" if "BLOCKED" in statuses else "UNVERIFIED"
    if "PASS" in statuses:
        return "PARTIAL"
    if "BLOCKED" in statuses:
        return "BLOCKED"
    return "UNVERIFIED"


def run(claim: dict[str, Any], root: Path) -> dict[str, Any]:
    checks, evidence = [], []
    for check_id in claim["required_checks"]:
        if check_id == "filesystem.root_exists":
            result, records = probe_filesystem(root, claim["claim_id"])
        elif check_id == "git.repository_state":
            result, records = probe_git(root, claim["claim_id"])
        else:
            result, records = {
                "check_id": check_id, "status": "NOT_RUN", "summary": "No registered probe."
            }, []
        checks.append(result)
        evidence.extend(records)
    evaluated_at = utc_now()
    return {
        "probe_version": VERSION,
        "evaluation_id": "RUN-" + hashlib.sha256((claim["claim_id"] + evaluated_at).encode()).hexdigest()[:12],
        "evaluated_at": evaluated_at,
        "claim": claim,
        "scope": {"target_root": str(root.resolve())},
        "checks": checks,
        "evidence": evidence,
        "verdict": aggregate(checks),
        "limitations": [
            "Read-only local reference MVP; not a production security boundary.",
            "A PASS applies only to the named check and supplied scope.",
            "Evidence digests establish content identity, not authenticity or correctness.",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("claim", type=Path, help="JSON claim manifest")
    parser.add_argument("--root", type=Path, required=True, help="explicit target root")
    args = parser.parse_args()
    try:
        claim = load_claim(args.claim)
        report = run(claim, args.root)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(json.dumps({"error": str(exc), "status": "BLOCKED"}, ensure_ascii=False), file=sys.stderr)
        return 2
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["verdict"] in {"VERIFIED", "PARTIAL"} else 1


if __name__ == "__main__":
    raise SystemExit(main())
