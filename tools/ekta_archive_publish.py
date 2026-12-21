#!/usr/bin/env python3
"""Publish local ZIP/binary files as immutable EKTA GitHub Release assets."""
from __future__ import annotations
import argparse, hashlib, json, re, shutil, subprocess, sys, tempfile, zipfile
from datetime import datetime, timezone
from pathlib import Path
DEFAULT_REPOSITORY = "metsam-mastem/EKTA"
MAX_RELEASE_ASSET_BYTES = 2 * 1024**3
class PublishError(RuntimeError): pass
def sha256_file(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""): h.update(chunk)
    return h.hexdigest()
def inspect_file(source):
    source=source.expanduser()
    if source.is_symlink() or not source.is_file(): raise PublishError("input must be a regular file, not a symlink")
    source=source.resolve(); size=source.stat().st_size
    if size<=0: raise PublishError("empty files cannot be published")
    if size>=MAX_RELEASE_ASSET_BYTES: raise PublishError("file must be smaller than GitHub's 2 GiB per-asset limit")
    out={"file_name":source.name,"size_bytes":size,"sha256":sha256_file(source),"format":source.suffix.lower().lstrip(".") or "binary","zip_integrity":"NOT_APPLICABLE"}
    if source.suffix.lower()==".zip":
        try:
            with zipfile.ZipFile(source) as z:
                bad=z.testzip()
                if bad: raise PublishError("ZIP CRC failure: "+bad)
                out["zip_integrity"]="PASS"; out["zip_entries"]=len(z.infolist())
        except (OSError,zipfile.BadZipFile) as e: raise PublishError("invalid ZIP: "+str(e)) from e
    return out
def safe_tag(filename,digest):
    stem=re.sub(r"[^a-z0-9._-]+","-",Path(filename).stem.lower()).strip(".-_")[:48] or "archive"
    return f"archive-{stem}-{digest[:12]}"
def publish(source,repository=DEFAULT_REPOSITORY,tag=None,title=None,notes=None,target=None,dry_run=False):
    source=Path(source).expanduser(); details=inspect_file(source); source=source.resolve()
    tag=tag or safe_tag(source.name,details["sha256"])
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,99}",tag): raise PublishError("invalid release tag")
    manifest={"schema_version":"1.0.0","record_type":"ekta.release-asset","repository":repository,"release_tag":tag,"asset":details,
      "provenance":{"publisher":"EKTA Archive Publisher","source_file_name":source.name,"published_at":datetime.now(timezone.utc).isoformat()},
      "verification":{"sha256":"PASS","zip_integrity":details["zip_integrity"],"overwrite_policy":"REFUSE_EXISTING_RELEASE_TAG"}}
    if dry_run: return {"status":"DRY_RUN","tag":tag,"manifest":manifest}
    if not shutil.which("gh"): raise PublishError("GitHub CLI gh is required; run gh auth login after installation")
    check=subprocess.run(["gh","release","view",tag,"--repo",repository],text=True,capture_output=True,check=False)
    if check.returncode==0: raise PublishError("release tag already exists; refusing overwrite: "+tag)
    with tempfile.TemporaryDirectory(prefix="ekta-release-") as tmp:
        mp=Path(tmp)/"release-manifest.json"; sp=Path(tmp)/"SHA256SUMS.txt"
        mp.write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
        sp.write_text(f'{details["sha256"]}  {source.name}\n',encoding="utf-8")
        cmd=["gh","release","create",tag,str(source),str(mp),str(sp),"--repo",repository,"--title",title or "EKTA archive: "+source.name,
             "--notes",notes or "Immutable EKTA archive asset. SHA-256: "+details["sha256"],"--latest=false"]
        if target: cmd.extend(["--target",target])
        result=subprocess.run(cmd,text=True,capture_output=True,check=False)
        if result.returncode: raise PublishError((result.stderr or result.stdout or "gh release create failed").strip())
        return {"status":"PUBLISHED","tag":tag,"repository":repository,"asset":details,"stdout":result.stdout.strip()}
def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("file",type=Path)
    p.add_argument("--repo",default=DEFAULT_REPOSITORY); p.add_argument("--tag"); p.add_argument("--title"); p.add_argument("--notes"); p.add_argument("--target")
    p.add_argument("--dry-run",action="store_true"); a=p.parse_args(argv)
    try: print(json.dumps(publish(a.file,a.repo,a.tag,a.title,a.notes,a.target,a.dry_run),indent=2,ensure_ascii=False)); return 0
    except (PublishError,OSError) as e: print("ERROR: "+str(e),file=sys.stderr); return 2
if __name__=="__main__": raise SystemExit(main())
