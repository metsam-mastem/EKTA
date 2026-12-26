#!/usr/bin/env python3
"""Build two verified ZIP volumes from the 50 curated source snapshots."""
import argparse,hashlib,json,zipfile
from pathlib import Path
LIMIT=1_900_000_000

def sha256(path):
    h=hashlib.sha256()
    with Path(path).open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""):h.update(chunk)
    return h.hexdigest()

def collect(root,manifest_path):
    root=Path(root).resolve();data=json.loads(Path(manifest_path).read_text(encoding="utf-8"));resources=data.get("resources",[])
    if not data.get("verified") or data.get("resource_count")!=50 or len(resources)!=50:
        raise ValueError("Expected a verified manifest containing exactly 50 resources")
    if len({x.get("id") for x in resources})!=50:raise ValueError("Resource manifest has missing or duplicate IDs")
    for item in resources:
        p=(root/item["archive"]).resolve()
        if root not in p.parents or p.is_symlink() or not p.is_file() or sha256(p)!=item["sha256"]:
            raise ValueError("Archive missing or SHA-256 mismatch: "+item["id"])
        item["_path"]=p;item["_size"]=p.stat().st_size
    return data,resources

def verify_catalogs(resources,ledger_path,allowlist_path):
    ledger=json.loads(Path(ledger_path).read_text(encoding="utf-8"));allow=json.loads(Path(allowlist_path).read_text(encoding="utf-8"))
    lr=ledger.get("repositories",[]);ar=allow.get("repositories",[])
    if ledger.get("expected_repositories")!=50 or ledger.get("valid_repositories")!=50 or len(lr)!=50:
        raise ValueError("Acquisition ledger does not verify exactly 50 repositories")
    if len(ar)!=50:raise ValueError("Curated allowlist does not contain exactly 50 repositories")
    if any(x.get("review")!="AUDITED_KEEP" or x.get("tier")!="P0" for x in ar):
        raise ValueError("Curated allowlist contains a repository not marked AUDITED_KEEP/P0")
    if sum(int(x.get("archive_bytes",0)) for x in lr)!=int(ledger.get("total_archive_bytes",-1)):
        raise ValueError("Acquisition ledger total_archive_bytes does not match repository records")
    lm={x.get("id"):x for x in lr};am={x.get("id"):x for x in ar}
    if len(lm)!=50 or len(am)!=50:raise ValueError("Ledger or allowlist contains duplicate/missing IDs")
    ids={x["id"] for x in resources}
    if ids!=set(lm) or ids!=set(am):raise ValueError("Repository IDs differ between source manifest, ledger and allowlist")
    for item in resources:
        rid=item["id"];l=lm[rid];a=am[rid]
        for key in ("repo","commit"):
            if item.get(key)!=l.get(key) or item.get(key)!=a.get(key):raise ValueError(f"{rid}: {key} mismatch across manifests")
        if item.get("sha256")!=l.get("sha256"):raise ValueError(f"{rid}: SHA-256 mismatch against acquisition ledger")
        if int(item["_size"])!=int(l.get("archive_bytes",-1)):raise ValueError(f"{rid}: archive size mismatch against acquisition ledger")
    return {"ledger_repositories":len(lr),"allowlist_repositories":len(ar),"matched_repositories":len(ids)}

def pack(root,manifest_path,output_dir,ledger_path,allowlist_path):
    _,resources=collect(root,manifest_path);catalog=verify_catalogs(resources,ledger_path,allowlist_path)
    bins=[{"part":1,"bytes":0,"items":[]},{"part":2,"bytes":0,"items":[]}]
    for item in sorted(resources,key=lambda x:x["_size"],reverse=True):
        choices=[b for b in bins if b["bytes"]+item["_size"]<=LIMIT]
        if not choices:raise ValueError("Two-volume layout cannot fit "+item["id"])
        b=min(choices,key=lambda x:x["bytes"]);b["items"].append(item);b["bytes"]+=item["_size"]
    if any(not b["items"] for b in bins):raise ValueError("Expected both volumes to contain resources")
    out=Path(output_dir);out.mkdir(parents=True,exist_ok=True);results=[]
    for b in bins:
        dest=out/f"ekta-curated-50-sources-part-{b['part']}-of-2.zip";records=[]
        with zipfile.ZipFile(dest,"w",allowZip64=True,compression=zipfile.ZIP_STORED) as z:
            for item in sorted(b["items"],key=lambda x:x["id"]):
                z.write(item["_path"],f"repositories/{item['id']}.tar.gz",compress_type=zipfile.ZIP_STORED)
                records.append({k:item[k] for k in ("id","repo","commit","bytes","sha256","manifest")})
            z.write(Path(manifest_path),"preservation-manifest.json",compress_type=zipfile.ZIP_STORED)
            z.write(Path(ledger_path),"acquisition-ledger-2026-12-17.json",compress_type=zipfile.ZIP_STORED)
            z.write(Path(allowlist_path),"curated-repository-set.json",compress_type=zipfile.ZIP_STORED)
            z.writestr("volume-manifest.json",json.dumps({"schema_version":"1.1.0","part":b["part"],"parts":2,
                "resource_count":len(records),"catalog_verification":catalog,"resources":records},indent=2)+"\n")
        if dest.stat().st_size>=2*1024**3:raise ValueError("Volume exceeds GitHub's 2 GiB asset limit")
        results.append({"file":dest.name,"bytes":dest.stat().st_size,"sha256":sha256(dest),"resource_count":len(records)})
    (out/"SHA256SUMS.txt").write_text("".join(f"{x['sha256']}  {x['file']}\n" for x in results),encoding="utf-8")
    return {"verified":True,"resource_count":50,"catalog_verification":catalog,"volumes":results}

def main():
    p=argparse.ArgumentParser();p.add_argument("--root",required=True);p.add_argument("--manifest",required=True)
    p.add_argument("--ledger",required=True);p.add_argument("--allowlist",required=True);p.add_argument("--output",required=True)
    a=p.parse_args();print(json.dumps(pack(a.root,a.manifest,a.output,a.ledger,a.allowlist),indent=2))
if __name__=="__main__":main()
