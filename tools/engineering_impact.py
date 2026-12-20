#!/usr/bin/env python3
"""Build a read-only, revision-bound change-impact report for EKTA."""
from __future__ import annotations

import argparse
import ast
import json
import subprocess
import sys
from collections import defaultdict, deque
from pathlib import Path, PurePosixPath
from typing import Any

try:
    from .capability_genome import GenomeError, build_genome
except ImportError:  # Direct execution: python tools/engineering_impact.py
    from capability_genome import GenomeError, build_genome

GENERATOR_VERSION = "0.1.0"
RELATIONS = {"depends_on", "uses_contract", "implemented_by", "documented_by"}


class ImpactError(RuntimeError):
    """Raised when an exact-revision impact report cannot be built."""


def _git(root: Path, *args: str) -> bytes:
    try:
        result = subprocess.run(
            ["git", *args], cwd=root, check=True, capture_output=True, timeout=60
        )
    except FileNotFoundError as exc:
        raise ImpactError("Git executable is not available") from exc
    except subprocess.CalledProcessError as exc:
        detail = exc.stderr.decode("utf-8", errors="replace").strip()
        raise ImpactError(detail or f"Git command failed: {' '.join(args)}") from exc
    except subprocess.TimeoutExpired as exc:
        raise ImpactError(f"Git command timed out: {' '.join(args)}") from exc
    return result.stdout


def _resolve_revision(root: Path, revision: str) -> str:
    if not revision or revision.startswith("-"):
        raise ImpactError(f"invalid revision: {revision!r}")
    return _git(root, "rev-parse", "--verify", "--end-of-options", f"{revision}^{{commit}}").decode("ascii").strip()


def _changed_files(root: Path, base: str, head: str) -> list[dict[str, str]]:
    raw = _git(root, "diff", "--name-status", "-z", "--find-renames", base, head, "--")
    tokens = raw.decode("utf-8", errors="surrogateescape").split("\0")
    result: list[dict[str, str]] = []
    index = 0
    while index < len(tokens) and tokens[index]:
        status = tokens[index]
        index += 1
        if status.startswith(("R", "C")):
            if index + 1 >= len(tokens):
                raise ImpactError("Git returned a truncated rename/copy record")
            previous_path, path = tokens[index], tokens[index + 1]
            index += 2
            result.append({"status": status, "path": path, "previous_path": previous_path})
        else:
            if index >= len(tokens):
                raise ImpactError("Git returned a truncated change record")
            path = tokens[index]
            index += 1
            result.append({"status": status, "path": path})
    return sorted(result, key=lambda item: (item["path"], item["status"], item.get("previous_path", "")))


def _module_index(paths: list[str]) -> dict[str, str]:
    modules: dict[str, str] = {}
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
            modules[module] = path
    return modules


def _python_import_graph(root: Path, revision: str) -> dict[str, Any]:
    raw_paths = _git(root, "ls-tree", "-r", "--name-only", "-z", revision)
    paths = [item.decode("utf-8", errors="surrogateescape") for item in raw_paths.split(b"\0") if item]
    modules = _module_index(paths)
    edges: set[tuple[str, str]] = set()
    parse_errors: list[str] = []
    for module, relpath in sorted(modules.items()):
        try:
            source = _git(root, "show", f"{revision}:{relpath}").decode("utf-8")
        except UnicodeDecodeError:
            parse_errors.append(relpath)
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
                candidates.extend(
                    ".".join(filter(None, (prefix, alias.name)))
                    for alias in node.names if alias.name != "*"
                )
            for candidate in candidates:
                target = candidate
                while target and target not in modules:
                    target = target.rpartition(".")[0]
                if target and modules[target] != relpath:
                    edges.add((relpath, modules[target]))
    return {
        "paths": sorted(set(modules.values())),
        "edges": [{"source": source, "target": target} for source, target in sorted(edges)],
        "parse_errors": sorted(parse_errors),
    }


def _add_reason(target: dict[str, set[str]], key: str, reason: str) -> None:
    target.setdefault(key, set()).add(reason)


def _propagate(
    seeds: set[str], reverse_edges: dict[str, set[str]], reasons: dict[str, set[str]],
    reason_prefix: str,
) -> set[str]:
    visited = set(seeds)
    queue = deque(sorted(seeds))
    while queue:
        target = queue.popleft()
        for source in sorted(reverse_edges.get(target, set())):
            _add_reason(reasons, source, f"{reason_prefix}:{target}")
            if source not in visited:
                visited.add(source)
                queue.append(source)
    return visited


