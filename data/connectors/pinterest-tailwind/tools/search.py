#!/usr/bin/env python3
"""Search the repository's exported Pinterest Pin inventory without Tailwind."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve()
DATA_DIR = HERE.parent.parent
BATCH_DIR = DATA_DIR / "inventory" / "batches"
BOARDS_FILE = DATA_DIR / "boards" / "boards-2026-12-23.json"

def load_boards():
    try:
        data = json.loads(BOARDS_FILE.read_text(encoding="utf-8"))
        return {b["id"]: b["name"] for b in data.get("boards", [])}
    except (OSError, ValueError, KeyError):
        return {}

def iter_pins():
    for path in sorted(BATCH_DIR.glob("2026-12-23-batch-*.json")):
        try:
            batch = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            print(f"warning: cannot read {path}: {exc}", file=sys.stderr)
            continue
        for pin in batch.get("pins", []):
            yield path.name, pin

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--query", help="Case-insensitive substring in title or description")
    parser.add_argument("--pin-id", help="Exact Pinterest Pin ID")
    parser.add_argument("--board-id", help="Exact Pinterest board ID")
    parser.add_argument("--url", help="Case-insensitive substring in pinUrl or destinationUrl")
    parser.add_argument("--repin", choices=("yes", "no"), help="Filter saved Pins versus original Pins")
    parser.add_argument("--limit", type=int, default=100, help="Maximum results (default: 100; 0 means no limit)")
    parser.add_argument("--json", action="store_true", help="Emit complete matching records as JSON")
    args = parser.parse_args()
    if not any((args.query, args.pin_id, args.board_id, args.url, args.repin)):
        parser.error("provide at least one search filter")
    boards = load_boards()
    q = (args.query or "").casefold()
    u = (args.url or "").casefold()
    results = []
    for source_file, pin in iter_pins():
        if args.pin_id and pin.get("pinId") != args.pin_id:
            continue
        if args.board_id and pin.get("boardId") != args.board_id:
            continue
        if args.repin and bool(pin.get("isRepin")) != (args.repin == "yes"):
            continue
        if q and q not in " ".join((pin.get("title") or "", pin.get("description") or "")).casefold():
            continue
        if u and u not in " ".join((pin.get("pinUrl") or "", pin.get("destinationUrl") or "")).casefold():
            continue
        results.append({"sourceFile": source_file, "boardName": boards.get(pin.get("boardId"), ""), **pin})
        if args.limit > 0 and len(results) >= args.limit:
            break
    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        for item in results:
            title = (item.get("title") or item.get("description") or "").replace("\\n", " ").strip()
            print("\\t".join([
                str(item.get("pinId", "")),
                item.get("boardName", ""),
                item.get("pinUrl", ""),
                item.get("destinationUrl") or "[no destination URL]",
                title[:160],
                item.get("sourceFile", ""),
            ]))
        print(f"\n{len(results)} result(s)", file=sys.stderr)

if __name__ == "__main__":
    main()
