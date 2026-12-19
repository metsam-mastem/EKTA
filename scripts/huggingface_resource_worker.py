#!/usr/bin/env python3
"""Safe, allowlisted source-snapshot worker for EKTA's Hugging Face tool catalog."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CATALOG = ROOT / "integrations" / "huggingface" / "registry" / "tool-catalog.json"


def load_catalog(path: Path = DEFAULT_CATALOG) -> dict[str, Any]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("schema_version") != "1.0.0" or not isinstance(data.get("tools"), list):
        raise ValueError("Unsupported or malformed catalog")
    seen: set[str] = set()
    for item in data["tools"]:
        tool_id, repo = item.get("id"), item.get("repo")
        if not isinstance(tool_id, str) or not re.fullmatch(r"[a-z0-9][a-z0-9-]*", tool_id):
            raise ValueError(f"Invalid tool id: {tool_id!r}")
        if tool_id in seen:
            raise ValueError(f"Duplicate tool id: {tool_id}")
        seen.add(tool_id)
        if not isinstance(repo, str) or not re.fullmatch(r"https://github\\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+\\.git", repo):
            raise ValueError(f"Non-allowlisted repository URL for {tool_id}: {repo!r}")
    return data


def plan(catalog: dict[str, Any]) -> list[dict[str, str]]:
    return [
        {"id": item["id"], "name": item["name"], "repo": item["repo"], "priority": item["priority"]}
        for item in catalog["tools"]
    ]


def run_download(catalog: dict[str, Any], output_dir: Path) -> dict[str, Any]:
    output_dir.mkdir(parents=True, exist_ok=True)
    records: list[dict[str, Any]] = []
    for item in catalog["tools"]:
        target = output_dir / item["id"]
        record: dict[str, Any] = {"id": item["id"], "repo": item["repo"], "status": "NOT_RUN"}
        if target.exists():
            record.update(status="BLOCKED", reason="target_exists; refusing overwrite")
            records.append(record)
            continue
        try:
            subprocess.run(
                ["git", "clone", "--depth", "1", "--filter=blob:none", item["repo"], str(target)],
                check=True,
                capture_output=True,
                text=True,
                timeout=600,
            )
            commit = subprocess.run(
                ["git", "-C", str(target), "rev-parse", "HEAD"],
                check=True,
                capture_output=True,
                text=True,
                timeout=30,
            ).stdout.strip()
            record.update(status="PASS", resolved_commit=commit)
        except (subprocess.CalledProcessError, subprocess.TimeoutExpired) as exc:
            record.update(status="FAIL", reason=str(exc)[:1000])
        records.append(record)

    report = {
        "catalog_id": catalog.get("catalog_id"),
        "generated_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "policy": "allowlisted shallow source clones; no code execution; no model weights; no datasets",
        "results": records,
        "summary": {
            "total": len(records),
            "pass": sum(r["status"] == "PASS" for r in records),
            "fail": sum(r["status"] == "FAIL" for r in records),
            "blocked": sum(r["status"] == "BLOCKED" for r in records),
        },
    }
    (output_dir / "download-report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog", type=Path, default=DEFAULT_CATALOG)
    parser.add_argument("--plan", action="store_true", help="Print the allowlisted plan; performs no downloads")
    parser.add_argument("--download-tools", action="store_true", help="Clone allowlisted source repositories")
    parser.add_argument("--output-dir", type=Path, default=ROOT / "build" / "huggingface-resource-bundle")
    args = parser.parse_args()

    try:
        catalog = load_catalog(args.catalog)
        if args.download_tools:
            report = run_download(catalog, args.output_dir)
            print(json.dumps(report["summary"], indent=2))
            return 1 if report["summary"]["fail"] else 0
        print(json.dumps(plan(catalog), indent=2))
        return 0
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"worker error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
