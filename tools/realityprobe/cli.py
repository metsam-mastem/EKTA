#!/usr/bin/env python3
"""JARYAN RealityProbe 0.1.0 — bounded, read-only claim assessment."""
from __future__ import annotations
import argparse, hashlib, json, os, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

VERSION = "0.1.0"
MAX_ENTRIES = 5000
MAX_HASH_BYTES = 32 * 1024 * 1024
MAX_TOTAL_HASH_BYTES = 128 * 1024 * 1024
HASH_CHUNK_BYTES = 1024 * 1024
ALLOWED_ASSERTIONS = {
    "filesystem.root_exists": {"directory_exists"},
    "git.repository_state": {"git_metadata_available"},
}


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
    if not all(isinstance(x, str) for x in data["required_checks"]):
        raise ValueError("required_checks entries must be strings")
    if not isinstance(data["claim_id"], str) or not data["claim_id"].strip():
        raise ValueError("claim_id must be a non-empty string")
    if not isinstance(data["statement"], str) or not data["statement"].strip():
        raise ValueError("statement must be a non-empty string")
    ids = set()
    covered = set()
    for item in data["acceptance_criteria"]:
        if not isinstance(item, dict) or not {"criterion_id", "check_id", "assertion"} <= item.keys():
            raise ValueError("each criterion requires criterion_id, check_id and assertion")
        cid, check, assertion = item["criterion_id"], item["check_id"], item["assertion"]
        if not all(isinstance(v, str) and v.strip() for v in (cid, check, assertion)):
            raise ValueError("criterion fields must be non-empty strings")
        if cid in ids:
            raise ValueError("criterion_id values must be unique")
        ids.add(cid)
        if check not in data["required_checks"]:
            raise ValueError("every criterion must map to a required check")
        if assertion not in ALLOWED_ASSERTIONS.get(check, set()):
            raise ValueError(f"unsupported assertion for {check}: {assertion}")
        covered.add(check)
    if covered != set(data["required_checks"]):
        raise ValueError("every required check must cover at least one acceptance criterion")
    return data


