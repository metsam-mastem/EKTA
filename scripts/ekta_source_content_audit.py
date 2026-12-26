#!/usr/bin/env python3
"""Byte-level TAR.GZ audit for the 50 curated repository snapshots; report only."""
import argparse,hashlib,json,tarfile
from collections import defaultdict
from pathlib import Path,PurePosixPath
CHUNK=1024*1024

def file_hash(path):
    h=hashlib.sha256()
    with Path(path).open("rb") as f:
        for b in iter(lambda:f.read(CHUNK),b""): h.update(b)
    return h.hexdigest()

def stream_hash(stream):
    h=hashlib.sha256();size=0
    while True:
        b=stream.read(CHUNK)
        if not b: break
        size+=len(b);h.update(b)
    return h.hexdigest(),size

def audit(root,manifest_path):
    root=Path(root).resolve();data=json.loads(Path(manifest_path).read_text(encoding="utf-8"))
    resources=data.get("resources",[])
    if not data.get("verified") or data.get("resource_count")!=50 or len(resources)!=50:
        raise ValueError("Expected exactly 50 verified repository archives")
    ids=set();contents=defaultdict(list);repos=[];errors=[];empty=[]
    total_archives=total_file_bytes=file_count=0
    for item in resources:
        rid=item.get("id")
        if not rid or rid in ids: raise ValueError("Missing or duplicate repository ID")
        ids.add(rid);rel=PurePosixPath(item.get("archive",""))
        if rel.is_absolute() or ".." in rel.parts: raise ValueError("Unsafe archive path: "+rid)
        archive=(root/str(rel)).resolve()
        if root not in archive.parents or archive.is_symlink() or not archive.is_file(): raise ValueError("Missing/unsafe archive: "+rid)
        ah=file_hash(archive)
        if ah!=item.get("sha256"): raise ValueError("Repository archive SHA-256 mismatch: "+rid)
        n=0;sz=0
        with tarfile.open(archive,"r:gz") as tf:
            for m in tf:
                p=PurePosixPath(m.name)
                if p.is_absolute() or ".." in p.parts:
                    errors.append({"repo_id":rid,"path":m.name,"issue":"unsafe_member_path"});continue
                if m.isdir() or m.issym() or m.islnk(): continue
                if not m.isfile():
                    errors.append({"repo_id":rid,"path":m.name,"issue":"unsupported_member"});continue
                f=tf.extractfile(m)
                if f is None: errors.append({"repo_id":rid,"path":m.name,"issue":"unreadable_member"});continue
                digest,size=stream_hash(f);n+=1;sz+=size;file_count+=1;total_file_bytes+=size
                if size==0: empty.append({"repo_id":rid,"path":m.name})
                else: contents[digest].append({"repo_id":rid,"path":m.name,"bytes":size})
        total_archives+=archive.stat().st_size
        repos.append({"id":rid,"repo":item.get("repo"),"commit":item.get("commit"),"archive_bytes":archive.stat().st_size,
            "regular_files":n,"uncompressed_bytes":sz,"sha256":ah})
    dups=[];dupe_bytes=0
    for digest,items in contents.items():
        if len(items)>1:
            dups.append({"sha256":digest,"bytes":items[0]["bytes"],"occurrences":len(items),"files":items})
            dupe_bytes+=sum(x["bytes"] for x in items[1:])
    return {"schema_version":"1.0.0","verified":not errors,"repository_count":len(repos),"archive_bytes":total_archives,
        "regular_file_count":file_count,"uncompressed_file_bytes":total_file_bytes,"duplicate_content_groups":len(dups),
        "duplicate_occurrences_excess":sum(x["occurrences"]-1 for x in dups),"duplicate_bytes_excess_estimate":dupe_bytes,
        "zero_byte_file_count":len(empty),"zero_byte_files":empty,"unsafe_or_invalid_members":errors,
        "duplicate_content":dups,"repositories":repos,
        "retention_policy":"No source files are removed: cross-repository identical files may be required by independent repository snapshots."}

def main():
    p=argparse.ArgumentParser();p.add_argument("--root",required=True);p.add_argument("--manifest",required=True);p.add_argument("--output",required=True)
    a=p.parse_args();r=audit(a.root,a.manifest);Path(a.output).write_text(json.dumps(r,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({k:v for k,v in r.items() if k not in ("duplicate_content","repositories","zero_byte_files")},indent=2))
    if not r["verified"]: raise SystemExit(2)
if __name__=="__main__": main()
