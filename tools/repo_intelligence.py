#!/usr/bin/env python3
"""Build bounded, deterministic analysis bundles and architecture maps for EKTA."""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
import os
import subprocess
from collections import Counter
from pathlib import Path
from typing import Iterable

TEXT_SUFFIXES = {".md", ".py", ".json", ".yml", ".yaml", ".toml", ".mmd", ".sh", ".js", ".jsx", ".ts", ".tsx", ".rs", ".go", ".java", ".c", ".h", ".cpp", ".cs", ".html", ".css", ".sql", ".xml", ".txt", ".ini", ".cfg", ".gitignore", ".gitmodules", ".ps1", ".properties"}
IGNORED_PARTS = {".git", ".venv", "venv", "__pycache__", "node_modules", "build", "dist", "coverage", ".pytest_cache", ".mypy_cache", ".ruff_cache", ".tox", ".next", ".idea"}
QUICK_FILES = {"README.md", "AGENTS.md", "CONTRIBUTING.md", "GOVERNANCE.md", "pyproject.toml", ".gitmodules", ".gitignore", "docs/REPOSITORY_MAP.md", "docs/UNIFIED_ARCHITECTURE.md", "docs/REPOSITORY_INTEGRATION_MAP.yml", "docs/REPOSITORY_COVERAGE.md", "runtime/ekta_runtime/cli.py"}


def _git_files(root: Path) -> list[str]:
    try:
        result = subprocess.run(["git", "-C", str(root), "ls-files", "-z"], check=False, capture_output=True, timeout=15)
        if result.returncode == 0:
            return sorted(item.decode("utf-8", "surrogateescape") for item in result.stdout.split(b"\0") if item)
    except (OSError, subprocess.SubprocessError):
        pass
    paths: list[str] = []
    for current, dirs, files in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d not in IGNORED_PARTS)
        for name in files:
            paths.append((Path(current) / name).relative_to(root).as_posix())
    return sorted(paths)


def _is_ignored(path: str) -> bool:
    return any(part in IGNORED_PARTS for part in Path(path).parts)


def _is_text_path(path: str) -> bool:
    candidate = Path(path)
    return candidate.suffix.lower() in TEXT_SUFFIXES or candidate.name in {"Dockerfile", "Makefile", "LICENSE", "NOTICE", ".gitignore", ".gitmodules"}


def _profile_match(path: str, profile: str) -> bool:
    if profile == "full":
        return True
    if profile == "quick":
        return path in QUICK_FILES
    if path in QUICK_FILES:
        return True
    p = Path(path)
    if path.startswith("architecture/"):
        return p.suffix.lower() in {".md", ".mmd", ".yml", ".yaml", ".json"}
    if path.startswith("runtime/ekta_runtime/") and p.suffix == ".py":
        return True
    if path.startswith("orchestration/") and p.suffix.lower() in {".yml", ".yaml"}:
        return True
    if path.startswith(("taxonomy/", "schemas/")):
        return _is_text_path(path)
    if path.startswith(".github/workflows/"):
        return p.suffix.lower() in {".yml", ".yaml"}
    if path.startswith("tests/") and p.name.startswith("test_") and p.suffix == ".py":
        return True
    return False


def _read_text(path: Path, max_bytes: int) -> tuple[str | None, str | None, int]:
    try:
        size = path.stat().st_size
        if size > max_bytes:
            return None, "file_too_large", size
        raw = path.read_bytes()
        if b"\0" in raw:
            return None, "binary", size
        return raw.decode("utf-8"), None, size
    except UnicodeDecodeError:
        return None, "non_utf8", path.stat().st_size if path.exists() else 0
    except OSError:
        return None, "unreadable", 0


def _module_index(paths: Iterable[str]) -> dict[str, str]:
    result: dict[str, str] = {}
    for path in paths:
        if not path.endswith(".py"):
            continue
        if path.startswith("runtime/"):
            relative = path[len("runtime/"):-3]
        elif path.startswith("tools/"):
            relative = path[len("tools/"):-3]
        else:
            continue
        if relative.endswith("/__init__"):
            relative = relative[:-9]
        elif relative == "__init__":
            relative = ""
        module = relative.replace("/", ".").strip(".")
        if module:
            result[module] = path
    return result


