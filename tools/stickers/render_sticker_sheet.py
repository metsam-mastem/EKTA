#!/usr/bin/env python3
"""Render the EKTA Nerdy Rainbow Space sticker sheet to a high-resolution PNG.

Requires: python -m pip install cairosvg
Usage: python tools/stickers/render_sticker_sheet.py [output.png]
"""
from __future__ import annotations

import argparse
from pathlib import Path
import sys

try:
    import cairosvg
except ImportError:
    print("Missing dependency: install it with 'python -m pip install cairosvg'.", file=sys.stderr)
    raise SystemExit(2)

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "assets/stickers/nerdy-rainbow-space/stickers.svg"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", nargs="?", type=Path,
                        default=ROOT / "dist/nerdy-rainbow-space-stickers.png")
    parser.add_argument("--width", type=int, default=2400,
                        help="output width in pixels (default: 2400)")
    args = parser.parse_args()
    if args.width < 1200:
        parser.error("--width must be at least 1200 pixels")
    if not SOURCE.is_file():
        parser.error(f"SVG source not found: {SOURCE}")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    cairosvg.svg2png(url=str(SOURCE), write_to=str(args.output),
                     output_width=args.width)
    print(f"Rendered {SOURCE.relative_to(ROOT)} -> {args.output} ({args.width}px wide)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
