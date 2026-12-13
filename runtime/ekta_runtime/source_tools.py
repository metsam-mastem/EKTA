"""Local-only source inspection, repository activity and dataset curation tools.

Adapted for EKTA from the functional patterns in the supplied Vibe, AIDE,
GitDash and MatClaw source archives. This module deliberately avoids provider
APIs, remote Git operations, model calls and automatic code execution.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import random
import re
import subprocess
import zipfile
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path, PurePosixPath, PureWindowsPath
from typing import Any

SECRET_PATTERNS = (
    re.compile(r"(?i)(api[_-]?key|access[_-]?token|secret[_-]?key)\s*[:=]\s*['\"]?([A-Za-z0-9_./+=-]{16,})"),
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
)
SECRET_FILENAMES = {".env", ".env.local", "id_rsa", "id_ed25519", "credentials.json"}
LICENSE_NAMES = {"license", "license.md", "license.txt", "copying", "copying.md"}
TEXT_SUFFIXES = {".md", ".txt", ".rst", ".json", ".jsonl", ".csv", ".yaml", ".yml", ".py", ".ts", ".tsx", ".js", ".html", ".css"}
LANGUAGE_SUFFIXES = {
    ".py": "Python", ".ts": "TypeScript", ".tsx": "TypeScript",
    ".js": "JavaScript", ".jsx": "JavaScript", ".rs": "Rust",
    ".go": "Go", ".java": "Java", ".c": "C", ".h": "C/C++",
    ".cpp": "C++", ".hpp": "C++", ".html": "HTML", ".css": "CSS",
    ".md": "Markdown", ".json": "JSON", ".yml": "YAML", ".yaml": "YAML",
}


class SourceToolError(ValueError):
    """Raised when a local source operation cannot be completed safely."""


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def inspect_archive(archive_path: str | Path, *, max_scan_bytes: int = 2_000_000) -> dict[str, Any]:
    """Inspect a ZIP without extracting it; flag unsafe paths and likely secrets."""
    path = Path(archive_path).expanduser().resolve(strict=True)
    if not path.is_file() or path.suffix.lower() != ".zip":
        raise SourceToolError("Input must be an existing ZIP file")
    extensions: Counter[str] = Counter()
    roots: Counter[str] = Counter()
    license_files: list[str] = []
    secret_files: list[str] = []
    unsafe_paths: list[str] = []
    total_uncompressed = 0
    file_count = 0
    scanned_bytes = 0
    with zipfile.ZipFile(path) as archive:
        for info in archive.infolist():
            if info.is_dir():
                continue
            file_count += 1
            total_uncompressed += info.file_size
            member = PurePosixPath(info.filename)
            if member.is_absolute() or "\\\\" in info.filename or ".." in member.parts or (member.parts and ":" in member.parts[0]):
                unsafe_paths.append(info.filename)
                continue
            if member.parts:
                roots[member.parts[0]] += 1
            extensions[member.suffix.lower() or "[no extension]"] += 1
            if member.name.lower() in LICENSE_NAMES or member.name.lower().startswith("license."):
                license_files.append(info.filename)
            if member.name.lower() in SECRET_FILENAMES:
                secret_files.append(info.filename)
            if member.suffix.lower() in TEXT_SUFFIXES and info.file_size <= max_scan_bytes and scanned_bytes < max_scan_bytes * 4:
                try:
                    raw = archive.read(info)
                    scanned_bytes += len(raw)
                    text = raw.decode("utf-8", "ignore")
                    if any(pattern.search(text) for pattern in SECRET_PATTERNS):
                        secret_files.append(info.filename)
                except (OSError, RuntimeError, zipfile.BadZipFile):
                    continue
    return {
        "path": str(path),
        "sha256": _sha256_file(path),
        "archive_bytes": path.stat().st_size,
        "file_count": file_count,
        "uncompressed_bytes": total_uncompressed,
        "root_entries": dict(roots.most_common()),
        "extensions": dict(extensions.most_common()),
        "license_files": sorted(set(license_files)),
        "possible_secret_files": sorted(set(secret_files)),
        "unsafe_paths": sorted(set(unsafe_paths)),
        "extraction_performed": False,
        "network_access": False,
    }


def _git(path: Path, *args: str, timeout: int = 10) -> str:
    result = subprocess.run(
        ["git", "-C", str(path), *args],
        check=False, capture_output=True, text=True, timeout=timeout,
        encoding="utf-8", errors="replace",
    )
    if result.returncode:
        raise SourceToolError(result.stderr.strip() or "Git command failed")
    return result.stdout.strip()


def inspect_repository(repository_path: str | Path, *, now: datetime | None = None) -> dict[str, Any]:
    """Read local Git metadata only; never fetch, push, checkout or mutate."""
    path = Path(repository_path).expanduser().resolve(strict=True)
    if not path.is_dir():
        raise SourceToolError("Repository path must be a directory")
    top = Path(_git(path, "rev-parse", "--show-toplevel")).resolve()
    if top != path:
        path = top
    branch = _git(path, "branch", "--show-current") or "DETACHED"
    head = _git(path, "rev-parse", "HEAD")
    status_lines = _git(path, "status", "--porcelain=v1", "--untracked-files=normal").splitlines()
    timestamps = _git(path, "log", "--since=30.days.ago", "--format=%aI").splitlines()
    current = now or datetime.now(timezone.utc)
    if current.tzinfo is None:
        current = current.replace(tzinfo=timezone.utc)
    dates = []
    for value in timestamps:
        try:
            parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
            dates.append(parsed if parsed.tzinfo else parsed.replace(tzinfo=timezone.utc))
        except ValueError:
            continue
    count_3d = sum(date >= current - timedelta(days=3) for date in dates)
    count_30d = sum(date >= current - timedelta(days=30) for date in dates)
    tracked = _git(path, "ls-files", "-z").split("\0")
    languages = Counter(
        LANGUAGE_SUFFIXES.get(Path(name).suffix.lower(), "Other")
        for name in tracked if name and Path(name).suffix
    )
    return {
        "repository": path.name,
        "path": str(path),
        "branch": branch,
        "head": head,
        "tracked_file_count": len([name for name in tracked if name]),
        "working_tree_change_count": len(status_lines),
        "commit_count_3d": count_3d,
        "commit_count_30d": count_30d,
        "activity_weight": 5 * count_3d + count_30d,
        "language_counts": dict(languages.most_common()),
        "remote_access": False,
        "mutated": False,
    }


def _tokens(value: str) -> set[str]:
    return set(re.findall(r"\w+", value.casefold(), flags=re.UNICODE))


def curate_text_records(
    records: list[str], *, similarity_threshold: float = 1.0, max_records: int = 5000
) -> dict[str, Any]:
    """Deterministic local deduplication using token-set Jaccard similarity.

    Threshold 1.0 performs exact token-set deduplication. Lower thresholds
    perform near-duplicate filtering. Input order is preserved.
    """
    if not isinstance(records, list) or any(not isinstance(item, str) for item in records):
        raise SourceToolError("records must be a list of strings")
    if len(records) > max_records:
        raise SourceToolError(f"Record limit exceeded ({max_records})")
    if not 0.5 <= similarity_threshold <= 1.0:
        raise SourceToolError("similarity_threshold must be between 0.5 and 1.0")
    kept: list[str] = []
    token_sets: list[set[str]] = []
    duplicate_indexes: list[int] = []
    empty_indexes: list[int] = []
    for index, record in enumerate(records):
        tokens = _tokens(record)
        if not tokens:
            empty_indexes.append(index)
            continue
        duplicate = False
        for previous in token_sets:
            union = tokens | previous
            score = len(tokens & previous) / len(union) if union else 1.0
            if score >= similarity_threshold:
                duplicate = True
                break
        if duplicate:
            duplicate_indexes.append(index)
        else:
            kept.append(record)
            token_sets.append(tokens)
    return {
        "records": kept,
        "input_count": len(records),
        "output_count": len(kept),
        "duplicate_indexes": duplicate_indexes,
        "empty_indexes": empty_indexes,
        "similarity_threshold": similarity_threshold,
        "algorithm": "token-set-jaccard-v1",
    }


def split_instruction_pairs(
    records: list[str], *, validation_ratio: float = 0.05, seed: int = 42
) -> dict[str, list[dict[str, str]]]:
    """Convert one-line instruction<TAB>output records into reproducible splits."""
    if not 0.0 <= validation_ratio < 1.0:
        raise SourceToolError("validation_ratio must be in [0, 1)")
    pairs: list[dict[str, str]] = []
    for line in records:
        if not isinstance(line, str) or "\n" in line or "\r" in line:
            continue
        parts = line.split("\t")
        if len(parts) == 2 and parts[0].strip() and parts[1].strip():
            pairs.append({"instruction": parts[0].strip(), "output": parts[1].strip()})
    random.Random(seed).shuffle(pairs)
    validation_size = int(len(pairs) * validation_ratio)
    return {"validation": pairs[:validation_size], "train": pairs[validation_size:]}


def safe_project_path(project_root: str | Path, relative_path: str) -> Path:
    """Resolve a project-relative path while rejecting traversal and symlinks."""
    root = Path(project_root).expanduser().resolve(strict=True)
    if not isinstance(relative_path, str) or not relative_path.strip():
        raise SourceToolError("A non-empty relative path is required")
    windows_candidate = PureWindowsPath(relative_path)
    candidate = Path(relative_path)
    if candidate.is_absolute() or windows_candidate.is_absolute() or windows_candidate.drive or "\\" in relative_path:
        raise SourceToolError("Absolute paths are not allowed")
    resolved = (root / candidate).resolve(strict=False)
    if resolved != root and root not in resolved.parents:
        raise SourceToolError("Path escapes the project root")
    current = root
    for part in candidate.parts:
        if part in {"", ".", ".."}:
            if part == "..":
                raise SourceToolError("Parent traversal is not allowed")
            continue
        current = current / part
        if current.is_symlink():
            raise SourceToolError("Symlink paths are not allowed")
    return resolved


def _write_json(data: Any) -> None:
    print(json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="EKTA local-only source tools")
    commands = parser.add_subparsers(dest="command", required=True)
    archive = commands.add_parser("inspect-archive", help="Inspect a ZIP without extracting it")
    archive.add_argument("path")
    repository = commands.add_parser("repo-activity", help="Inspect local Git activity without network access")
    repository.add_argument("path")
    dedup = commands.add_parser("deduplicate-jsonl", help="Deduplicate a JSONL file containing string records")
    dedup.add_argument("path")
    dedup.add_argument("--threshold", type=float, default=1.0)
    args = parser.parse_args(argv)
    try:
        if args.command == "inspect-archive":
            _write_json(inspect_archive(args.path))
        elif args.command == "repo-activity":
            _write_json(inspect_repository(args.path))
        elif args.command == "deduplicate-jsonl":
            path = Path(args.path).expanduser().resolve(strict=True)
            rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
            records = [row if isinstance(row, str) else row.get("text", "") if isinstance(row, dict) else "" for row in rows]
            _write_json(curate_text_records(records, similarity_threshold=args.threshold))
        return 0
    except (OSError, ValueError, zipfile.BadZipFile, subprocess.TimeoutExpired) as exc:
        raise SystemExit(f"source-tools: {exc}") from exc


if __name__ == "__main__":
    raise SystemExit(main())
