#!/usr/bin/env python3
"""Verify extracted GitHub Actions source-acquisition artifacts and build a migration manifest."""
import argparse,hashlib,json
from datetime import datetime,timezone
from pathlib import Path
class PreservationError(RuntimeError):pass
def sha256_file(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""):h.update(chunk)
    return h.hexdigest()
def verify_artifacts(root,exclude_ids=None):
    root=Path(root).resolve();exclude_ids=set(exclude_ids or [])
    manifests=sorted(root.rglob("manifest.json"))
    if not manifests:raise PreservationError("no SOURCE_ACQUISITION manifest.json files found")
    records=[];failures=[];excluded=[]
    for manifest_path in manifests:
        data=json.loads(manifest_path.read_text(encoding="utf-8"));results=data.get("results")
        if not isinstance(results,list):raise PreservationError("manifest results must be an array")
        for item in results:
            rid=item.get("id","unknown");status=item.get("status")
            if rid in exclude_ids:
                excluded.append({"manifest":str(manifest_path.relative_to(root)),"id":rid,"status":status or "MISSING_STATUS","reason":"EXPLICITLY_SUPERSEDED"})
                continue
            if status!="DOWNLOADED":
                failures.append({"manifest":str(manifest_path.relative_to(root)),"id":rid,"status":status or "MISSING_STATUS"});continue
            rel=Path(item.get("archive",""))
            if not item.get("archive") or rel.is_absolute() or ".." in rel.parts:raise PreservationError(rid+": unsafe archive path")
            archive=(manifest_path.parent/rel).resolve()
            if root not in archive.parents or archive.is_symlink() or not archive.is_file():raise PreservationError(rid+": archive missing or outside staging root")
            actual=sha256_file(archive);expected=item.get("sha256")
            if not expected or actual!=expected:raise PreservationError(rid+": SHA-256 mismatch (expected "+str(expected)+", got "+actual+")")
            record={"id":rid,"repo":item.get("repo"),"commit":item.get("commit"),"archive":str(archive.relative_to(root)),
                "bytes":archive.stat().st_size,"sha256":actual,"manifest":str(manifest_path.relative_to(root))}
            for key in ("file_count","symlink_count","uncompressed_file_bytes"):
                if item.get(key) is not None:record[key]=item[key]
            records.append(record)
    ids=[x["id"] for x in records]
    if len(ids)!=len(set(ids)):raise PreservationError("duplicate resource IDs across downloaded artifacts")
    return {"schema_version":"1.1.0","generated_at":datetime.now(timezone.utc).isoformat(),"verified":not failures,
        "manifest_count":len(manifests),"resource_count":len(records),"total_bytes":sum(x["bytes"] for x in records),
        "failures":failures,"excluded_entries":excluded,"resources":records}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--root",required=True,type=Path);p.add_argument("--output",required=True,type=Path)
    p.add_argument("--exclude-id",action="append",default=[],help="Explicitly exclude a superseded metadata-only or invalid source entry")
    a=p.parse_args()
    try:
        result=verify_artifacts(a.root,a.exclude_id);a.output.parent.mkdir(parents=True,exist_ok=True)
        a.output.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
        print(json.dumps({k:v for k,v in result.items() if k!="resources"},indent=2))
        return 0 if result["verified"] and result["resource_count"] else 1
    except (OSError,ValueError,PreservationError) as exc:
        print("PRESERVATION ERROR:",exc);return 2
if __name__=="__main__":raise SystemExit(main())
