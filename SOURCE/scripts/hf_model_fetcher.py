#!/usr/bin/env python3
"""Download one explicitly approved Hugging Face model snapshot to an external local cache."""
from __future__ import annotations
import argparse,hashlib,json,os,re,sys
from datetime import datetime,timezone
from pathlib import Path

def safe_name(value:str)->str:
    return re.sub(r"[^A-Za-z0-9._-]+","_",value).strip("._-")

def preflight_size(siblings):
    total=0; unknown=[]
    for item in siblings:
        size=getattr(item,"size",None)
        if size is None:
            lfs=getattr(item,"lfs",None)
            size=getattr(lfs,"size",None) if lfs else None
        if size is None: unknown.append(getattr(item,"rfilename","<unknown>"))
        else: total+=int(size)
    return total,unknown

def sha256_file(path:Path)->str:
    digest=hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda:stream.read(1024*1024),b""): digest.update(chunk)
    return digest.hexdigest()

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--repo-id",required=True,help="Hugging Face model repository ID, e.g. Qwen/Qwen2.5-Coder-1.5B-Instruct")
    p.add_argument("--revision",default="main",help="Branch/tag/commit; it is resolved to an immutable commit before download")
    p.add_argument("--output",type=Path,default=Path.home()/".cache/ekta/models")
    p.add_argument("--max-gb",type=float,required=True,help="Hard preflight limit for total repository file size")
    p.add_argument("--max-workers",type=int,default=2)
    p.add_argument("--allow-pattern",action="append",default=[])
    p.add_argument("--ignore-pattern",action="append",default=[])
    p.add_argument("--allow-unverified-license",action="store_true")
    p.add_argument("--allow-unknown-size",action="store_true")
    p.add_argument("--accept-model-terms",action="store_true",help="Confirm you reviewed and accept the model repository terms for this download")
    a=p.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+",a.repo_id): p.error("invalid --repo-id")
    if a.max_gb<=0 or a.max_gb>500: p.error("--max-gb must be >0 and <=500")
    if not 1<=a.max_workers<=4: p.error("--max-workers must be 1..4")
    if not a.accept_model_terms: p.error("pass --accept-model-terms only after reviewing the model card and terms")
    token=os.getenv("HF_TOKEN") or os.getenv("HUGGING_FACE_HUB_TOKEN")
    try:
        from huggingface_hub import HfApi,snapshot_download
    except ImportError:
        print("ERROR: install huggingface_hub in the selected environment; no automatic installation is performed",file=sys.stderr)
        return 2
    try:
        api=HfApi(token=token)
        info=api.model_info(a.repo_id,revision=a.revision,files_metadata=True)
        resolved=info.sha
        if not resolved: raise RuntimeError("Hub did not return an immutable commit SHA")
        card=getattr(info,"card_data",None)
        license_value=getattr(card,"license",None) if card else None
        if not license_value and not a.allow_unverified_license:
            raise RuntimeError("model card has no declared license; review manually and pass --allow-unverified-license only if you accept that uncertainty")
        gated=getattr(info,"gated",False)
        if gated and not token:
            raise RuntimeError("repository is gated; authenticate with HF_TOKEN after obtaining access from the model owner")
        siblings=getattr(info,"siblings",[]) or []
        total,unknown=preflight_size(siblings)
        if unknown and not a.allow_unknown_size:
            raise RuntimeError(f"size metadata missing for {len(unknown)} files; use --allow-unknown-size only after manual size review")
        cap=int(a.max_gb*1024**3)
        if total>cap: raise RuntimeError(f"repository preflight size {total} exceeds configured cap {cap}")
        target=a.output.expanduser().resolve()/safe_name(a.repo_id)/resolved
        target.mkdir(parents=True,exist_ok=True)
        local=snapshot_download(repo_id=a.repo_id,repo_type="model",revision=resolved,local_dir=str(target),
                                allow_patterns=a.allow_pattern or None,ignore_patterns=a.ignore_pattern or None,
                                max_workers=a.max_workers,token=token)
        files=[]
        for item in Path(local).rglob("*"):
            if not item.is_file() or ".cache" in item.parts: continue
            if item.is_symlink(): raise RuntimeError(f"symlink in model snapshot requires manual review: {item}")
            files.append({"path":str(item.relative_to(local)),"bytes":item.stat().st_size,"sha256":sha256_file(item)})
        manifest={"schema_version":"1.0.0","generated_at":datetime.now(timezone.utc).isoformat(),
                  "repo_id":a.repo_id,"requested_revision":a.revision,"resolved_commit":resolved,
                  "declared_license":license_value or "UNVERIFIED","license_review":"REQUIRED",
                  "commercial_use_cleared":False,"gated":gated,"preflight_bytes":total,
                  "unknown_size_files":unknown,"local_path":str(local),"files":files}
        (Path(local)/"ekta-model-manifest.json").write_text(json.dumps(manifest,indent=2)+"\n",encoding="utf-8")
        print(f"DOWNLOADED: {a.repo_id}@{resolved}; files={len(files)}; preflight_bytes={total}")
        print(f"Manifest: {Path(local)/'ekta-model-manifest.json'}")
        return 0
    except Exception as exc:
        print("ERROR: "+str(exc),file=sys.stderr)
        return 2

if __name__=="__main__": raise SystemExit(main())
