#!/usr/bin/env python3
"""Validate a replacement OpenEmbedded-Core source snapshot without extraction."""
import argparse,hashlib,json,tarfile
from pathlib import Path,PurePosixPath
COMMIT="176ee54aaf44248135a8e87238b8553f54318f36"
REPO="openembedded/openembedded-core"
EXPECTED_FILES=5040
EXPECTED_SYMLINKS=22
def sha256(path):
    h=hashlib.sha256()
    with Path(path).open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""):h.update(chunk)
    return h.hexdigest()
def inspect_archive(path,expected_files=EXPECTED_FILES,expected_symlinks=EXPECTED_SYMLINKS):
    path=Path(path);count=symlinks=0;names=set();bytes_total=0;unsafe=[]
    with tarfile.open(path,"r:gz") as archive:
        for member in archive:
            name=member.name;rel=PurePosixPath(name)
            if rel.is_absolute() or ".." in rel.parts:unsafe.append(name)
            if name in names:raise ValueError("Duplicate TAR member path: "+name)
            names.add(name)
            if member.isfile():count+=1;bytes_total+=member.size
            elif member.issym():symlinks+=1
    if unsafe:raise ValueError("Unsafe TAR member paths: "+", ".join(unsafe[:5]))
    if count!=expected_files:raise ValueError(f"Expected {expected_files} regular files, found {count}")
    if symlinks!=expected_symlinks:raise ValueError(f"Expected {expected_symlinks} symlinks, found {symlinks}")
    return {"archive_bytes":path.stat().st_size,"sha256":sha256(path),"file_count":count,"symlink_count":symlinks,"uncompressed_file_bytes":bytes_total}
def build_manifest(archive,output,expected_files=EXPECTED_FILES,expected_symlinks=EXPECTED_SYMLINKS):
    info=inspect_archive(archive,expected_files,expected_symlinks);name=f"openembedded-core-{COMMIT[:12]}.tar.gz"
    record={"id":"openembedded-core","repo":REPO,"html_url":"https://github.com/openembedded/openembedded-core",
        "license_spdx":"NOASSERTION","license_review":"REQUIRED","default_branch":"master","github_size_kb":234840,
        "profiles":["hardware"],"tier":"P0","review":"AUDITED_KEEP","commit":COMMIT,"status":"DOWNLOADED",
        "archive":f"repositories/{name}","bytes":info["archive_bytes"],"sha256":info["sha256"],
        "file_count":info["file_count"],"symlink_count":info["symlink_count"],
        "uncompressed_file_bytes":info["uncompressed_file_bytes"],"acquisition_mode":"GITHUB_TARBALL_REPLACEMENT"}
    data={"schema_version":"1.0.0","source":"https://api.github.com/repos/openembedded/openembedded-core/tarball/"+COMMIT,
        "expected_resource_count":1,"results":[record]}
    out=Path(output);out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8")
    return record
def main():
    p=argparse.ArgumentParser();p.add_argument("--archive",required=True);p.add_argument("--output",required=True)
    p.add_argument("--expected-files",type=int,default=EXPECTED_FILES);p.add_argument("--expected-symlinks",type=int,default=EXPECTED_SYMLINKS)
    a=p.parse_args();print(json.dumps(build_manifest(a.archive,a.output,a.expected_files,a.expected_symlinks),indent=2))
if __name__=="__main__":main()