def observation_record(claim_id: str, source: str, method: str, payload: Any) -> dict[str, Any]:
    raw = json.dumps(payload, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    collected_at = utc_now()
    digest = hashlib.sha256(raw).hexdigest()
    observation_id = "RP-OBS-" + hashlib.sha256(
        (claim_id + source + method + digest + collected_at).encode()
    ).hexdigest()[:16]
    return {
        "observation_id": observation_id,
        "claim_id": claim_id, "source": source, "method": method, "collected_at": collected_at,
        "sha256": digest, "tool": "JARYAN RealityProbe",
        "tool_version": VERSION, "payload": payload,
    }

def within_root(root: Path, candidate: Path) -> bool:
    try:
        candidate.resolve(strict=False).relative_to(root.resolve(strict=True))
        return True
    except (ValueError, FileNotFoundError, OSError):
        return False


def hash_file_bounded(path: Path, byte_budget: int) -> tuple[str | None, int, str]:
    """Hash a file without hashing more than byte_budget bytes."""
    if byte_budget < 0:
        raise ValueError("byte_budget must be non-negative")
    digest = hashlib.sha256()
    hashed = 0
    with path.open("rb") as stream:
        while hashed < byte_budget:
            chunk = stream.read(min(HASH_CHUNK_BYTES, byte_budget - hashed))
            if not chunk:
                return digest.hexdigest(), hashed, "HASHED"
            digest.update(chunk)
            hashed += len(chunk)
        # One un-hashed sentinel byte distinguishes an exact fit from truncation.
        if stream.read(1):
            return None, hashed, "SKIPPED_TOTAL_BUDGET"
    return digest.hexdigest(), hashed, "HASHED"


def probe_filesystem(root: Path, claim_id: str):
    if not root.exists() or not root.is_dir():
        return {"check_id": "filesystem.root_exists", "status": "FAIL",
                "summary": "Target root does not exist or is not a directory.", "criterion_refs": []}, []
    entries, truncated = [], False
    total_hashed_bytes = 0
    for current, dirs, files in os.walk(root, followlinks=False):
        current_path = Path(current)
        dirs[:] = sorted(d for d in dirs if not (current_path / d).is_symlink())
        files.sort()
        for name in sorted(dirs + files):
            if len(entries) >= MAX_ENTRIES:
                truncated = True
                break
            path = current_path / name
            if not within_root(root, path):
                continue
            try:
                st = path.lstat()
                entry = {"path": path.relative_to(root).as_posix(),
                         "kind": "symlink" if path.is_symlink() else ("directory" if path.is_dir() else "file"),
                         "size": st.st_size, "mtime_ns": st.st_mtime_ns}
                if path.is_file() and not path.is_symlink():
                    remaining_budget = MAX_TOTAL_HASH_BYTES - total_hashed_bytes
                    if st.st_size > MAX_HASH_BYTES:
                        entry["digest_status"] = "SKIPPED_SIZE_LIMIT"
                    elif remaining_budget <= 0:
                        entry["digest_status"] = "SKIPPED_TOTAL_BUDGET"
                    else:
                        digest, hashed_bytes, digest_status = hash_file_bounded(path, remaining_budget)
                        total_hashed_bytes += hashed_bytes
                        entry["digest_status"] = digest_status
                        if digest is not None:
                            entry["sha256"] = digest
                entries.append(entry)
            except (PermissionError, OSError) as exc:
                entries.append({"path": path.relative_to(root).as_posix(),
                                "observation_error": type(exc).__name__})
        if truncated:
            break
    payload = {"root": str(root.resolve()), "entry_count": len(entries), "truncated": truncated,
               "max_entries": MAX_ENTRIES, "max_hash_bytes": MAX_HASH_BYTES,
               "max_total_hash_bytes": MAX_TOTAL_HASH_BYTES,
               "total_hashed_bytes": total_hashed_bytes, "entries": entries}
    ev = observation_record(claim_id, str(root), "filesystem.metadata_and_digest", payload)
    return {"check_id": "filesystem.root_exists", "status": "PASS",
            "summary": "Target root exists; bounded metadata inventory collected.",
            "observation_refs": [ev["observation_id"]], "criterion_refs": ["directory_exists"],
            "limitations": ["Inventory capped; oversized files not hashed.",
                            "Aggregate hashing budget may skip remaining files."]
            if truncated or total_hashed_bytes >= MAX_TOTAL_HASH_BYTES else []}, [ev]


def probe_git(root: Path, claim_id: str):
    env = {"PATH": os.environ.get("PATH", ""), "GIT_CONFIG_NOSYSTEM": "1", "GIT_OPTIONAL_LOCKS": "0"}
    try:
        def read_git(*args):
            return subprocess.run(["git", "-c", "core.fsmonitor=false", "-C", str(root), *args],
                                  capture_output=True, text=True, timeout=5, check=True, env=env).stdout.strip()
        top = read_git("rev-parse", "--show-toplevel")
        head = read_git("rev-parse", "HEAD")
        branch = read_git("branch", "--show-current")
        dirty = bool(read_git("status", "--porcelain"))
    except (FileNotFoundError, subprocess.SubprocessError):
        return {"check_id": "git.repository_state", "status": "NOT_RUN",
                "summary": "Git metadata unavailable or target is not a readable Git repository.",
                "criterion_refs": []}, []
    payload = {"repository_root": top, "head": head, "branch": branch, "dirty": dirty}
    ev = observation_record(claim_id, top, "git.read_only_metadata", payload)
    return {"check_id": "git.repository_state", "status": "PASS",
            "summary": "Local Git metadata collected.", "observation_refs": [ev["observation_id"]],
            "criterion_refs": ["git_metadata_available"]}, [ev]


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
        else:
            result, records = probe_git(root, claim["claim_id"])
        result["criterion_refs"] = [
            c["criterion_id"] for c in claim["acceptance_criteria"]
            if c["check_id"] == check_id and result["status"] == "PASS"
        ]
        checks.append(result)
        evidence.extend(records)
    now = utc_now()
    return {"probe_version": VERSION,
            "evaluation_id": "RUN-" + hashlib.sha256((claim["claim_id"] + now).encode()).hexdigest()[:12],
            "evaluated_at": now, "claim": claim, "scope": {"target_root": str(root.resolve())},
            "checks": checks, "observations": evidence, "verdict": aggregate(checks),
            "limitations": ["Read-only reference MVP; not a production security boundary.",
                            "PASS applies only to explicitly mapped assertions and supplied scope.",
                            "Evidence digests establish content identity, not authenticity or correctness."]}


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
