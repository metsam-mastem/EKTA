#!/usr/bin/env python3
"""License-aware parallel downloader for EKTA design source archives.

Only downloads manifest entries marked source-archive with license_verified=true.
Validates ZIP CRC, size cap, license file presence and SHA-256. Never extracts or
executes downloaded content.
"""
from __future__ import annotations
import argparse, concurrent.futures, hashlib, json, pathlib, re, sys, time, urllib.request, zipfile
from urllib.parse import urlparse
from datetime import datetime, timezone

UA="EKTA-Design-Resource-Vault/1.0 (+https://github.com/metsam-mastem/ekta)"
LICENSE_NAMES={"license","license.txt","license.md","copying","copying.txt","notice","notice.txt"}

def sha256(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""): h.update(chunk)
    return h.hexdigest()

def safe_id(s): return re.sub(r"[^A-Za-z0-9._-]+","_",s)[:100] or "asset"

def verify_zip(path,max_bytes):
    if path.stat().st_size>max_bytes: raise ValueError("archive exceeds configured size cap")
    if not zipfile.is_zipfile(path): raise ValueError("response is not a ZIP archive")
    with zipfile.ZipFile(path) as z:
        bad=z.testzip()
        if bad: raise ValueError(f"ZIP CRC failure: {bad}")
        names=[n for n in z.namelist() if not n.endswith("/")]
        if not names: raise ValueError("empty archive")
        if any(n.startswith("/") or ".." in pathlib.PurePosixPath(n).parts for n in names):
            raise ValueError("unsafe archive path detected")
        root_license=any(pathlib.PurePosixPath(n).name.lower() in LICENSE_NAMES for n in names)
        if not root_license: raise ValueError("no license/notice file found in archive")
        return {"entries":len(names),"uncompressed_bytes":sum(i.file_size for i in z.infolist()),"license_file_present":True}

def download(item,out,max_bytes,retries):
    parsed=urlparse(item["download_url"])
    if parsed.scheme!="https" or parsed.hostname!="codeload.github.com":
        return {"id":item["id"],"status":"failed","error":"download host is not allowlisted"}
    dest=out/(safe_id(item["id"])+".zip")
    if dest.exists():
        return {"id":item["id"],"status":"already-present","bytes":dest.stat().st_size,"sha256":sha256(dest)}
    req=urllib.request.Request(item["download_url"],headers={"User-Agent":UA})
    err=None
    for attempt in range(retries+1):
        try:
            tmp=dest.with_suffix(".part")
            with urllib.request.urlopen(req,timeout=90) as r,tmp.open("wb") as f:
                ctype=r.headers.get("Content-Type","")
                if "text/html" in ctype.lower(): raise ValueError("server returned HTML, not archive")
                total=0
                while True:
                    b=r.read(1024*1024)
                    if not b: break
                    total+=len(b)
                    if total>max_bytes: raise ValueError("download exceeded size cap")
                    f.write(b)
            check=verify_zip(tmp,max_bytes)
            digest=sha256(tmp); tmp.replace(dest)
            return {"id":item["id"],"status":"downloaded","path":str(dest),"bytes":dest.stat().st_size,"sha256":digest,**check}
        except Exception as e:
            err=str(e)
            try: tmp.unlink(missing_ok=True)
            except Exception: pass
            if attempt<retries: time.sleep(min(2**attempt,8))
    return {"id":item["id"],"status":"failed","error":err}

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--manifest",default="resources/design/manifest.json")
    ap.add_argument("--output",default="build/design-vault")
    ap.add_argument("--max-mb",type=int,default=100)
    ap.add_argument("--workers",type=int,default=4)
    ap.add_argument("--retries",type=int,default=2)
    ap.add_argument("--dry-run",action="store_true")
    a=ap.parse_args()
    m=json.loads(pathlib.Path(a.manifest).read_text(encoding="utf-8"))
    topics={t["id"]:t["max_assets"] for t in m["topics"]}
    style_ids={x["id"] for x in m["styles"]}
    style_counts={k:0 for k in style_ids}
    for x in m["assets"]:
        if x.get("style") not in style_ids: raise SystemExit(f"Unknown style id on {x.get('id')}: {x.get('style')}")
        if x.get("download_status") != "excluded": style_counts[x["style"]]+=1
    bad_styles={k:v for k,v in style_counts.items() if v != m["download_limits"]["assets_per_style"]}
    if bad_styles: raise SystemExit(f"Expected exactly {m['download_limits']['assets_per_style']} assets per style: {bad_styles}")
    counts={}
    for x in m["assets"]:
        if x.get("download_status")=="excluded": continue
        counts[x["topic"]]=counts.get(x["topic"],0)+(x.get("kind")=="source-archive" and x.get("license_verified") is True)
    violations={k:v for k,v in counts.items() if v>topics.get(k,0)}
    if violations: raise SystemExit(f"Topic cap violation: {violations}")
    items=[x for x in m["assets"] if x.get("kind")=="source-archive" and x.get("license_verified") is True and x.get("download_url")]
    if a.dry_run:
        print(json.dumps({"eligible":len(items),"items":[{"id":x["id"],"url":x["download_url"],"license":x["license"]} for x in items]},indent=2))
        return 0
    out=pathlib.Path(a.output); out.mkdir(parents=True,exist_ok=True)
    limit=a.max_mb*1024*1024
    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1,a.workers)) as pool:
        results=list(pool.map(lambda x:download(x,out,limit,a.retries),items))
    payload=[x for x in results if x["status"] in ("downloaded","already-present")]
    archive=out/m["download_profile"]["bundle_name"]
    files=sorted(p for p in out.glob("*.zip") if p.name!=archive.name)
    with zipfile.ZipFile(archive,"w",compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for p in files: z.write(p,p.name)
    report={"created_at":datetime.now(timezone.utc).isoformat(),"results":results,
      "downloaded_items":len(payload),"failed_items":sum(x["status"]=="failed" for x in results),
      "payload_bytes":sum(x["bytes"] for x in payload),"bundle_bytes":archive.stat().st_size,
      "bundle_path":str(archive)}
    (out/"download-report.json").write_text(json.dumps(report,indent=2),encoding="utf-8")
    (out/"SHA256SUMS.txt").write_text("".join(f"{sha256(p)}  {p.name}\n" for p in files),encoding="utf-8")
    print(json.dumps(report,indent=2))
    return 0 if report["failed_items"]==0 else 2

if __name__=="__main__": sys.exit(main())
