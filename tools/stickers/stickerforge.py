#!/usr/bin/env python3
"""EKTA StickerForge: local-first sticker pack importer and exporter.

Commands:
  init PACK_DIR --name NAME
  add PACK_DIR IMAGE [--title TITLE]
  build PACK_DIR --out OUTPUT [--targets all|telegram|whatsapp|social|print]
Optional dependencies: Pillow, CairoSVG, ReportLab. No network access is used.
"""
from __future__ import annotations
import argparse, json, re, shutil, sys, zipfile
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[2]
SOCIAL = {
    "instagram-story": (1080, 1920), "instagram-post": (1080, 1080),
    "instagram-landscape": (1080, 566), "facebook-post": (1200, 630),
    "x-post": (1600, 900), "discord-emoji": (128, 128),
}
def slug(value):
    value = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return value or "sticker"
def load_manifest(folder):
    path = folder / "pack.json"
    if not path.is_file(): raise SystemExit(f"Missing manifest: {path}. Run init first.")
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data.get("stickers"), list): raise SystemExit("Invalid manifest: stickers must be an array.")
    return data
def save_manifest(folder, data):
    (folder / "pack.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
def init_pack(args):
    folder = args.folder.resolve(); folder.mkdir(parents=True, exist_ok=True)
    (folder / "source").mkdir(exist_ok=True)
    manifest = {"schema_version": 1, "name": args.name, "author": args.author,
      "license": args.license, "language": args.language, "created_utc": datetime.now(timezone.utc).isoformat(),
      "provenance": "Record source, creator, permissions and transformations for every imported asset.",
      "stickers": []}
    save_manifest(folder, manifest)
    print(f"Initialized {folder}")
def add_image(args):
    try: from PIL import Image
    except ImportError: raise SystemExit("Install Pillow: python -m pip install -r tools/stickers/requirements.txt")
    folder=args.folder.resolve(); data=load_manifest(folder); source=args.image.resolve()
    if not source.is_file(): raise SystemExit(f"Input not found: {source}")
    try:
        with Image.open(source) as im:
            im.verify()
        with Image.open(source) as im:
            if im.width < 16 or im.height < 16: raise SystemExit("Image is too small (minimum 16×16).")
            ext = ".png" if "A" in im.getbands() else (source.suffix.lower() if source.suffix.lower() in {".jpg",".jpeg",".webp"} else ".png")
    except (OSError, ValueError) as e: raise SystemExit(f"Unsupported or corrupt image: {e}")
    sid=slug(args.title or source.stem)
    if any(x["id"]==sid for x in data["stickers"]): raise SystemExit(f"Duplicate sticker id: {sid}")
    dest=folder/"source"/(sid+ext); shutil.copy2(source,dest)
    data["stickers"].append({"id":sid,"title":args.title or source.stem,"source":dest.relative_to(folder).as_posix(),
      "mime_type":{"png":"image/png","jpg":"image/jpeg","jpeg":"image/jpeg","webp":"image/webp"}.get(ext[1:],"image/png"),
      "provenance":{"original_filename":source.name,"creator":args.creator or "unspecified","permission":args.permission or "unverified","notes":args.notes or ""}})
    save_manifest(folder,data); print(f"Added {sid}")
def build(args):
    try: from PIL import Image, ImageOps, ImageDraw
    except ImportError: raise SystemExit("Install Pillow: python -m pip install -r tools/stickers/requirements.txt")
    folder=args.folder.resolve(); data=load_manifest(folder); out=args.out.resolve(); out.mkdir(parents=True,exist_ok=True)
    if not data["stickers"]: raise SystemExit("Pack has no stickers.")
    targets={"telegram","whatsapp","social","print"} if args.targets=="all" else set(args.targets.split(","))
    allowed={"telegram","whatsapp","social","print"}
    if not targets <= allowed: raise SystemExit("Unknown target. Use telegram,whatsapp,social,print or all.")
    pngs=[]
    for item in data["stickers"]:
        src=folder/item["source"]
        if not src.is_file(): raise SystemExit(f"Missing source for {item['id']}: {src}")
        with Image.open(src) as raw:
            im=ImageOps.exif_transpose(raw).convert("RGBA")
        # Canonical transparent 512-square master; contain, never crop.
        master=Image.new("RGBA",(512,512),(0,0,0,0)); im.thumbnail((460,460),Image.Resampling.LANCZOS)
        master.alpha_composite(im,((512-im.width)//2,(512-im.height)//2))
        dest=out/"masters"/(item["id"]+".png"); dest.parent.mkdir(parents=True,exist_ok=True); master.save(dest,optimize=True)
        pngs.append((item,master))
    if "telegram" in targets:
        d=out/"telegram"; d.mkdir(exist_ok=True)
        for item,im in pngs: im.save(d/(item["id"]+".png"),optimize=True)
        (d/"README.txt").write_text("Static PNG masters are 512×512 RGBA. Create/publish a pack with the official Telegram @Stickers bot; metadata and publication require account-side steps.\n",encoding="utf-8")
    if "whatsapp" in targets:
        d=out/"whatsapp"; d.mkdir(exist_ok=True)
        for item,im in pngs:
            dest=d/(item["id"]+".webp"); im.save(dest,"WEBP",lossless=True,method=6)
            if dest.stat().st_size>100_000: print(f"WARNING: {dest.name} exceeds 100 KB; optimize artwork before app import.",file=sys.stderr)
        (d/"pack.json").write_text(json.dumps({"name":data["name"],"publisher":data.get("author",""),"stickers":[{"file":x["id"]+".webp","emojis":["✨"]} for x,_ in pngs]},ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        (d/"README.txt").write_text("WebP files are 512×512. This is an interchange package, not an installed WhatsApp pack. Add through a compatible sticker-pack app or implement a platform-specific Android/iOS integration. Validate current platform rules before publishing.\n",encoding="utf-8")
    if "social" in targets:
        d=out/"social"; d.mkdir(exist_ok=True)
        for item,im in pngs:
            for label,(w,h) in SOCIAL.items():
                canvas=Image.new("RGBA",(w,h),(0,0,0,0)); art=im.copy()
                art.thumbnail((int(w*.78),int(h*.78)),Image.Resampling.LANCZOS)
                canvas.alpha_composite(art,((w-art.width)//2,(h-art.height)//2))
                canvas.save(d/f"{item['id']}-{label}.png",optimize=True)
    if "print" in targets:
        try: from reportlab.pdfgen import canvas
        except ImportError: raise SystemExit("Install ReportLab: python -m pip install reportlab")
        from reportlab.lib.pagesizes import A4
        from reportlab.lib.utils import ImageReader
        pdf=out/"print"/(slug(data["name"])+"-print-sheet.pdf"); pdf.parent.mkdir(parents=True,exist_ok=True)
        c=canvas.Canvas(str(pdf),pagesize=A4); w,h=A4; margin=28; cell=130; cols=4; rows=5
        for index,(item,im) in enumerate(pngs):
            if index and index%(cols*rows)==0: c.showPage()
            slot=index%(cols*rows); col=slot%cols; row=slot//cols
            x=margin+col*cell; y=h-margin-(row+1)*cell
            c.drawImage(ImageReader(im),x+8,y+22,width=cell-16,height=cell-30,preserveAspectRatio=True,anchor="c",mask="auto")
            c.setFont("Helvetica",7); c.drawCentredString(x+cell/2,y+12,item["title"][:28])
        c.save()
    report={"pack":data["name"],"count":len(pngs),"targets":sorted(targets),"masters":"masters/","outputs":"Generated files are local; no external upload or account publishing is performed."}
    (out/"build-report.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(report,ensure_ascii=False,indent=2))
def main():
    p=argparse.ArgumentParser(description=__doc__); sub=p.add_subparsers(required=True)
    a=sub.add_parser("init"); a.add_argument("folder",type=Path); a.add_argument("--name",required=True); a.add_argument("--author",default=""); a.add_argument("--license",default=""); a.add_argument("--language",default="und"); a.set_defaults(func=init_pack)
    a=sub.add_parser("add"); a.add_argument("folder",type=Path); a.add_argument("image",type=Path); a.add_argument("--title"); a.add_argument("--creator"); a.add_argument("--permission"); a.add_argument("--notes"); a.set_defaults(func=add_image)
    a=sub.add_parser("build"); a.add_argument("folder",type=Path); a.add_argument("--out",type=Path,default=Path("dist/stickerforge")); a.add_argument("--targets",default="all"); a.set_defaults(func=build)
    args=p.parse_args(); args.func(args)
if __name__=="__main__": main()
