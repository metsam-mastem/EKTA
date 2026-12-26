#!/usr/bin/env python3
"""Build a two-volume, checksum-verified archive of the curated 50 source repositories."""
import argparse, hashlib, json, zipfile
from pathlib import Path

LIMIT = 1_900_000_000

def sha256(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""): h.update(chunk)
    return h.hexdigest()

def collect(root, manifest_path):
    root=Path(root).resolve()
    data=json.loads(Path(manifest_path).read_text(encoding="utf-8"))
    if not data.get("verified") or data.get("resource_count") != 50:
        raise ValueError("Expected a verified manifest containing exactly 50 resources")
    resources=data.get("resources",[])
    if len(resources)!=50 or len({x.get("id") for x in resources})!=50:
        raise ValueError("Resource manifest has missing or duplicate IDs")
    for item in resources:
        p=(root/item["archive"]).resolve()
        if root not in p.parents or not p.is_file() or sha256(p)!=item["sha256"]:
            raise ValueError("Archive missing or SHA-256 mismatch: "+item["id"])
        item["_path"]=p
        item["_size"]=p.stat().st_size
    return data,resources

def pack(root, manifest_path, output_dir, ledger_path, allowlist_path):
    data,resources=collect(root,manifest_path)
    bins=[{"part":1,"bytes":0,"items":[]},{"part":2,"bytes":0,"items":[]}]
    for item in sorted(resources,key=lambda x:x["_size"],reverse=True):
        choices=[b for b in bins if b["bytes"]+item["_size"]<=LIMIT]
        if not choices: raise ValueError("Two-volume layout cannot fit "+item["id"])
        b=min(choices,key=lambda x:x["bytes"])
        b["items"].append(item);b["bytes"]+=item["_size"]
    if any(not b["items"] for b in bins): raise ValueError("Expected both volumes to contain resources")
    out=Path(output_dir);out.mkdir(parents=True,exist_ok=True)
    results=[]
    for b in bins:
        dest=out/f"ekta-curated-50-sources-part-{b['part']}-of-2.zip"
        records=[]
        with zipfile.ZipFile(dest,"w",allowZip64=True,compression=zipfile.ZIP_STORED) as z:
            for item in sorted(b["items"],key=lambda x:x["id"]):
                name=f"repositories/{item['id']}.tar.gz"
                z.write(item["_path"],name,compress_type=zipfile.ZIP_STORED)
                records.append({k:item[k] for k in ("id","repo","commit","bytes","sha256","manifest")})
            z.write(Path(manifest_path),"preservation-manifest.json",compress_type=zipfile.ZIP_STORED)
            z.write(Path(ledger_path),"acquisition-ledger-2026-12-17.json",compress_type=zipfile.ZIP_STORED)
            z.write(Path(allowlist_path),"curated-repository-set.json",compress_type=zipfile.ZIP_STORED)
            z.writestr("volume-manifest.json",json.dumps({"schema_version":"1.0.0","part":b["part"],"parts":2,"resource_count":len(records),"resources":records},indent=2)+"\n")
        if dest.stat().st_size>=2*1024**3: raise ValueError("Volume exceeds GitHub's 2 GiB asset limit")
        results.append({"file":dest.name,"bytes":dest.stat().st_size,"sha256":sha256(dest),"resource_count":len(records)})
    (out/"SHA256SUMS.txt").write_text("".join(f"{x['sha256']}  {x['file']}\n" for x in results),encoding="utf-8")
    return {"verified":True,"resource_count":50,"volumes":results}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--root",required=True);p.add_argument("--manifest",required=True)
    p.add_argument("--ledger",required=True);p.add_argument("--allowlist",required=True)
    p.add_argument("--output",required=True)
    a=p.parse_args()
    print(json.dumps(pack(a.root,a.manifest,a.output,a.ledger,a.allowlist),indent=2))
if __name__=="__main__": main()