def analyze_impact(repo_root: Path, base: str, head: str = "HEAD") -> dict[str, Any]:
    """Compare two ancestor-related revisions and propagate explicit/static dependencies."""
    root = Path(repo_root).resolve()
    if not root.is_dir():
        raise ValueError(f"repository root is not a directory: {root}")
    try:
        base_revision = _resolve_revision(root, base)
        head_revision = _resolve_revision(root, head)
        _git(root, "merge-base", "--is-ancestor", base_revision, head_revision)
        changes = _changed_files(root, base_revision, head_revision)
        base_genome = build_genome(root, base_revision)
        head_genome = build_genome(root, head_revision)
        base_imports = _python_import_graph(root, base_revision)
        head_imports = _python_import_graph(root, head_revision)
    except (ImpactError, GenomeError) as exc:
        raise ValueError(str(exc)) from exc

    changed_paths: set[str] = set()
    for change in changes:
        changed_paths.add(change["path"])
        if "previous_path" in change:
            changed_paths.add(change["previous_path"])

    # Use the union of both revisions so deleted imports and removed dependencies remain visible.
    python_paths = set(base_imports["paths"]) | set(head_imports["paths"])
    python_reverse: dict[str, set[str]] = defaultdict(set)
    python_edges = {
        (edge["source"], edge["target"])
        for graph in (base_imports, head_imports)
        for edge in graph["edges"]
    }
    for source, target in python_edges:
        python_reverse[target].add(source)

    path_reasons: dict[str, set[str]] = {}
    for path in changed_paths:
        _add_reason(path_reasons, path, "changed_in_revision_diff")
    python_seeds = changed_paths & python_paths
    impacted_python = _propagate(
        python_seeds, python_reverse, path_reasons, "static_python_importer_of"
    )

    # Prefer the head projection, but retain removed base nodes for deleted dependencies.
    nodes: dict[str, dict[str, Any]] = {}
    for genome in (base_genome, head_genome):
        for node in genome["nodes"]:
            nodes[node["id"]] = node
    reverse_capability: dict[str, set[str]] = defaultdict(set)
    for genome in (base_genome, head_genome):
        for edge in genome["edges"]:
            if edge["resolution"] == "resolved" and edge["relation"] in RELATIONS:
                reverse_capability[edge["target"]].add(edge["source"])

    direct_node_reasons: dict[str, set[str]] = {}
    for node_id, node in nodes.items():
        source_path = node.get("source_path")
        if source_path in changed_paths:
            _add_reason(direct_node_reasons, node_id, f"canonical_source_changed:{source_path}")
        if node.get("type") == "repository_artifact" and node.get("label") in changed_paths:
            _add_reason(direct_node_reasons, node_id, f"referenced_artifact_changed:{node['label']}")

    impacted_node_ids = _propagate(
        set(direct_node_reasons), reverse_capability, direct_node_reasons,
        "dependent_on_impacted_node",
    )

    for node_id in impacted_node_ids:
        node = nodes[node_id]
        source_path = node.get("source_path")
        if isinstance(source_path, str) and source_path:
            _add_reason(path_reasons, source_path, f"declares_impacted_capability:{node_id}")

    impacted_nodes = []
    for node_id in sorted(impacted_node_ids):
        node = nodes[node_id]
        impacted_nodes.append({
            "id": node_id,
            "type": node["type"],
            "label": node["label"],
            "impact": "DIRECT" if node_id in direct_node_reasons else "TRANSITIVE",
            "reasons": sorted(direct_node_reasons.get(node_id, set())),
        })

    # Direct node reasons are also retained on transitive nodes by the propagation map.
    for item in impacted_nodes:
        if not item["reasons"]:
            item["reasons"] = sorted(direct_node_reasons.get(item["id"], set()))
        if item["impact"] == "TRANSITIVE":
            item["reasons"] = sorted(direct_node_reasons.get(item["id"], set()) or {
                reason for reason in direct_node_reasons.get(item["id"], set())
            })

    impacted_paths = [
        {
            "path": path,
            "impact": "DIRECT" if path in changed_paths else "TRANSITIVE",
            "reasons": sorted(reasons),
        }
        for path, reasons in sorted(path_reasons.items())
    ]

    mapped_paths = set(python_paths)
    for node in nodes.values():
        source_path = node.get("source_path")
        if isinstance(source_path, str):
            mapped_paths.add(source_path)
        if node.get("type") == "repository_artifact":
            mapped_paths.add(str(node.get("label", "")))
    unmapped = sorted(path for path in changed_paths if path not in mapped_paths)

    parse_errors = sorted(
        {f"base:{path}" for path in base_imports["parse_errors"]}
        | {f"head:{path}" for path in head_imports["parse_errors"]}
    )
    unresolved_base = base_genome["summary"]["unresolved_reference_count"]
    unresolved_head = head_genome["summary"]["unresolved_reference_count"]
    limitations = [
        "Impact is a conservative static projection, not proof of runtime reachability or breakage.",
        "Python imports are resolved only for tracked modules under runtime/ and tools/; dynamic imports and runtime registration are not resolved.",
        "Capability dependencies are limited to explicit relations in the canonical Capability Genome source registries.",
        "Unmapped changed paths are retained for human review and are not assumed to be safe or irrelevant.",
        "The report does not execute changed code, install dependencies, modify canonical records or infer authorization.",
    ]
    if parse_errors:
        limitations.append("One or more tracked Python files could not be parsed; Python dependency coverage is incomplete.")
    if unresolved_base or unresolved_head:
        limitations.append("The base or head Capability Genome contains unresolved references; dependency propagation may be incomplete.")

    return {
        "report_id": "YEE-IMPACT-REPORT-0001",
        "generator_version": GENERATOR_VERSION,
        "base_revision": base_revision,
        "head_revision": head_revision,
        "analysis_scope": "canonical_capability_edges_and_static_python_imports",
        "completeness": "PARTIAL",
        "summary": {
            "changed_file_count": len(changes),
            "impacted_path_count": len(impacted_paths),
            "impacted_node_count": len(impacted_nodes),
            "unmapped_changed_path_count": len(unmapped),
            "python_dependency_edge_count": len(python_edges),
            "python_parse_error_count": len(parse_errors),
            "base_unresolved_capability_reference_count": unresolved_base,
            "head_unresolved_capability_reference_count": unresolved_head,
        },
        "changed_files": changes,
        "impacted_paths": impacted_paths,
        "impacted_nodes": impacted_nodes,
        "unmapped_changed_paths": unmapped,
        "python_parse_errors": parse_errors,
        "limitations": limitations,
    }


