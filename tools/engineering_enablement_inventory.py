#!/usr/bin/env python3
"""Read-only, revision-bound repository inventory for YEKSOO Engineering Enablement."""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path, PurePosixPath
from typing import Any

GENERATOR_VERSION = "0.1.0"
SEARCH_ROOTS = {
    "docs", "maps", "references", "research", "taxonomy", "schemas",
    "templates", "decision-lab", "workflows", "encyclopedia",
}
SEARCH_ROOT_FILES = {
    "README.md", "CONTRIBUTING.md", "GOVERNANCE.md",
    "LICENSE-STATUS.md", "CHANGELOG.md",
}
SEARCH_EXTENSIONS = {".md", ".yml", ".yaml", ".json"}
CONCEPT_EXTENSIONS = {".md", ".yml", ".yaml", ".json"}
DOCUMENT_EXTENSIONS = {".md", ".markdown", ".mdx", ".rst"}
STRUCTURED_EXTENSIONS = {".json", ".yaml", ".yml", ".toml", ".xml", ".csv"}
SOURCE_EXTENSIONS = {
    ".py", ".pyi", ".js", ".jsx", ".ts", ".tsx", ".rs", ".go", ".java",
    ".kt", ".kts", ".c", ".h", ".cc", ".cpp", ".hpp", ".cs", ".swift",
    ".sh", ".ps1", ".html", ".css", ".sql", ".lua", ".gd", ".dart",
}
BINARY_EXTENSIONS = {
    ".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".pdf", ".zip",
    ".gz", ".tar", ".7z", ".woff", ".woff2", ".ttf", ".otf", ".mp4",
    ".mp3", ".wav", ".bin", ".exe", ".dll", ".so", ".a", ".o", ".class",
    ".jar", ".apk", ".aab", ".pyc", ".wasm", ".blend", ".stl", ".step",
    ".stp", ".3mf", ".gltf", ".glb",
}
SENSITIVE_PATH_RE = re.compile(
    r"(?:^|[._-])(?:secret|secrets|credential|credentials|private[-_]?key|"
    r"token|password|passwd|id_rsa|id_ed25519)(?:$|[._-])",
    re.IGNORECASE,
)


class InventoryError(RuntimeError):
    """Raised when a repository or Git revision cannot be inspected."""


def _git(root: Path, *args: str) -> bytes:
    try:
        result = subprocess.run(
            ["git", *args],
            cwd=root,
            check=True,
            capture_output=True,
        )
    except FileNotFoundError as exc:
        raise InventoryError("Git executable is not available") from exc
    except subprocess.CalledProcessError as exc:
        detail = exc.stderr.decode("utf-8", errors="replace").strip()
        raise InventoryError(detail or f"Git command failed: {' '.join(args)}") from exc
    return result.stdout


def _resolve_revision(root: Path, revision: str) -> str:
    output = _git(root, "rev-parse", "--verify", "--end-of-options", f"{revision}^{{commit}}")
    return output.decode("ascii").strip()


def _tree_entries(root: Path, revision: str) -> list[dict[str, Any]]:
    raw = _git(root, "ls-tree", "-r", "-l", "-z", "--full-tree", revision)
    result: list[dict[str, Any]] = []
    for record in raw.split(b"\0"):
        if not record:
            continue
        try:
            metadata, raw_path = record.split(b"\t", 1)
            mode, object_type, object_sha, size_text = metadata.decode("ascii").split(" ", 3)
        except (ValueError, UnicodeDecodeError) as exc:
            raise InventoryError("Git returned an unrecognized tree entry") from exc
        size_text = size_text.strip()
        size = None if size_text == "-" else int(size_text)
        path = raw_path.decode("utf-8", errors="surrogateescape")
        result.append({
            "path": path,
            "mode": mode,
            "object_type": object_type,
            "object_sha": object_sha,
            "size_bytes": size,
        })
    return sorted(result, key=lambda item: item["path"])


def _category(path: str, mode: str, object_type: str) -> str:
    if object_type == "commit":
        return "submodule"
    if mode == "120000":
        return "symlink"
    parts = PurePosixPath(path).parts
    lowered = {part.casefold() for part in parts}
    suffix = PurePosixPath(path).suffix.casefold()
    if lowered.intersection({"tests", "test", "__tests__"}) or PurePosixPath(path).name.startswith("test_"):
        return "test"
    if path.startswith(".github/workflows/"):
        return "workflow"
    if suffix in BINARY_EXTENSIONS:
        return "binary_asset"
    if suffix in DOCUMENT_EXTENSIONS:
        return "documentation"
    if suffix in STRUCTURED_EXTENSIONS:
        return "structured_data"
    if suffix in SOURCE_EXTENSIONS:
        return "source_code"
    if any(part.startswith(".") for part in parts) or suffix in {".ini", ".cfg", ".conf", ".lock", ".properties"}:
        return "configuration"
    return "other"


def _search_status(path: str) -> str:
    posix = PurePosixPath(path)
    suffix = posix.suffix.casefold()
    if path.startswith("encyclopedia/concepts/") and suffix in CONCEPT_EXTENSIONS:
        return "separate_concept_index"
    if suffix not in SEARCH_EXTENSIONS:
        return "not_indexed"
    if path in SEARCH_ROOT_FILES and suffix == ".md":
        return "indexed"
    if posix.parts and posix.parts[0] in SEARCH_ROOTS:
        return "indexed"
    return "not_indexed"


