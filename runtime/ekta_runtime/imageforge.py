"""EKTA ImageForge: deterministic offline raster effects and format conversion."""
from __future__ import annotations
import argparse, hashlib, json, sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

MAX_PIXELS = 40_000_000
PRESETS = ("pixel-8bit", "pixel-16bit", "gameboy", "monochrome", "sepia", "poster", "duotone")
GAMEBOY = [(15,56,15),(48,98,48),(139,172,15),(155,188,15)]

class ImageForgeError(ValueError):
    """Invalid image, option, or output request."""

def _pillow():
    try:
        from PIL import Image, ImageOps
    except ImportError as exc:
        raise ImageForgeError("Pillow required; install tools/stickers/requirements.txt") from exc
    return Image, ImageOps

def _safe_open(path: Path):
    Image, ImageOps = _pillow()
    path = Path(path)
    if not path.is_file() or path.is_symlink():
        raise ImageForgeError(f"Input must be a regular file: {path}")
    try:
        with Image.open(path) as probe:
            if probe.width < 1 or probe.height < 1 or probe.width * probe.height > MAX_PIXELS:
                raise ImageForgeError(f"Image exceeds {MAX_PIXELS:,}-pixel safety limit")
            probe.verify()
        with Image.open(path) as source:
            image = ImageOps.exif_transpose(source).convert("RGBA")
            image.load()
            return image
    except ImageForgeError:
        raise
    except Exception as exc:
        raise ImageForgeError(f"Cannot decode image: {exc}") from exc

def _quantize(image, colors: int, dither: bool = False):
    Image, _ = _pillow()
    alpha = image.convert("RGBA").getchannel("A")
    rgb = image.convert("RGB")
    method = Image.Quantize.FASTOCTREE
    dithering = Image.Dither.FLOYDSTEINBERG if dither else Image.Dither.NONE
    result = rgb.quantize(colors=max(2,min(256,colors)),method=method,dither=dithering).convert("RGB")
    result.putalpha(alpha)
    return result

def apply_effect(image, preset: str, *, pixel_size: int = 8, colors: int = 32, dither: bool = False):
    Image, ImageOps = _pillow()
    if preset not in PRESETS:
        raise ImageForgeError(f"Unknown preset: {preset}")
    if not 1 <= pixel_size <= 128 or not 2 <= colors <= 256:
        raise ImageForgeError("pixel_size must be 1..128 and colors 2..256")
    rgba = image.convert("RGBA")
    if preset in ("pixel-8bit","pixel-16bit","gameboy"):
        factor = pixel_size if preset != "pixel-16bit" else max(1,pixel_size//2)
        small = rgba.resize((max(1,rgba.width//factor),max(1,rgba.height//factor)),Image.Resampling.BOX)
        if preset == "gameboy":
            palette = Image.new("P",(1,1))
            flat = [v for color in GAMEBOY for v in color]
            palette.putpalette(flat+[0]*(768-len(flat)))
            result = small.convert("RGB").quantize(palette=palette,dither=Image.Dither.NONE).convert("RGB")
            result.putalpha(small.getchannel("A"))
            small = result
        else:
            small = _quantize(small,colors if preset=="pixel-8bit" else min(colors,64),dither)
        return small.resize(rgba.size,Image.Resampling.NEAREST)
    if preset == "monochrome":
        result = ImageOps.grayscale(rgba.convert("RGB")).convert("RGBA")
    elif preset == "sepia":
        result = ImageOps.colorize(ImageOps.grayscale(rgba.convert("RGB")),black="#24170f",white="#e8c99a").convert("RGBA")
    elif preset == "duotone":
        result = ImageOps.colorize(ImageOps.grayscale(rgba.convert("RGB")),black="#14213d",white="#fca311").convert("RGBA")
    elif preset == "poster":
        return _quantize(rgba,colors,dither)
    else:
        raise ImageForgeError(f"Preset not implemented: {preset}")
    result.putalpha(rgba.getchannel("A"))
    return result

def process_file(source: Path, destination: Path, *, preset="pixel-8bit", pixel_size=8, colors=32, dither=False, overwrite=False) -> dict[str,Any]:
    source,destination=Path(source),Path(destination)
    if source.resolve()==destination.resolve():
        raise ImageForgeError("Source and destination must differ; originals are immutable")
    if destination.exists() and not overwrite:
        raise ImageForgeError(f"Refusing to overwrite existing output: {destination}")
    if destination.is_symlink():
        raise ImageForgeError("Symlink output paths are not allowed")
    image=_safe_open(source)
    result=apply_effect(image,preset,pixel_size=pixel_size,colors=colors,dither=dither)
    suffix=destination.suffix.lower()
    if suffix not in (".png",".webp",".jpg",".jpeg"):
        raise ImageForgeError("Output must be PNG, WebP or JPEG")
    destination.parent.mkdir(parents=True,exist_ok=True)
    if suffix in (".jpg",".jpeg"):
        background=_pillow()[0].new("RGB",result.size,"white")
        background.paste(result,mask=result.getchannel("A"))
        background.save(destination,quality=95,optimize=True)
    elif suffix==".webp":
        result.save(destination,"WEBP",lossless=True,method=6)
    else:
        result.save(destination,"PNG",optimize=True)
    return {"status":"IMPLEMENTED","source":source.name,"source_sha256":hashlib.sha256(source.read_bytes()).hexdigest(),"output":str(destination),"preset":preset,"parameters":{"pixel_size":pixel_size,"colors":colors,"dither":dither},"dimensions":list(result.size),"created_utc":datetime.now(timezone.utc).isoformat(),"engine":"EKTA ImageForge classical-raster v0.1"}

def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest="command",required=True)
    fx=sub.add_parser("apply")
    fx.add_argument("input",type=Path); fx.add_argument("output",type=Path)
    fx.add_argument("--preset",choices=PRESETS,default="pixel-8bit")
    fx.add_argument("--pixel-size",type=int,default=8); fx.add_argument("--colors",type=int,default=32)
    fx.add_argument("--dither",action="store_true"); fx.add_argument("--overwrite",action="store_true")
    args=parser.parse_args(argv)
    try:
        report=process_file(args.input,args.output,preset=args.preset,pixel_size=args.pixel_size,colors=args.colors,dither=args.dither,overwrite=args.overwrite)
        print(json.dumps(report,ensure_ascii=False,indent=2)); return 0
    except (ImageForgeError,OSError) as exc:
        print(f"ImageForge: {exc}",file=sys.stderr); return 2

if __name__=="__main__":
    raise SystemExit(main())