def render_markdown(report: dict[str, Any]) -> str:
    summary = report["summary"]
    lines = [
        "# EKTA Engineering Impact Report", "",
        f"- Base: `{report['base_revision']}`",
        f"- Head: `{report['head_revision']}`",
        f"- Scope: `{report['analysis_scope']}`",
        f"- Completeness: **{report['completeness']}**", "",
        "## Summary", "",
        "| Measure | Count |", "|---|---:|",
    ]
    for key, value in summary.items():
        lines.append(f"| {key.replace('_', ' ').title()} | {value} |")
    lines.extend(["", "## Changed files", ""])
    lines.extend(f"- `{item['status']}` `{item.get('previous_path', '') + ' → ' if 'previous_path' in item else ''}{item['path']}`" for item in report["changed_files"])
    lines.extend(["", "## Impacted paths", ""])
    lines.extend(f"- **{item['impact']}** `{item['path']}` — {', '.join(item['reasons'])}" for item in report["impacted_paths"])
    lines.extend(["", "## Impacted capability nodes", ""])
    lines.extend(f"- **{item['impact']}** `{item['id']}` — {item['label']}" for item in report["impacted_nodes"])
    lines.extend(["", "## Unmapped changed paths", ""])
    lines.extend(f"- `{path}`" for path in report["unmapped_changed_paths"])
    if not report["unmapped_changed_paths"]:
        lines.append("None.")
    lines.extend(["", "## Limitations", ""])
    lines.extend(f"- {item}" for item in report["limitations"])
    return "\n".join(lines) + "\n"


def _safe_output(root: Path, output: Path) -> Path:
    build_root = root / "build"
    if build_root.is_symlink():
        raise ValueError("build output root must not be a symlink")
    resolved_build = build_root.resolve()
    resolved_output = output.resolve()
    if resolved_output == resolved_build or resolved_build not in resolved_output.parents:
        raise ValueError("output must be inside the repository-local ignored build directory")
    return resolved_output


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--base", required=True, help="base Git commit/ref (must be an ancestor of head)")
    parser.add_argument("--head", default="HEAD")
    parser.add_argument("--format", choices=("json", "markdown"), default="json")
    parser.add_argument("--output", type=Path, help="optional output under the ignored build/ directory")
    args = parser.parse_args()
    root = args.root.resolve()
    try:
        report = analyze_impact(root, args.base, args.head)
        schema_path = root / "schemas" / "engineering-impact-report.schema.json"
        import jsonschema
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        jsonschema.Draft202012Validator(schema).validate(report)
        rendered = (
            json.dumps(report, ensure_ascii=False, indent=2) + "\n"
            if args.format == "json" else render_markdown(report)
        )
        if args.output:
            output = _safe_output(root, args.output if args.output.is_absolute() else root / args.output)
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_text(rendered, encoding="utf-8")
            print(f"Engineering impact report written to {output}")
        else:
            sys.stdout.write(rendered)
    except (ImpactError, ValueError, GenomeError, OSError, json.JSONDecodeError) as exc:
        print(f"Engineering impact: FAIL: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
