#!/usr/bin/env python3
"""Static structural and JavaScript syntax checks for the EKTA browser explorer."""
from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import tempfile
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_HTML = ROOT / "runtime" / "web" / "index.html"
WORKSPACE_HTML = ROOT / "runtime" / "web" / "workspace.html"
CESA_HTML = ROOT / "runtime" / "web" / "cesa.html"
EID_HTML = ROOT / "runtime" / "web" / "eid.html"
WORLD_HTML = ROOT / "runtime" / "web" / "world.html"
INVENTIONS_HTML = ROOT / "runtime" / "web" / "inventions.html"
KNOWLEDGE_GRAPH_HTML = ROOT / "runtime" / "web" / "knowledge-graph.html"
REQUIRED_IDS = {
    "query", "search-button", "result-list", "detail-view",
    "territory-filter", "domain-filter", "layer-filter", "type-filter",
    "status-filter", "kind-filter", "tag-cloud", "load-more",
}
EID_REQUIRED_IDS = {"case-search", "case-query", "case-status", "case-list", "case-detail", "class-list", "package-list"}
CESA_REQUIRED_IDS = {"overview", "vectors", "units", "matrix", "bezier", "ray", "signal", "vector-run", "unit-run", "matrix-run", "bezier-run", "ray-run", "signal-run"}
WORLD_REQUIRED_IDS = {"world-canvas", "area-title", "area-description", "enter-area", "search-area", "world-search-form", "search-results", "system-grid", "stat-edges", "kai-avatar", "kai-sprite", "kai-state", "kai-message", "kai-form", "kai-input", "kai-guide", "kai-agent-mode", "kai-results"}
INVENTIONS_REQUIRED_IDS = {"total-count", "active-count", "research-count", "catalog-state", "query", "kind-filter", "status-filter", "product-grid", "detail"}
WORKSPACE_REQUIRED_IDS = {
    "onboarding", "health", "import", "editor", "backup", "docs",
    "start-check", "run-health", "import-file", "import-content", "stage-import",
    "draft-id", "draft-name", "draft-domains", "draft-layers", "draft-body",
    "save-draft", "make-backup", "backup-result", "restore-file",
    "stage-restore", "docs-list", "doc-view",
}
KNOWLEDGE_GRAPH_REQUIRED_IDS = {
    "query", "predicate", "direction", "edge-status", "depth", "depth-value",
    "clear-focus", "refresh", "load-status", "graph-stage", "graph-caption",
    "visible-count", "node-details", "total-nodes", "total-edges",
    "resolved-edges", "unresolved-edges",
}


class ExplorerParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.ids: set[str] = set()
        self.duplicates: set[str] = set()
        self.scripts: list[str] = []
        self.external_scripts: list[str] = []
        self._in_script = False
        self.html_attributes: dict[str, str] = {}

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attributes = dict(attrs)
        if tag == "html":
            self.html_attributes = {key: value or "" for key, value in attributes.items()}
        element_id = attributes.get("id")
        if element_id:
            if element_id in self.ids:
                self.duplicates.add(element_id)
            self.ids.add(element_id)
        if tag == "script":
            self._in_script = True
            self.scripts.append("")
            if attributes.get("src"):
                self.external_scripts.append(attributes["src"])

    def handle_endtag(self, tag: str) -> None:
        if tag == "script":
            self._in_script = False

    def handle_data(self, data: str) -> None:
        if self._in_script and self.scripts:
            self.scripts[-1] += data


def validate_frontend(path: Path = DEFAULT_HTML, require_node: bool = True, required_ids: set[str] | None = None) -> list[str]:
    errors: list[str] = []
    if not path.is_file():
        return [f"Explorer HTML not found: {path}"]
    source = path.read_text(encoding="utf-8")
    if "<!doctype html>" not in source.casefold():
        errors.append("Explorer must declare an HTML5 doctype")

    parser = ExplorerParser()
    parser.feed(source)
    parser.close()

    if parser.html_attributes.get("lang") != "fa" or parser.html_attributes.get("dir") != "rtl":
        errors.append("Explorer root must declare lang='fa' and dir='rtl'")
    if parser.duplicates:
        errors.append("Duplicate HTML IDs: " + ", ".join(sorted(parser.duplicates)))
    missing = (REQUIRED_IDS if path.name == "index.html" else CESA_REQUIRED_IDS if path.name == "cesa.html" else EID_REQUIRED_IDS if path.name == "eid.html" else WORLD_REQUIRED_IDS if path.name == "world.html" else INVENTIONS_REQUIRED_IDS if path.name == "inventions.html" else KNOWLEDGE_GRAPH_REQUIRED_IDS if path.name == "knowledge-graph.html" else WORKSPACE_REQUIRED_IDS) - parser.ids if required_ids is None else required_ids - parser.ids
    if missing:
        errors.append("Missing required explorer elements: " + ", ".join(sorted(missing)))
    if not parser.external_scripts and (not parser.scripts or not any(script.strip() for script in parser.scripts)):
        errors.append("Explorer must contain an inline or external interaction script")

    node = shutil.which("node")
    if node is None:
        if require_node:
            errors.append("Node.js is required to syntax-check the explorer JavaScript")
    else:
        for index, script in enumerate(parser.scripts):
            if not script.strip():
                continue
            with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8") as handle:
                handle.write(script)
                handle.flush()
                result = subprocess.run(
                    [node, "--check", handle.name],
                    capture_output=True,
                    text=True,
                    timeout=20,
                    check=False,
                )
            if result.returncode != 0:
                errors.append(
                    f"Inline JavaScript block {index + 1} has a syntax error: "
                    f"{result.stderr.strip() or result.stdout.strip()}"
                )
        for source in parser.external_scripts:
            external_path = ROOT / "runtime" / "web" / Path(source).name
            if not external_path.is_file():
                errors.append(f"External JavaScript asset not found: {source}")
                continue
            if node is not None:
                result = subprocess.run([node, "--check", str(external_path)], capture_output=True, text=True, timeout=20, check=False)
                if result.returncode != 0:
                    errors.append(f"External JavaScript asset {source} has a syntax error: {result.stderr.strip() or result.stdout.strip()}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--html", type=Path, default=DEFAULT_HTML)
    parser.add_argument("--allow-missing-node", action="store_true")
    args = parser.parse_args()
    targets = [(args.html, REQUIRED_IDS)]
    if args.html == DEFAULT_HTML:
        targets.append((WORKSPACE_HTML, WORKSPACE_REQUIRED_IDS))
        targets.append((CESA_HTML, CESA_REQUIRED_IDS))
        targets.append((EID_HTML, EID_REQUIRED_IDS))
        targets.append((WORLD_HTML, WORLD_REQUIRED_IDS))
        targets.append((INVENTIONS_HTML, INVENTIONS_REQUIRED_IDS))
        targets.append((KNOWLEDGE_GRAPH_HTML, KNOWLEDGE_GRAPH_REQUIRED_IDS))
    errors = []
    for path, required in targets:
        errors.extend(f"{path.relative_to(ROOT)}: {error}" for error in validate_frontend(path, require_node=not args.allow_missing_node, required_ids=required))
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print("PASS: explorer, operational workspace, CESA, EID, EKTA World, Invention Factory and Knowledge Graph Explorer HTML, RTL contract, required controls, and JavaScript syntax")
    return 0


if __name__ == "__main__":
    sys.exit(main())
