#!/usr/bin/env python3
"""Verify original EKTA APP ATLAS ZIP/JPEG byte integrity and image dimensions."""
from __future__ import annotations
import argparse, hashlib, sys, zipfile
from pathlib import Path
from PIL import Image

EXPECTED = {
    "apssss.zip": {"sha256":"c1558caf0730925d516a1ef23167507f4373c75c778d555fa0afae831c618d79","bytes":15827230},
    "screen_1.jpg": {"sha256":"2aad63b23dba1abd00a8c8519c9e0ff88523f54886fa5ff2c92567181b4e8c39","bytes":3159793,"dimensions":(1220,16285)},
    "screen_2.jpg": {"sha256":"52c03415999e2f3ceb7735eea819f50342b952fb00da2646f30b821c88605971","bytes":4226070,"dimensions":(1220,22114)},
    "screen_3.jpg": {"sha256":"91a33068d525f5bf1c42fdd5597d5f7d69b2a5c8978a03d974ef2610a8816b4e","bytes":4215078,"dimensions":(1220,21942)},
    "screen_4.jpg": {"sha256":"eb03b54cafa564d6b4656c3ebe9cc4a3c6704daacc7ad7310b2bcc4848fd18b7","bytes":4230667,"dimensions":(1220,22051)},
}

def digest(path: Path) -> str:
    h=hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""):
            h.update(chunk)
    return h.hexdigest()

def main() -> int:
    p=argparse.ArgumentParser()
    p.add_argument("--source-dir",type=Path,default=Path("docs/APP_ATLAS/assets/source"))
    args=p.parse_args()
    errors=[]
    for name,expected in EXPECTED.items():
        path=args.source_dir/name
        if not path.is_file():
            errors.append(f"MISSING: {path}")
            continue
        actual_size=path.stat().st_size
        actual_hash=digest(path)
        if actual_size!=expected["bytes"]: errors.append(f"SIZE: {name}: {actual_size} != {expected['bytes']}")
        if actual_hash!=expected["sha256"]: errors.append(f"SHA256: {name}: {actual_hash} != {expected['sha256']}")
        if "dimensions" in expected:
            with Image.open(path) as im:
                if im.size!=expected["dimensions"]: errors.append(f"DIMENSIONS: {name}: {im.size} != {expected['dimensions']}")
    archive=args.source_dir/"apssss.zip"
    if archive.is_file():
        with zipfile.ZipFile(archive) as z:
            bad=z.testzip()
            if bad: errors.append(f"ZIP CRC failure: {bad}")
            members=[n for n in z.namelist() if n.lower().endswith((".jpg",".jpeg"))]
            if len(members)!=4: errors.append(f"ZIP expected 4 JPEG members, found {len(members)}")
            # Archive order is the supplied screenshot order; compare bytes to extracted files.
            for index,member in enumerate(members,1):
                expected_name=f"screen_{index}.jpg"
                if not (args.source_dir/expected_name).is_file(): continue
                import io
                with z.open(member) as f: member_hash=hashlib.sha256(f.read()).hexdigest()
                extracted_hash=digest(args.source_dir/expected_name)
                if member_hash!=extracted_hash: errors.append(f"ZIP member order/content mismatch: {member} != {expected_name}")
    if errors:
        print("\n".join(errors),file=sys.stderr)
        print(f"FAILED: {len(errors)} source integrity error(s)")
        return 1
    print("PASS: ZIP and four JPEGs match recorded SHA-256, byte sizes and dimensions; archive members match extracted source order.")
    return 0
if __name__=="__main__":
    raise SystemExit(main())
