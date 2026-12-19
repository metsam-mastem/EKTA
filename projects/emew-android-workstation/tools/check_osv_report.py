#!/usr/bin/env python3
"""Fail CI when the OSV-Scanner JSON report contains any unresolved finding."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
from typing import Any

def collect_findings(report: dict[str, Any]) -> list[dict[str, Any]]:
    results = report.get("results")
    if not isinstance(results, list):
        raise ValueError("OSV report is missing the results array.")
    findings: dict[tuple[str, str, str], dict[str, Any]] = {}
    for result in results:
        source = result.get("source", "unknown")
        for package_result in result.get("packages", []):
            package = package_result.get("package") or {}
            name = package.get("name", "unknown")
            version = package.get("version", "unknown")
            for vulnerability in package_result.get("vulnerabilities", []):
                vulnerability_id = vulnerability.get("id", "unknown")
                fixed_versions: set[str] = set()
                for affected in vulnerability.get("affected", []):
                    for version_range in affected.get("ranges", []):
                        for event in version_range.get("events", []):
                            if "fixed" in event:
                                fixed_versions.add(str(event["fixed"]))
                database = vulnerability.get("database_specific") or {}
                key = (name, version, vulnerability_id)
                findings[key] = {
                    "package": name,
                    "version": version,
                    "id": vulnerability_id,
                    "severity": database.get("severity", "UNKNOWN"),
                    "aliases": sorted(set(vulnerability.get("aliases", []))),
                    "fixed_versions": sorted(fixed_versions),
                    "source": source,
                }
    return sorted(findings.values(), key=lambda item: (item["severity"], item["package"], item["id"]))

def count_packages(report: dict[str, Any]) -> int:
    results = report.get("results")
    if not isinstance(results, list):
        raise ValueError("OSV report is missing the results array.")
    total = 0
    for result in results:
        packages = result.get("packages", [])
        if not isinstance(packages, list):
            raise ValueError("OSV report contains an invalid packages collection.")
        total += len(packages)
    return total

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--report", required=True, type=Path)
    parser.add_argument("--summary", required=True, type=Path)
    args = parser.parse_args()
    report = json.loads(args.report.read_text(encoding="utf-8"))
    package_count = count_packages(report)
    if package_count == 0:
        raise ValueError("OSV scan extracted zero packages; refusing to treat an empty scan as a clean security result.")
    findings = collect_findings(report)
    summary = {
        "schema_version": 1,
        "scanner": "OSV-Scanner",
        "policy": "zero-unresolved-findings",
        "status": "FAIL" if findings else "PASS",
        "package_count": package_count,
        "finding_count": len(findings),
        "findings": findings,
    }
    args.summary.parent.mkdir(parents=True, exist_ok=True)
    args.summary.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(f"OSV zero-finding gate: {summary['status']} ({len(findings)} unique findings)")
    for item in findings:
        fixes = ", ".join(item["fixed_versions"]) or "no fixed version listed"
        print(f"- {item['severity']}: {item['package']}@{item['version']} {item['id']} | fixed: {fixes}")
    return 1 if findings else 0

if __name__ == "__main__":
    raise SystemExit(main())