def _python_import_graph(root: Path, paths: list[str]) -> dict:
    modules = _module_index(paths)
    edges: set[tuple[str, str]] = set()
    external: Counter[str] = Counter()
    parse_errors: list[str] = []
    for module, relpath in sorted(modules.items()):
        source, reason, _ = _read_text(root / relpath, 512 * 1024)
        if reason or source is None:
            continue
        try:
            tree = ast.parse(source, filename=relpath)
        except SyntaxError:
            parse_errors.append(relpath)
            continue
        package = module if relpath.endswith("/__init__.py") else module.rpartition(".")[0]
        for node in ast.walk(tree):
            candidates: list[str] = []
            if isinstance(node, ast.Import):
                candidates.extend(alias.name for alias in node.names)
            elif isinstance(node, ast.ImportFrom):
                if node.level:
                    base_parts = package.split(".") if package else []
                    keep = max(0, len(base_parts) - node.level + 1)
                    base = base_parts[:keep]
                    if node.module:
                        base.extend(node.module.split("."))
                    prefix = ".".join(base)
                else:
                    prefix = node.module or ""
                if prefix:
                    candidates.append(prefix)
                candidates.extend(".".join(filter(None, (prefix, alias.name))) for alias in node.names if alias.name != "*")
            for candidate in candidates:
                target = candidate
                while target and target not in modules:
                    target = target.rpartition(".")[0]
                if target:
                    if modules[target] != relpath:
                        edges.add((relpath, modules[target]))
                elif candidate and not candidate.startswith("."):
                    external[candidate.split(".", 1)[0]] += 1
    return {
        "method": "python_ast_static_imports",
        "module_count": len(modules),
        "edge_count": len(edges),
        "edges": [{"source": source, "target": target} for source, target in sorted(edges)],
        "external_import_roots": [{"module": name, "references": count} for name, count in sorted(external.items())],
        "parse_errors": sorted(parse_errors),
        "limitations": ["Static Python imports only; dynamic imports and runtime plugin loading are not resolved.", "Third-party imports are listed as roots, not proven installed dependencies."],
    }


def _structure_diagram(paths: list[str], max_nodes: int) -> str:
    counts: Counter[str] = Counter()
    for path in paths:
        parts = Path(path).parts
        for depth in range(1, min(3, len(parts))):
            counts["/".join(parts[:depth])] += 1
    selected = sorted(counts, key=lambda item: (item.count("/"), -counts[item], item))[:max_nodes]
    selected_set = set(selected)
    lines = ["flowchart TD", '  root["EKTA repository"]']
    for directory in sorted(selected, key=lambda item: (item.count("/"), item)):
        parent = directory.rpartition("/")[0]
        node_id = "d_" + hashlib.sha1(directory.encode()).hexdigest()[:10]
        parent_ref = "root" if not parent else "d_" + hashlib.sha1(parent.encode()).hexdigest()[:10]
        label = directory.rsplit("/", 1)[-1].replace('"', "'")
        lines.append(f'  {node_id}["{label}<br/>{counts[directory]} paths"]')
        if not parent or parent in selected_set:
            lines.append(f"  {parent_ref} --> {node_id}")
    return "\n".join(lines) + "\n"


def _imports_diagram(graph: dict, max_edges: int = 120) -> str:
    edges = graph["edges"][:max_edges]
    nodes = sorted({item[key] for item in edges for key in ("source", "target")})
    lines = ["flowchart LR"]
    for path in nodes:
        node_id = "n_" + hashlib.sha1(path.encode()).hexdigest()[:10]
        lines.append(f'  {node_id}["{path.replace(chr(34), chr(39))}"]')
    for edge in edges:
        source = "n_" + hashlib.sha1(edge["source"].encode()).hexdigest()[:10]
        target = "n_" + hashlib.sha1(edge["target"].encode()).hexdigest()[:10]
        lines.append(f"  {source} --> {target}")
    if graph["edge_count"] > max_edges:
        lines.append(f'  more["{graph["edge_count"] - max_edges} additional edges in dependency-graph.json"]')
    return "\n".join(lines) + "\n"


def _write_bundle(items: list[tuple[str, str]], destination: Path, chunk_chars: int) -> list[str]:
    if chunk_chars < 256:
        raise ValueError("chunk_chars must be at least 256 to preserve source boundaries")

    destination.mkdir(parents=True, exist_ok=True)
    chunks: list[str] = []
    current: list[str] = []
    current_size = 0

    def flush() -> None:
        nonlocal current, current_size
        if current:
            chunks.append("".join(current))
            current, current_size = [], 0

    for path, content in items:
        offset = 0
        first_empty_segment = not content
        while offset < len(content) or first_empty_segment:
            first_empty_segment = False
            end = min(len(content), offset + chunk_chars)
            if end < len(content):
                newline = content.rfind("\n", offset, end)
                if newline > offset:
                    end = newline + 1

            while True:
                label = f"===== FILE: {path} [chars {offset + 1}-{end}/{len(content)}] =====\n"
                block = f"\n\n{label}{content[offset:end]}\n"
                if len(block) <= chunk_chars:
                    break
                end -= 1
                if end <= offset:
                    raise ValueError(f"chunk_chars is too small for source path: {path}")

            if current and current_size + len(block) > chunk_chars:
                flush()
            current.append(block)
            current_size += len(block)
            offset = end

    flush()
    names: list[str] = []
    for index, content in enumerate(chunks, 1):
        name = f"part-{index:04d}.txt"
        (destination / name).write_text(content, encoding="utf-8")
        names.append(name)
    return names

