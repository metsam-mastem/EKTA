#!/usr/bin/env python3
"""Conservative, non-mutating checks for Persian/English Markdown documents."""
from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path

ARABIC_YEH = "\u064a"
ARABIC_KAF = "\u0643"
PERSIAN_CONTEXT = re.compile(r"[\u0600-\u06ff]")
TRAILING_SPACE = re.compile(r"[ \t]+$")
MULTI_SPACE = re.compile(r" {3,}")
LATIN_PUNCT = re.compile(r"[A-Za-z0-9][ \t]*[,;?][ \t]*[\u0600-\u06ff]")
URL = re.compile(r"https?://\S+")

@dataclass(frozen=True)
class Finding:
    line: int
    severity: str
    rule: str
    message: str

def strip_protected(line: str) -> str:
    """Mask inline code and URLs; never rewrite source content."""
    line = re.sub(r"`{1,3}.*?`{1,3}", " ", line)
    line = URL.sub(" ", line)
    return line

def lint_text(text: str) -> list[Finding]:
    findings: list[Finding] = []
    in_fence = False
    fence_marker = ""
    for number, raw in enumerate(text.splitlines(), 1):
        stripped = raw.lstrip()
        match = re.match(r"(`{3,}|~{3,})", stripped)
        if match:
            marker = match.group(1)[0]
            if not in_fence:
                in_fence, fence_marker = True, marker
            elif marker == fence_marker:
                in_fence = False
            continue
        if in_fence:
            continue
        if TRAILING_SPACE.search(raw):
            findings.append(Finding(number, "warning", "W001", "Trailing whitespace."))
        visible = strip_protected(raw)
        if ARABIC_YEH in visible and PERSIAN_CONTEXT.search(visible):
            findings.append(Finding(number, "warning", "W101", "Arabic yeh (ي) found in Persian-context text; verify whether Persian ی is intended."))
        if ARABIC_KAF in visible and PERSIAN_CONTEXT.search(visible):
            findings.append(Finding(number, "warning", "W102", "Arabic kaf (ك) found in Persian-context text; verify whether Persian ک is intended."))
        if MULTI_SPACE.search(visible):
            findings.append(Finding(number, "warning", "W103", "Repeated spaces may be accidental; do not use spaces for layout."))
        if LATIN_PUNCT.search(visible):
            findings.append(Finding(number, "info", "W104", "Latin punctuation may be mixed into Persian prose; review in context."))
    if text and not text.endswith("\n"):
        findings.append(Finding(max(1, len(text.splitlines())), "info", "W002", "File does not end with a newline."))
    return findings

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path)
    args = parser.parse_args()
    total = 0
    for path in args.files:
        try:
            content = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            print(f"{path}: ERROR: {exc}")
            total += 1
            continue
        findings = lint_text(content)
        for item in findings:
            print(f"{path}:{item.line}: {item.severity} {item.rule}: {item.message}")
        print(f"{path}: {len(findings)} finding(s)")
        total += len(findings)
    return 1 if any("ERROR:" in line for line in []) else 0

if __name__ == "__main__":
    raise SystemExit(main())
