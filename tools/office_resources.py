#!/usr/bin/env python3
"""License-aware downloader and packager for EKTA Office Resource Vault.

Downloads ONLY manifest entries with an explicitly verified direct_url.
Does not crawl catalog pages, execute installers, or extract archives.
"""
from __future__ import annotations
import argparse, concurrent.futures, hashlib, json, os, pathlib, sys, time, urllib.request, zipfile
from datetime import datetime, timezone

UA = "EKTA-Office-Resource-Vault/1.0 (+https://github.com/metsam-mastem/ekta)"
def sha256(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""): h.update(chunk)
    return h.hexdigest()

def safe_name(value: str) -> str:
    return "".join(c if c.isalnum() or c in "._-" else "_" for c in value)[:150] or "download"

def fetch(item, root, timeout, retries):
    url = item.get("direct_url")
    if not url: return {"id": item.get("id"), "status": "catalog-only", "url": item.get("official_page") or item.get("url")}
    name = safe_name(item.get("filename") or pathlib.PurePosixPath(url.split("?",1)[0]).name or item.get("id","asset"))
    dest = root / safe_name(item.get("category","uncategorized")) / name
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists():
        return {"id":item.get("id"),"status":"already-present","path":str(dest),"bytes":dest.stat().st_size,"sha256":sha256(dest),"url":url}
    req = urllib.request.Request(url, headers={"User-Agent":UA})
    last = None
    for attempt in range(retries + 1):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as response, dest.open("wb") as out:
                while True:
                    block = response.read(1024 * 1024)
                    if not block: break
                    out.write(block)
            return {"id":item.get("id"),"status":"downloaded","path":str(dest),"bytes":dest.stat().st_size,"sha256":sha256(dest),"url":url,"license":item.get("license")}
        except Exception as exc:
            last = str(exc)
            try: dest.unlink(missing_ok=True)
            except Exception: pass
            time.sleep(min(2 ** attempt, 8))
    return {"id":item.get("id"),"status":"failed","url":url,"error":last}

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--manifest",default="resources/office/manifest.json")
    ap.add_argument("--output",default="build/office-vault")
    ap.add_argument("--timeout",type=int,default=45)
    ap.add_argument("--retries",type=int,default=2)
    ap.add_argument("--workers",type=int,default=4)
    ap.add_argument("--dry-run",action="store_true")
    args=ap.parse_args()
    manifest=json.loads(pathlib.Path(args.manifest).read_text(encoding="utf-8"))
    root=pathlib.Path(args.output).resolve()
    entries=[]
    for group in ("software","direct_downloads"):
        for item in manifest.get(group,[]): entries.append({**item,"category":item.get("category",group)})
    if args.dry_run:
        for x in entries: print(f"{x.get('id')}: {x.get('direct_url') or x.get('official_page') or x.get('url') or '[no URL]'}")
        print(f"Downloadable direct URLs: {sum(bool(x.get('direct_url')) for x in entries)} / {len(entries)}")
        return 0
    root.mkdir(parents=True,exist_ok=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1,args.workers)) as pool:
        results=list(pool.map(lambda x:fetch(x,root,args.timeout,args.retries),entries))
    report={"created_at":datetime.now(timezone.utc).isoformat(),"manifest":args.manifest,"results":results}
    (root/"download-report.json").write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding="utf-8")
    files=[p for p in root.rglob("*") if p.is_file() and p.name!="office-vault.zip"]
    with (root/"SHA256SUMS.txt").open("w",encoding="utf-8") as f:
        for p in sorted(files): f.write(f"{sha256(p)}  {p.relative_to(root).as_posix()}\n")
    archive=root/"office-vault.zip"
    with zipfile.ZipFile(archive,"w",compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for p in sorted(files): z.write(p,p.relative_to(root).as_posix())
    downloaded=[x for x in results if x.get("status") in ("downloaded","already-present")]
    print(json.dumps({"items":len(results),"downloaded_or_present":len(downloaded),"failed":sum(x.get("status")=="failed" for x in results),"payload_bytes":sum(x.get("bytes",0) for x in downloaded),"zip_bytes":archive.stat().st_size,"archive":str(archive)},indent=2))
    return 0 if not any(x.get("status")=="failed" for x in results) else 2
if __name__=="__main__": sys.exit(main())
