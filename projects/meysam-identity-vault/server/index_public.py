"""Import an explicitly PUBLIC JSON document list into the MIV local FTS5 index."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from local_api import initialize_public_index

MAX_INPUT_BYTES = 10 * 1024 * 1024


def main(argv=None):
    parser = argparse.ArgumentParser(description="Index public MIV portfolio documents")
    parser.add_argument("--db", default=".miv/data/public-index.sqlite3")
    parser.add_argument("--input", required=True, help="JSON array or {documents:[...]} file")
    args = parser.parse_args(argv)
    source = Path(args.input)
    if source.is_symlink() or not source.is_file():
        parser.error("Input file is missing or unsafe")
    if source.stat().st_size > MAX_INPUT_BYTES:
        parser.error("Input JSON exceeds 10 MiB")
    try:
        payload = json.loads(source.read_text(encoding="utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        parser.error("Input must be valid UTF-8 JSON")
    documents = payload.get("documents") if isinstance(payload, dict) else payload
    if not isinstance(documents, list):
        parser.error("Input must be a JSON array or an object containing a documents array")
    public_count = sum(1 for item in documents if isinstance(item, dict) and item.get("visibility") == "PUBLIC")
    initialize_public_index(args.db, documents)
    print(f"Processed {len(documents)} records; indexed/updated explicitly PUBLIC candidates: {public_count}; private records were excluded or removed.")


if __name__ == "__main__":
    main()
