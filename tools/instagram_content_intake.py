#!/usr/bin/env python3
"""Deterministic, local-first Instagram URL intake for EKTA."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

RUNTIME_PATH = Path(__file__).resolve().parents[1] / "runtime"
if str(RUNTIME_PATH) not in sys.path:
    sys.path.insert(0, str(RUNTIME_PATH))

from ekta_runtime.instagram_intake import create_intake_record
from ekta_runtime.instagram_urls import IntakeError, normalize_instagram_url


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Register an Instagram URL in the EKTA local archive.")
    parser.add_argument("url", help="Instagram post, reel, story, profile, or shared URL")
    parser.add_argument("--archive-root", default=".ekta/archive", help="Local archive root")
    args = parser.parse_args(argv)
    try:
        record = create_intake_record(args.url, args.archive_root)
    except (IntakeError, OSError, json.JSONDecodeError) as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 2
    print(json.dumps(record, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