def build(root: Path, output: Path, profile: str, max_file_bytes: int, max_total_chars: int, chunk_chars: int, max_diagram_nodes: int) -> dict:
    root = Path(root).expanduser().resolve()
    output = Path(output).expanduser().resolve()
    build_dir = root / "build"
    if build_dir.is_symlink():
        raise ValueError("repository build/ directory must not be a symlink")
    build_root = build_dir.resolve()
    if build_root != build_dir:
        raise ValueError("repository build/ directory must resolve to the repository-local build path")
    if output != build_root and build_root not in output.parents:
        raise ValueError("repository intelligence output must stay inside the ignored build/ directory")
    if chunk_chars < 256:
        raise ValueError("chunk_chars must be at least 256")

    all_paths = [p for p in _git_files(root) if not _is_ignored(p)]
    selected = [p for p in all_paths if _is_text_path(p) and _profile_match(p, profile) and not _is_ignored(p)]
    included: list[tuple[str, str]] = []
    skipped: list[dict] = []
    total_chars = 0
    for relpath in selected:
        content, reason, size = _read_text(root / relpath, max_file_bytes)
        if reason:
            skipped.append({"path": relpath, "reason": reason, "size_bytes": size})
            continue
        assert content is not None
        remaining = max_total_chars - total_chars
        if remaining <= 0:
            skipped.append({"path": relpath, "reason": "total_character_budget", "size_bytes": size})
            continue
        if len(content) > remaining:
            content = content[:remaining]
            skipped.append({"path": relpath, "reason": "truncated_total_character_budget", "size_bytes": size})
        included.append((relpath, content))
        total_chars += len(content)

    output.mkdir(parents=True, exist_ok=True)
    bundle_names = _write_bundle(included, output / "gitingest" / profile, chunk_chars)
    graph = _python_import_graph(root, all_paths)
    (output / "dependency-graph.json").write_text(json.dumps(graph, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    diagrams = output / "diagrams"
    diagrams.mkdir(parents=True, exist_ok=True)
    (diagrams / "repository-structure.mmd").write_text(_structure_diagram(all_paths, max_diagram_nodes), encoding="utf-8")
    (diagrams / "python-imports.mmd").write_text(_imports_diagram(graph), encoding="utf-8")

    sizes = []
    for relpath in all_paths:
        try:
            sizes.append((relpath, (root / relpath).stat().st_size))
        except OSError:
            continue
    extensions = Counter(Path(p).suffix.lower() or "[no-extension]" for p in all_paths)
    top_level = Counter(Path(p).parts[0] if len(Path(p).parts) > 1 else "[root]" for p in all_paths)
    manifest = {
        "schema_version": "1.0.0",
        "profile": profile,
        "source": "git_ls_files_with_worktree_fallback",
        "source_file_count": len(all_paths),
        "selected_text_file_count": len(selected),
        "included_file_count": len(included),
        "included_character_count": total_chars,
        "skipped": skipped,
        "largest_tracked_files": [{"path": path, "size_bytes": size} for path, size in sorted(sizes, key=lambda item: (-item[1], item[0]))[:30]],
        "extension_counts": dict(sorted(extensions.items())),
        "top_level_path_counts": dict(sorted(top_level.items())),
        "included_files": [{"path": path, "size_bytes": (root / path).stat().st_size, "sha256": hashlib.sha256((root / path).read_bytes()).hexdigest()} for path, _ in included],
        "gitingest_bundle_parts": bundle_names,
        "diagram_files": ["diagrams/repository-structure.mmd", "diagrams/python-imports.mmd", "dependency-graph.json"],
        "limitations": ["This tool prepares bounded local inputs; it does not call GitIngest or GitDiagram.", "GitDiagram's hosted service may still inspect repository-wide context; use generated maps as focused references.", "Files ignored by Git are not part of the tracked-file inventory when git ls-files is available.", "The tool never deletes, renames, rewrites, or changes tracked source files."],
    }
    (output / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    summary = {"profile": profile, "tracked_files": len(all_paths), "selected_text_files": len(selected), "included_files": len(included), "skipped_files": len(skipped), "bundle_parts": len(bundle_names), "output": str(output), "python_import_edges": graph["edge_count"]}
    (output / "SUMMARY.md").write_text("# EKTA Repository Intelligence\n\n" + "\n".join(f"- **{key.replace('_', ' ').title()}:** {value}" for key, value in summary.items()) + "\n\nGenerated locally. Source files are read-only; generated artifacts belong in the ignored build directory.\n", encoding="utf-8")
    return summary


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--output", type=Path, default=None)
    parser.add_argument("--profile", choices=("quick", "architecture", "full"), default="quick")
    parser.add_argument("--max-file-bytes", type=int, default=256 * 1024)
    parser.add_argument("--max-total-chars", type=int, default=2_000_000)
    parser.add_argument("--chunk-chars", type=int, default=180_000)
    parser.add_argument("--max-diagram-nodes", type=int, default=100)
    args = parser.parse_args(argv)
    if min(args.max_file_bytes, args.max_total_chars, args.chunk_chars, args.max_diagram_nodes) <= 0:
        parser.error("all size and node limits must be positive")
    output = args.output or args.root / "build" / "repo-intelligence"
    summary = build(args.root, output, args.profile, args.max_file_bytes, args.max_total_chars, args.chunk_chars, args.max_diagram_nodes)
    print(json.dumps(summary, ensure_ascii=False, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
