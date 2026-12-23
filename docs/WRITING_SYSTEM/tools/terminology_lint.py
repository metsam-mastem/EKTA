from __future__ import annotations

import argparse
import json
import re
from dataclasses import dataclass
from pathlib import Path

URL = re.compile(r"https?://\\S+|www\\.\\S+", re.IGNORECASE)
FENCE = re.compile(r"^\\s{0,3}(`{3,}|~{3,})")

@dataclass(frozen=True)
class Finding:
    path: Path
    line: int
    canonical: str
    alias: str
    message: str


def visible_lines(source: str):
    fence_char = ""
    fence_len = 0
    for number, line in enumerate(source.splitlines(), 1):
        match = FENCE.match(line)
        if match:
            marker = match.group(1)
            if not fence_char:
                fence_char, fence_len = marker[0], len(marker)
            elif marker[0] == fence_char and len(marker) >= fence_len:
                fence_char, fence_len = "", 0
            continue
        if fence_char:
            continue
        line = re.sub(r"(`+).*?\\1", "", line)
        line = URL.sub("", line)
        yield number, line


def load_registry(path: Path) -> list[dict]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("schema_version") != 1 or not isinstance(data.get("entries"), list):
        raise ValueError("Unsupported terminology registry schema")
    entries = []
    seen: set[str] = set()
    for item in data["entries"]:
        canonical = item.get("canonical")
        aliases = item.get("aliases", [])
        if not isinstance(canonical, str) or not canonical.strip() or not isinstance(aliases, list):
            raise ValueError("Each entry needs a canonical string and aliases list")
        for alias in aliases:
            if not isinstance(alias, str) or not alias.strip():
                raise ValueError(f"Invalid alias for {canonical}")
            key = alias.casefold()
            if key in seen:
                raise ValueError(f"Duplicate alias: {alias}")
            seen.add(key)
            entries.append({"canonical": canonical, "alias": alias})
    return entries


def scan_file(path: Path, entries: list[dict]) -> list[Finding]:
    source = path.read_text(encoding="utf-8")
    findings = []
    for line_no, line in visible_lines(source):
        for entry in entries:
            alias = entry["alias"]
            pattern = re.compile(r"(?<![\\w-])" + re.escape(alias) + r"(?![\\w-])", re.IGNORECASE)
            for match in pattern.finditer(line):
                findings.append(Finding(path, line_no, entry["canonical"], match.group(0),
                    f"Prefer '{entry['canonical']}' over alias '{match.group(0)}'."))
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description="Read-only canonical terminology checker")
    parser.add_argument("--registry", type=Path, default=Path(__file__).with_name("terminology.json"))
    parser.add_argument("files", nargs="+", type=Path)
    args = parser.parse_args()
    try:
        entries = load_registry(args.registry)
    except (OSError, UnicodeError, json.JSONDecodeError, ValueError) as exc:
        parser.error(f"invalid terminology registry: {exc}")
    total = 0
    for path in args.files:
        try:
            findings = scan_file(path, entries)
        except (OSError, UnicodeError) as exc:
            print(f"{path}:1: error TERM001: cannot read UTF-8 file: {exc}")
            total += 1
            continue
        for finding in findings:
            print(f"{finding.path}:{finding.line}: warning TERM101: {finding.message}")
        print(f"{path}: {len(findings)} terminology finding(s)")
        total += len(findings)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
