"""Offline-readiness inventory using only the Python standard library.

This is an inventory tool, not a proof that every code path is network-free.
It deliberately reports declared dependencies and network references for review.
"""
from __future__ import annotations

import configparser
import re
import tomllib
from pathlib import Path
from typing import Any


URL_PATTERN = re.compile(r"https?://[^\s\"'<>)}\]]+", re.IGNORECASE)
ACTION_PATTERN = re.compile(r"^\s*uses:\s*([^\s#]+)", re.MULTILINE)
IGNORED_PARTS = {
    ".git", ".venv", "venv", "__pycache__", "node_modules", "build", "dist",
    ".pytest_cache", ".mypy_cache",
}


class OfflineReadinessAuditor:
    """Build a deterministic report of repository-declared external dependencies."""

    def __init__(self, root: Path):
        self.root = Path(root).resolve()

    def _read_toml(self) -> dict[str, Any]:
        path = self.root / "pyproject.toml"
        if not path.is_file():
            return {}
        try:
            return tomllib.loads(path.read_text(encoding="utf-8"))
        except (OSError, tomllib.TOMLDecodeError):
            return {}

    def _python_dependencies(self) -> tuple[list[str], dict[str, list[str]]]:
        project = self._read_toml().get("project", {})
        required = project.get("dependencies", [])
        optional = project.get("optional-dependencies", {})
        return (
            sorted(str(item) for item in required),
            {
                str(group): sorted(str(item) for item in items)
                for group, items in sorted(optional.items())
                if isinstance(items, list)
            },
        )

    def _submodules(self) -> list[dict[str, str]]:
        path = self.root / ".gitmodules"
        if not path.is_file():
            return []
        parser = configparser.ConfigParser()
        try:
            parser.read(path, encoding="utf-8")
        except configparser.Error:
            return [{"path": "UNKNOWN", "url": "UNPARSEABLE .gitmodules"}]
        items = []
        for section in parser.sections():
            items.append({
                "name": section.removeprefix('submodule "').removesuffix('"'),
                "path": parser.get(section, "path", fallback=""),
                "url": parser.get(section, "url", fallback=""),
            })
        return sorted(items, key=lambda item: item["path"])

    def _workflow_actions(self) -> list[dict[str, str]]:
        root = self.root / ".github" / "workflows"
        found: list[dict[str, str]] = []
        if not root.is_dir():
            return found
        for path in sorted(root.glob("*.yml")) + sorted(root.glob("*.yaml")):
            try:
                content = path.read_text(encoding="utf-8")
            except OSError:
                continue
            for action in ACTION_PATTERN.findall(content):
                found.append({"workflow": path.relative_to(self.root).as_posix(), "uses": action})
        return found

    def _runtime_network_references(self) -> list[dict[str, Any]]:
        root = self.root / "runtime"
        found: list[dict[str, Any]] = []
        if not root.is_dir():
            return found
        for path in sorted(root.rglob("*.py")):
            if any(part in IGNORED_PARTS for part in path.parts):
                continue
            try:
                lines = path.read_text(encoding="utf-8").splitlines()
            except (OSError, UnicodeDecodeError):
                continue
            for line_number, line in enumerate(lines, start=1):
                for url in URL_PATTERN.findall(line):
                    found.append({
                        "path": path.relative_to(self.root).as_posix(),
                        "line": line_number,
                        "url": url.rstrip(".,;"),
                    })
        return found

    def run(self) -> dict[str, Any]:
        required, optional = self._python_dependencies()
        submodules = self._submodules()
        actions = self._workflow_actions()
        urls = self._runtime_network_references()
        external_count = len(required) + len(submodules) + len(actions)
        return {
            "report_version": "1.0.0",
            "root": self.root.as_posix(),
            "mode": "static_inventory_no_network",
            "assessment": "NEEDS_REVIEW",
            "external_dependency_count": external_count,
            "declared_python_dependencies": {
                "required": required,
                "optional": optional,
            },
            "git_submodules": submodules,
            "github_actions_references": actions,
            "runtime_url_references": urls,
            "limitations": [
                "Static inventory only; it does not prove that runtime code is network-free.",
                "URL references may be documentation, test fixtures, or optional integrations.",
                "Python package declarations do not establish whether a package is already installed.",
                "Git submodules and workflow actions are build/development dependencies, not necessarily runtime dependencies.",
                "Operating-system services, native libraries, model weights, firmware and external executables require separate inventory.",
            ],
            "next_actions": [
                "Classify each dependency as core, optional adapter, development, build, or documentation-only.",
                "Vendor or package only components with compatible licenses and reproducible provenance.",
                "Create a hash-verified offline wheelhouse for the supported Python/platform matrix.",
                "Replace mandatory submodules with repository-owned snapshots only after license and maintenance review.",
                "Provide local substitutes for remote model/API adapters and test with networking disabled.",
                "Run isolated offline acceptance tests on a clean machine with an empty package cache.",
            ],
        }
