#!/usr/bin/env python3
"""Byte-exact census of every tracked Git blob at HEAD; never emits file contents."""
from __future__ import annotations
import argparse, collections, csv, hashlib, json, os, re, subprocess, sys
from pathlib import Path

LFS_RE = re.compile(rb"version https://git-lfs.github.com/spec/v1\n")

def git(*args: str) -> bytes:
    return subprocess.check_output(["git", *args])

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="audit-output")
    ns = ap.parse_args()
    out = Path(ns.out); out.mkdir(parents=True, exist_ok=True)
    commit = git("rev-parse", "HEAD").decode().strip()
    tree_sha = git("rev-parse", "HEAD^{tree}").decode().strip()
    raw = git("ls-tree", "-r", "-t", "-z", "--full-tree", "HEAD")
    entries = []
    for record in raw.split(b"\0"):
        if not record: continue
        meta, path_b = record.split(b"\t", 1)
        mode_b, typ_b, sha_b = meta.split(b" ", 2)
        mode, typ, sha = mode_b.decode(), typ_b.decode(), sha_b.decode()
        path = os.fsdecode(path_b)
        entries.append((mode, typ, sha, path))
    rows, failures = [], []
    digest_paths = collections.defaultdict(list)
    ext_bytes, dir_counts, kind_counts = collections.Counter(), collections.Counter(), collections.Counter()
    total_bytes = 0
    for mode, typ, sha, path in entries:
        suffix = Path(path).suffix.lower() or "[no-extension]"
        parent = str(Path(path).parent)
        if typ == "tree":
            kind = "tree"; size = None; digest = None; lfs = False
        elif typ == "commit" or mode == "160000":
            kind = "gitlink"; size = None; digest = None; lfs = False
        elif typ == "blob":
            try:
                data = git("cat-file", "blob", sha)
                size = len(data); digest = hashlib.sha256(data).hexdigest()
                lfs = bool(LFS_RE.match(data))
                kind = "symlink" if mode == "120000" else ("lfs-pointer" if lfs else "blob")
                digest_paths[digest].append(path); total_bytes += size
                ext_bytes[suffix] += size
                dir_counts[parent] += 1
            except Exception as exc:
                failures.append({"path": path, "git_blob": sha, "error": str(exc)})
                kind, size, digest, lfs = "read-failed", None, None, False
        else:
            kind, size, digest, lfs = "unknown", None, None, False
        kind_counts[kind] += 1
        rows.append({"path":path,"mode":mode,"git_type":typ,"git_oid":sha,"kind":kind,
                     "size_bytes":size,"sha256":digest,"lfs_pointer":lfs})
    duplicates = [{"sha256":d,"paths":p,"size_bytes":next((r["size_bytes"] for r in rows if r["sha256"]==d),None)}
                  for d,p in digest_paths.items() if len(p)>1]
    blob_rows = [r for r in rows if r["git_type"]=="blob"]
    summary = {
        "schema_version":"1.0","commit":commit,"tree_sha":tree_sha,
        "tree_entries_including_directories":len(entries),
        "tracked_blobs":len(blob_rows),
        "blob_reads_successful":sum(1 for r in blob_rows if r["sha256"]),
        "blob_read_failures":len(failures),
        "gitlinks":sum(1 for r in rows if r["kind"]=="gitlink"),
        "symlinks":sum(1 for r in rows if r["kind"]=="symlink"),
        "lfs_pointers":sum(1 for r in rows if r["kind"]=="lfs-pointer"),
        "tracked_blob_bytes":total_bytes,
        "exact_duplicate_groups":len(duplicates),
        "exact_duplicate_paths":sum(len(d["paths"]) for d in duplicates),
        "kind_counts":dict(kind_counts),
        "bytes_by_extension":dict(sorted(ext_bytes.items())),
        "files_by_directory":dict(sorted(dir_counts.items())),
        "failures":failures,
        "scope_note":"Tracked snapshot only. Submodule payloads, external LFS payloads, unreachable history objects and semantic duplicates are excluded."
    }
    (out/"summary.json").write_text(json.dumps(summary,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    (out/"manifest.json").write_text(json.dumps(rows,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    (out/"exact-duplicates.json").write_text(json.dumps(duplicates,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    with (out/"manifest.csv").open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]) if rows else ["path"]); w.writeheader(); w.writerows(rows)
    print(json.dumps(summary,indent=2))
    return 1 if failures or summary["blob_reads_successful"] != summary["tracked_blobs"] else 0

if __name__ == "__main__":
    sys.exit(main())