def _graph_status(path: str) -> str:
    posix = PurePosixPath(path)
    if path.startswith("encyclopedia/concepts/") and posix.suffix.casefold() == ".md":
        return "concept_graph_source"
    return "outside_current_graph"


def _sensitive_path_candidate(path: str) -> bool:
    parts = PurePosixPath(path).parts
    for part in parts:
        name = part.casefold()
        if name == ".env" or name.startswith(".env.") or SENSITIVE_PATH_RE.search(name):
            return True
    return False


def build_inventory(repo_root: Path, revision: str = "HEAD") -> dict[str, Any]:
    """Build deterministic inventory from a committed Git tree; never reads file contents."""
    root = Path(repo_root).resolve()
    if not root.is_dir():
        raise InventoryError(f"repository root is not a directory: {root}")
    resolved_revision = _resolve_revision(root, revision)
    entries = _tree_entries(root, resolved_revision)

    files: list[dict[str, Any]] = []
    categories: Counter[str] = Counter()
    roots: Counter[str] = Counter()
    search_counts: Counter[str] = Counter()
    graph_counts: Counter[str] = Counter()
    sensitive_paths: list[str] = []

    for entry in entries:
        path = entry["path"]
        category = _category(path, entry["mode"], entry["object_type"])
        search_status = _search_status(path)
        graph_status = _graph_status(path)
        sensitive = _sensitive_path_candidate(path)
        parts = PurePosixPath(path).parts
        top_level = parts[0] if parts else "(root)"
        categories[category] += 1
        roots[top_level] += 1
        search_counts[search_status] += 1
        graph_counts[graph_status] += 1
        if sensitive:
            sensitive_paths.append(path)
        files.append({
            **entry,
            "top_level": top_level,
            "category": category,
            "search_status": search_status,
            "graph_status": graph_status,
            "sensitive_path_candidate": sensitive,
        })

    return {
        "report_id": "YEE-REPOSITORY-INVENTORY-0001",
        "generator_version": GENERATOR_VERSION,
        "requested_revision": revision,
        "revision": resolved_revision,
        "scope": "committed_git_tree_path_and_metadata_only",
        "content_scanned": False,
        "summary": {
            "total_tracked_paths": len(files),
            "blob_count": sum(item["object_type"] == "blob" for item in files),
            "submodule_count": sum(item["object_type"] == "commit" for item in files),
            "file_categories": dict(sorted(categories.items())),
            "top_level_roots": dict(sorted(roots.items())),
            "search_coverage": dict(sorted(search_counts.items())),
            "graph_coverage": dict(sorted(graph_counts.items())),
            "sensitive_path_candidate_count": len(sensitive_paths),
        },
        "sensitive_path_candidates": sensitive_paths,
        "files": files,
        "limitations": [
            "Classification is path/extension based; file contents are not read.",
            "Sensitive-path flags are review candidates, not confirmed secret findings.",
            "Search and graph labels reproduce the documented current source-set boundaries; they do not prove runtime retrieval quality.",
            "Dependency edges, semantic references, license status and runtime reachability are not inferred by this inventory.",
        ],
    }


def render_markdown(report: dict[str, Any]) -> str:
    summary = report["summary"]
    lines = [
        "# EKTA Repository Inventory",
        "",
        f"- Revision: `{report['revision']}`",
        f"- Generator: `{report['generator_version']}`",
        f"- Scope: `{report['scope']}`",
        f"- Content scanned: `{str(report['content_scanned']).lower()}`",
        f"- Tracked paths: **{summary['total_tracked_paths']}**",
        "",
        "## File categories",
        "",
        "| Category | Count |",
        "|---|---:|",
    ]
    lines.extend(f"| {key} | {value} |" for key, value in summary["file_categories"].items())
    lines.extend(["", "## Search coverage", "", "| Status | Count |", "|---|---:|"])
    lines.extend(f"| {key} | {value} |" for key, value in summary["search_coverage"].items())
    lines.extend(["", "## Graph coverage", "", "| Status | Count |", "|---|---:|"])
    lines.extend(f"| {key} | {value} |" for key, value in summary["graph_coverage"].items())
    lines.extend(["", "## Top-level roots", "", "| Root | Tracked paths |", "|---|---:|"])
    lines.extend(f"| `{key}` | {value} |" for key, value in summary["top_level_roots"].items())
    lines.extend(["", "## Sensitive-path candidates", ""])
    if report["sensitive_path_candidates"]:
        lines.extend(f"- `{path}`" for path in report["sensitive_path_candidates"])
    else:
        lines.append("None detected by path-only rules.")
    lines.extend(["", "## Limitations", ""])
    lines.extend(f"- {item}" for item in report["limitations"])
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--revision", default="HEAD")
    parser.add_argument("--format", choices=("json", "markdown"), default="json")
    parser.add_argument("--output", type=Path, help="optional output file; stdout is the default")
    args = parser.parse_args()
    try:
        report = build_inventory(args.root, args.revision)
    except InventoryError as exc:
        print(f"Repository inventory: FAIL: {exc}", file=sys.stderr)
        return 2

    rendered = (
        json.dumps(report, ensure_ascii=True, indent=2) + "\n"
        if args.format == "json"
        else render_markdown(report)
    )
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
        print(f"Repository inventory written to {args.output}")
    else:
        sys.stdout.write(rendered)
    return 0


if __name__ == "__main__":
    sys.exit(main())
