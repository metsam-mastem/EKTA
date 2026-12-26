#!/usr/bin/env python3
"""Byte-level integrity and duplicate-content audit for curated source archives."""
import argparse,hashlib,json,tarfile
from collections import defaultdict
from pathlib import Path,PurePosixPath
CHUNK=1024*1024
def sha256_stream(stream):
    h=hashlib.sha256();size=0
    while True:
        chunk=stream.read(CHUNK)
        if not chunk:break
        size+=len(chunk);h.update(chunk)
    return h.hexdigest(),size
def file_sha256(path):
    h=hashlib.sha256()
    with Path(path).open("rb") as f:
        for chunk in iter(lambda:f.read(CHUNK),b""):h.update(chunk)
    return h.hexdigest()
def audit(root,manifest_path,ledger_path=None):
    root=Path(root).resolve();manifest=json.loads(Path(manifest_path).read_text(encoding="utf-8"));resources=manifest.get("resources",[])
    ledger=None;ledger_items={}
    if ledger_path:
        ledger=json.loads(Path(ledger_path).read_text(encoding="utf-8"));ledger_items={x.get("id"):x for x in ledger.get("repositories",[])}
        if len(ledger_items)!=50:raise ValueError("Acquisition ledger must contain exactly 50 unique repositories")
    if not manifest.get("verified") or manifest.get("resource_count")!=50 or len(resources)!=50:
        raise ValueError("Expected exactly 50 verified repository archives")
    seen=set();content=defaultdict(list);repos=[];errors=[];empty=[]
    total_archive_bytes=total_member_bytes=total_files=total_symlinks=0
    for item in resources:
        rid=item.get("id")
        if not rid or rid in seen:raise ValueError("Missing or duplicate repository ID")
        seen.add(rid);rel=PurePosixPath(item.get("archive",""))
        if rel.is_absolute() or ".." in rel.parts:raise ValueError("Unsafe archive path: "+rid)
        archive=(root/str(rel)).resolve()
        if root not in archive.parents or archive.is_symlink() or not archive.is_file():raise ValueError("Missing or unsafe archive: "+rid)
        ah=file_sha256(archive)
        if ah!=item.get("sha256"):raise ValueError("Repository archive SHA-256 mismatch: "+rid)
        n=sz=symlinks=hardlinks=0
        with tarfile.open(archive,"r:gz") as tf:
            for m in tf:
                p=PurePosixPath(m.name)
                if p.is_absolute() or ".." in p.parts:
                    errors.append({"repo_id":rid,"path":m.name,"issue":"unsafe_member_path"});continue
                if m.isdir():continue
                if m.issym():
                    symlinks+=1
                    if PurePosixPath(m.linkname).is_absolute():errors.append({"repo_id":rid,"path":m.name,"issue":"absolute_symlink_target"})
                    continue
                if m.islnk():hardlinks+=1;continue
                if not m.isfile():errors.append({"repo_id":rid,"path":m.name,"issue":"unsupported_member"});continue
                stream=tf.extractfile(m)
                if stream is None:errors.append({"repo_id":rid,"path":m.name,"issue":"unreadable_member"});continue
                digest,size=sha256_stream(stream);n+=1;sz+=size;total_files+=1;total_member_bytes+=size
                if size==0:empty.append({"repo_id":rid,"path":m.name})
                else:content[digest].append({"repo_id":rid,"path":m.name,"bytes":size})
        total_archive_bytes+=archive.stat().st_size;total_symlinks+=symlinks
        record={"id":rid,"repo":item.get("repo"),"commit":item.get("commit"),"archive_bytes":archive.stat().st_size,
            "regular_files":n,"symlinks":symlinks,"hardlinks":hardlinks,"uncompressed_file_bytes":sz,"sha256":ah}
        if ledger is not None:
            expected=ledger_items.get(rid)
            if expected is None:errors.append({"repo_id":rid,"issue":"missing_from_ledger"})
            else:
                checks=(("repo",item.get("repo")),("commit",item.get("commit")),("sha256",ah),("archive_bytes",archive.stat().st_size),("file_count",n))
                for key,actual in checks:
                    if expected.get(key)!=actual:errors.append({"repo_id":rid,"issue":"ledger_mismatch","field":key,"expected":expected.get(key),"actual":actual})
                if expected.get("symlink_count") is not None and int(expected["symlink_count"])!=symlinks:
                    errors.append({"repo_id":rid,"issue":"ledger_mismatch","field":"symlink_count","expected":expected["symlink_count"],"actual":symlinks})
        repos.append(record)
    if ledger is not None:
        if seen!=set(ledger_items):errors.append({"issue":"ledger_repository_set_mismatch","audit_count":len(seen),"ledger_count":len(ledger_items)})
        if total_archive_bytes!=int(ledger.get("total_archive_bytes",-1)):
            errors.append({"issue":"ledger_total_archive_bytes_mismatch","expected":ledger.get("total_archive_bytes"),"actual":total_archive_bytes})
    duplicates=[];duplicate_bytes=0
    for digest,entries in content.items():
        if len(entries)>1:
            duplicate_bytes+=sum(x["bytes"] for x in entries[1:]);duplicates.append({"sha256":digest,"bytes":entries[0]["bytes"],"occurrences":len(entries),"files":entries})
    return {"schema_version":"1.1.0","verified":not errors,"repository_count":len(repos),"archive_bytes":total_archive_bytes,
        "regular_file_count":total_files,"symlink_count":total_symlinks,"uncompressed_file_bytes":total_member_bytes,
        "duplicate_content_groups":len(duplicates),"duplicate_occurrences_excess":sum(x["occurrences"]-1 for x in duplicates),
        "duplicate_bytes_excess_estimate":duplicate_bytes,"zero_byte_file_count":len(empty),"zero_byte_files":empty,
        "unsafe_or_invalid_members":errors,"duplicate_content":duplicates,"repositories":repos,
        "retention_policy":"No repository files are removed; identical files across separate repositories may be required by independent snapshots."}
def main():
    p=argparse.ArgumentParser();p.add_argument("--root",required=True);p.add_argument("--manifest",required=True);p.add_argument("--ledger");p.add_argument("--output",required=True)
    a=p.parse_args();r=audit(a.root,a.manifest,a.ledger);Path(a.output).write_text(json.dumps(r,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({k:v for k,v in r.items() if k not in ("duplicate_content","repositories","zero_byte_files")},indent=2))
    if not r["verified"]:raise SystemExit(2)
if __name__=="__main__":main()
