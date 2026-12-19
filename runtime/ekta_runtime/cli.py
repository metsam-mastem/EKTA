"""Command line interface for the EKTA runtime."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path

from .offline import OfflineReadinessAuditor


def main() -> None:
    parser = argparse.ArgumentParser(prog="ekta", description="EKTA knowledge runtime")
    parser.add_argument("--root", type=Path, default=Path(os.environ.get("EKTA_ROOT", ".")))
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("overview", help="print atlas inventory")
    graph = sub.add_parser("graph", help="export the typed graph as JSON")
    graph.add_argument("--output", type=Path, default=None)
    offline = sub.add_parser("offline-audit", help="audit repository dependencies and offline-readiness boundaries")
    offline.add_argument("--output", type=Path, default=None)
    offline.add_argument("--strict", action="store_true", help="return exit code 2 when external build/runtime dependencies are declared")
    plugin_eval = sub.add_parser("plugin-eval", help="evaluate plugin registry metadata without executing plugins")
    plugin_eval.add_argument("--output", type=Path, default=None, help="write the JSON report to this path")
    args = parser.parse_args()

    if args.command == "overview":
        from .repository import AtlasRepository
        repo = AtlasRepository(args.root)
        print(json.dumps(repo.overview(), ensure_ascii=False, indent=2))
    elif args.command == "graph":
        from .repository import AtlasRepository
        repo = AtlasRepository(args.root)
        rendered = json.dumps(repo.graph_data, ensure_ascii=False, indent=2) + "\n"
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(rendered, encoding="utf-8")
        else:
            print(rendered, end="")
    elif args.command == "offline-audit":
        report = OfflineReadinessAuditor(args.root).run()
        rendered = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(rendered, encoding="utf-8")
        else:
            print(rendered, end="")
        if args.strict and report["external_dependency_count"]:
            raise SystemExit(2)
    elif args.command == "plugin-eval":
        from .plugin_evaluator import evaluate_plugin_registry
        report = evaluate_plugin_registry(args.root)
        rendered = json.dumps(report, ensure_ascii=False, indent=2) + "\\n"
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(rendered, encoding="utf-8")
        else:
            print(rendered, end="")
        if report["status"] != "PASS":
            raise SystemExit(2)


if __name__ == "__main__":
    main()
