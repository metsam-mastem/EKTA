#!/usr/bin/env python3
"""Read-only validator for local Markdown links and heading fragments."""
from __future__ import annotations

import argparse
import re
import unicodedata
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import unquote, urlsplit

LINK = re.compile(r"!?(?:\[([^\]]*)\])\((?:<([^>]+)>|([^\s)]+))(?:\s+[^)]*)?\)")
FENCE = re.compile(r"^\s{0,3}(\`{3,}|~{3,})")

@dataclass(frozen=True)
class Finding:
    line: int
    rule: str
    message: str


def visible_lines(source: str) -> list[tuple[int, str]]:
    result: list[tuple[int, str]] = []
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
        line = re.sub(r"(\`+).*?\1", "", line)
        result.append((number, line))
    return result


def heading_slugs(source: str) -> set[str]:
    slugs: set[str] = set()
    counts: dict[str, int] = {}
    for _, line in visible_lines(source):
        match = re.match(r"^\s{0,3}#{1,6}\s+(.+?)\s*#*\s*$", line)
        if not match:
            continue
        heading = re.sub(r"[\`*_~]", "", match.group(1)).strip().lower()
        heading = unicodedata.normalize("NFKC", heading)
        heading = re.sub(r"[^\w\- ]", "", heading, flags=re.UNICODE)
        base = re.sub(r"\s+", "-", heading).strip("-")
        count = counts.get(base, 0)
        counts[base] = count + 1
        slugs.add(base if count == 0 else f"{base}-{count}")
    return slugs


def validate_file(path: Path) -> list[Finding]:
    findings: list[Finding] = []
    try:
        source = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        return [Finding(1, "M001", f"Cannot read UTF-8 Markdown file: {exc}")]
    for line_no, line in visible_lines(source):
        for match in LINK.finditer(line):
            target = match.group(2) or match.group(3) or ""
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc or target.startswith("//"):
                continue
            if not parsed.path and not parsed.fragment:
                continue
            destination = (path.parent / unquote(parsed.path)).resolve() if parsed.path else path.resolve()
            if not destination.exists() or not destination.is_file():
                findings.append(Finding(line_no, "M101", f"Missing local link target: {target}"))
                continue
            if parsed.fragment and destination.suffix.lower() in {".md", ".markdown"}:
                try:
                    target_source = destination.read_text(encoding="utf-8")
                except (OSError, UnicodeError):
                    findings.append(Finding(line_no, "M102", f"Cannot read link target for fragment: {target}"))
                    continue
                fragment = unquote(parsed.fragment).lower()
                if fragment not in heading_slugs(target_source):
                    findings.append(Finding(line_no, "M102", f"Missing heading fragment: {target}"))
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path)
    args = parser.parse_args()
    total = 0
    for path in args.files:
        findings = validate_file(path)
        for finding in findings:
            print(f"{path}:{finding.line}: error {finding.rule}: {finding.message}")
        print(f"{path}: {len(findings)} finding(s)")
        total += len(findings)
    return 1 if total else 0


if __name__ == "__main__":
    raise SystemExit(main())
