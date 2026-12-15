#!/usr/bin/env python3
"""Prepare the EKTA bottle-cap atlas poster for repository distribution.

Usage:
  python scripts/build_poster.py source-poster.png
  python scripts/build_poster.py source-poster.png --output assets/bottle-cap-ecosystem-atlas.jpg

Requires Pillow: python -m pip install Pillow
The source image is preserved; only an optimized JPEG derivative is written.
"""
from __future__ import annotations
import argparse
import hashlib
from pathlib import Path
from PIL import Image, ImageOps

def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Original generated PNG/JPEG poster")
    parser.add_argument("--output", type=Path, default=Path("assets/bottle-cap-ecosystem-atlas.jpg"))
    parser.add_argument("--quality", type=int, default=92)
    args = parser.parse_args()
    if not args.source.is_file():
        parser.error(f"Source image not found: {args.source}")
    if not 60 <= args.quality <= 100:
        parser.error("--quality must be between 60 and 100")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(args.source) as im:
        im = ImageOps.exif_transpose(im).convert("RGB")
        if im.width < 600 or im.height < 500:
            parser.error(f"Source resolution is unexpectedly small: {im.size}")
        im.save(args.output, "JPEG", quality=args.quality, optimize=True, progressive=True, subsampling=0)
    print(f"Output: {args.output}")
    print(f"Dimensions: {Image.open(args.output).size}")
    print(f"Bytes: {args.output.stat().st_size}")
    print(f"SHA-256: {sha256(args.output)}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
