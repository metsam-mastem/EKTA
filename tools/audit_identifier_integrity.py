#!/usr/bin/env python3
"""Read-only inventory of EKTA identifier declarations and references.

The scanner reports duplicate declarations and unresolved references across
tracked text records. It never allocates, edits, renumbers, or promotes IDs.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any, Iterable

import yaml

ROOT = Path(__file__).resolve().parents[1]
ID_RE = re.compile(r"\bEKTA-(?:[A-Z0-9]+-)*[A-Z0-9]+-\d{3,6}(?:-\d{2}-\d{2})?\b")
ID_FULL_RE = re.compile(r"^EKTA-(?:[A-Z0-9]+-)*[A-Z0-9]+-\d{3,6}(?:-\d{2}-\d{2})?$")
DEFINITION_LABEL_RE = re.compile(
    r"^\s*\*{0,2}(?:(?:Document|Record|Specification|Workflow|Workstream|Project|Decision|"
    r"Architecture|Evidence|Test|Case|Contract|Work\s+package|Audit|Archive|"
    r"Procedure|Continuity|Protocol|Research(?:\s+record)?|Model)(?:\s+ID)?|ID):?"
    r"\*{0,2}\s*:?\s*`?(EKTA-(?:[A-Z0-9]+-)*[A-Z0-9]+-\d{3,6}(?:-\d{2}-\d{2})?)`?"
)
TEXT_SUFFIXES = {
    ".md", ".markdown", ".mdx", ".rst", ".txt", ".json", ".yaml", ".yml",
    ".toml", ".py", ".rs", ".html", ".js", ".ts", ".xml", ".csv", ".sh",
    ".ps1", ".ini", ".cfg",
}
FIXTURE_DIRS = {"tests", "templates", "examples"}
REFERENCE_KEY_RE = re.compile(
    r"(?:^|_)(?:source|target|subject|object|concept|document|evidence|claim|"
    r"requirement|decision|component|test|asset|parent|related|supersedes|"
    r"project|workstream|territory|domain|layer|record)_ids?$",
    re.IGNORECASE,
)


def _is_fixture(path: str) -> bool:
    parts = {part.casefold() for part in Path(path).parts}
    return bool(parts & FIXTURE_DIRS)


def _add_ids(value: Any, destination: set[str]) -> None:
    if isinstance(value, str):
        destination.update(match.group(0) for match in ID_RE.finditer(value))
    elif isinstance(value, list):
        for item in value:
            _add_ids(item, destination)


def _walk_structured(
    value: Any,
    declarations: set[str],
    references: set[str],
    registrations: set[str],
) -> None:
    if isinstance(value, dict):
        for key, child in value.items():
            key_text = str(key).casefold()
            if key_text == "atlas_id" and isinstance(child, str) and ID_FULL_RE.fullmatch(child):
                # Catalogs may refer to an atlas declared by the canonical AoA registry.
                registrations.add(child)
            elif key_text in {"id", "manifest_id", "map_id", "model_id", "catalog_id"} and isinstance(child, str) and ID_FULL_RE.fullmatch(child):
                if "EXAMPLE" in child:
                    registrations.add(child)
                else:
                    declarations.add(child)
            elif key_text.endswith("_id") or key_text.endswith("_ids"):
                _add_ids(child, references)
            _walk_structured(child, declarations, references, registrations)
    elif isinstance(value, list):
        for item in value:
            _walk_structured(item, declarations, references, registrations)


def _markdown_front_matter(text: str) -> Any:
    match = re.match(r"\A---\s*\n(.*?)\n---\s*(?:\n|$)", text, re.DOTALL)
    if not match:
        return None
    try:
        return yaml.safe_load(match.group(1))
    except yaml.YAMLError:
        return None


def _markdown_registered_ids(text: str, registrations: set[str]) -> None:
    lines = text.splitlines()
    for index, line in enumerate(lines[:-1]):
        if "|" not in line:
            continue
        header = [cell.strip().strip("*").casefold() for cell in line.strip().strip("|").split("|")]
        id_columns = [
            i for i, cell in enumerate(header)
            if cell in {"id", "identifier", "record id", "document id", "source id", "evidence id", "work package id"}
        ]
        if not id_columns:
            continue
        column = id_columns[0]
        for row in lines[index + 1:]:
            if "|" not in row:
                break
            cells = [cell.strip().strip("`") for cell in row.strip().strip("|").split("|")]
            if len(cells) <= column:
                continue
            candidate = cells[column]
            if ID_FULL_RE.fullmatch(candidate):
                registrations.add(candidate)


def _tracked_paths(root: Path) -> list[str]:
    result = subprocess.run(
        ["git", "ls-files", "-z"],
        cwd=root,
        check=True,
        capture_output=True,
    )
    return sorted(item.decode("utf-8") for item in result.stdout.split(b"\0") if item)


def scan_repository(root: Path, tracked_paths: Iterable[str] | None = None) -> dict[str, Any]:
    """Scan tracked text files, or a supplied deterministic path list for tests."""
    root = Path(root).resolve()
    paths = list(tracked_paths) if tracked_paths is not None else _tracked_paths(root)
    declarations_by_id: dict[str, set[str]] = defaultdict(set)
    references_by_id: dict[str, set[str]] = defaultdict(set)
    registrations_by_id: dict[str, set[str]] = defaultdict(set)
    scanned_text_files = 0
    analyzed_files = 0
    skipped_fixture_files = 0
    parse_errors: list[str] = []

    for relative in sorted(set(paths)):
        path = root / relative
        if path.suffix.casefold() not in TEXT_SUFFIXES or not path.is_file():
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        scanned_text_files += 1
        if _is_fixture(relative):
            skipped_fixture_files += 1
            continue
        analyzed_files += 1

        local_declarations: set[str] = set()
        local_registrations: set[str] = set()
        local_references: set[str] = {
            match.group(0) for match in ID_RE.finditer(text)
        }

        suffix = path.suffix.casefold()
        structured: Any = None
        try:
            if suffix == ".json":
                structured = json.loads(text)
            elif suffix in {".yaml", ".yml"}:
                structured = yaml.safe_load(text)
            elif suffix in {".md", ".markdown", ".mdx", ".rst"}:
                structured = _markdown_front_matter(text)
        except (json.JSONDecodeError, yaml.YAMLError) as exc:
            parse_errors.append(f"{relative}: {exc.__class__.__name__}")

        _walk_structured(structured, local_declarations, local_references, local_registrations)
        # EAIR is the canonical owner of registry_id; protocol IDs are declared by their protocol records.
        if relative == "registry/asset-intelligence/registry.json" and isinstance(structured, dict):
            registry_id = structured.get("registry_id")
            if isinstance(registry_id, str) and ID_FULL_RE.fullmatch(registry_id):
                local_declarations.add(registry_id)\n        # The Atlas of Atlases registry is the canonical owner of atlas IDs.
        if relative == "registry/atlases.json" and isinstance(structured, dict):
            for atlas in structured.get("entries", []):
                atlas_id = atlas.get("atlas_id") if isinstance(atlas, dict) else None
                if isinstance(atlas_id, str) and ID_FULL_RE.fullmatch(atlas_id):
                    local_declarations.add(atlas_id)
        # PMCS project records own their canonical identity in the root project_id field.
        # Other project_id fields remain references; only the governed registry path declares one.
        if suffix in {".yaml", ".yml"} and relative.startswith("upds/pmcs/projects/") and isinstance(structured, dict):
            project_id = structured.get("project_id")
            if isinstance(project_id, str) and ID_FULL_RE.fullmatch(project_id) and "EXAMPLE" not in project_id:
                local_declarations.add(project_id)
        if suffix in {".md", ".markdown", ".mdx", ".rst"}:
            for line in text.splitlines():
                match = DEFINITION_LABEL_RE.match(line)
                if match:
                    local_declarations.add(match.group(1))
            _markdown_registered_ids(text, local_registrations)
            in_code_fence = False
            for line in text.splitlines():
                if line.strip().startswith(chr(96) * 3):
                    in_code_fence = not in_code_fence
                    continue
                if in_code_fence:
                    local_registrations.update(
                        match.group(0) for match in ID_RE.finditer(line)
                    )
        elif suffix == ".html":
            local_registrations.update(local_references)

        for identifier in local_declarations:
            declarations_by_id[identifier].add(relative)
        for identifier in local_registrations:
            registrations_by_id[identifier].add(relative)
        for identifier in local_references:
            references_by_id[identifier].add(relative)

    duplicates = {
        identifier: sorted(files)
        for identifier, files in sorted(declarations_by_id.items())
        if len(files) > 1
    }
    known_ids = set(declarations_by_id) | set(registrations_by_id)
    unresolved = {
        identifier: sorted(files)
        for identifier, files in sorted(references_by_id.items())
        if identifier not in known_ids
    }
    namespace_counts: dict[str, int] = {}
    for identifier in declarations_by_id:
        namespace = identifier.rsplit("-", 1)[0]
        namespace_counts[namespace] = namespace_counts.get(namespace, 0) + 1

    try:
        tree_sha = subprocess.run(
            ["git", "rev-parse", "HEAD"], cwd=root, check=True,
            capture_output=True, text=True,
        ).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        tree_sha = None

    return {
        "tree_sha": tree_sha,
        "tracked_paths_considered": len(set(paths)),
        "text_files_scanned": scanned_text_files,
        "canonical_files_analyzed": analyzed_files,
        "fixture_files_excluded_from_identity_index": skipped_fixture_files,
        "declaration_count": sum(len(files) for files in declarations_by_id.values()),
        "unique_declared_ids": len(declarations_by_id),
        "reference_count": sum(len(files) for files in references_by_id.values()),
        "duplicate_declarations": duplicates,
        "registered_ids": sorted(registrations_by_id),
        "unresolved_references": unresolved,
        "namespace_declaration_counts": dict(sorted(namespace_counts.items())),
        "parse_errors": sorted(parse_errors),
        "declared_ids": sorted(declarations_by_id),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--strict-references", action="store_true",
                        help="also return failure when any unresolved reference is found")
    parser.add_argument("--output", type=Path,
                        help="optional path for a machine-readable JSON report")
    args = parser.parse_args()
    report = scan_repository(ROOT)
    rendered = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")
    if report["duplicate_declarations"] or report["parse_errors"]:
        return 1
    if args.strict_references and report["unresolved_references"]:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
