#!/usr/bin/env python3
"""Command-line entry point for guarded Instagram media acquisition."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

RUNTIME_PATH = Path(__file__).resolve().parents[1] / "runtime"
if str(RUNTIME_PATH) not in sys.path:
    sys.path.insert(0, str(RUNTIME_PATH))

from ekta_runtime.instagram_acquisition import AcquisitionError, acquire_instagram_media


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Acquire one authorized Instagram post or Reel into the EKTA local archive.")
    parser.add_argument("--record", required=True, help="Path to an existing ICI record.json")
    parser.add_argument("--adapter", choices=("auto", "yt-dlp", "gallery-dl"), default="auto")
    parser.add_argument("--approve-rights-for-personal-analysis", action="store_true")
    parser.add_argument("--enable-unofficial-extractor", action="store_true")
    args = parser.parse_args(argv)
    try:
        result = acquire_instagram_media(
            args.record,
            adapter=args.adapter,
            rights_approved=args.approve_rights_for_personal_analysis,
            allow_unofficial_extractor=args.enable_unofficial_extractor,
        )
    except (AcquisitionError, OSError, ValueError) as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
