#!/usr/bin/env python3
"""Bounded sequential GitHub archive downloader; never extracts or executes source."""
import argparse,hashlib,json,os,re,shutil,subprocess,sys,tarfile,tempfile,time,urllib.error,urllib.parse,urllib.request
from datetime import datetime,timezone
from pathlib import Path
API="https://api.github.com"
class AcquisitionError(RuntimeError): pass
def now(): return datetime.now(timezone.utc).isoformat()
def safe_id(s): return re.sub(r"[^A-Za-z0-9._-]+","_",s).strip("._-")
def get_bytes(url,token=None,cap=None,timeout=60):
 h={"User-Agent":"EKTA-SOURCE-Acquirer/1.0","Accept":"application/vnd.github+json","X-GitHub-Api-Version":"2022-11-28"}
 if token and url.startswith(API+"/"): h["Authorization"]="Bearer "+token
 req=urllib.request.Request(url,headers=h)
 for attempt in range(5):
  try:
   with urllib.request.urlopen(req,timeout=timeout) as res:
    declared=res.headers.get("Content-Length")
    if cap is not None and declared and int(declared)>cap: raise AcquisitionError("Content-Length exceeds cap")
    data=bytearray()
    while True:
     chunk=res.read(1024*1024)
     if not chunk: break
     data.extend(chunk)
     if cap is not None and len(data)>cap: raise AcquisitionError("stream exceeded cap")
    return bytes(data)
  except urllib.error.HTTPError as e:
   if e.code not in (403,429) and e.code<500: raise AcquisitionError("HTTP "+str(e.code)) from e
   retry=e.headers.get("Retry-After"); reset=e.headers.get("X-RateLimit-Reset")
   delay=max(1,int(retry)) if retry else (max(1,int(reset)-int(time.time())+2) if reset and e.headers.get("X-RateLimit-Remaining")=="0" else min(60*2**attempt,900))
   if attempt==4: raise AcquisitionError("rate/server retry budget exhausted") from e
   time.sleep(delay)
  except (urllib.error.URLError,TimeoutError) as e:
   if attempt==4: raise AcquisitionError("network failure: "+str(e)) from e
   time.sleep(min(3*2**attempt,30))
 raise AcquisitionError("request failed")
def download_to_file(url,dest,cap,timeout=180):
    """Stream a public archive to disk with bounded bytes and incremental SHA-256."""
    headers={"User-Agent":"EKTA-SOURCE-Acquirer/1.0","Accept":"application/vnd.github+json"}
    req=urllib.request.Request(url,headers=headers)
    tmp=dest.with_suffix(dest.suffix+".part")
    for attempt in range(5):
        try:
            with urllib.request.urlopen(req,timeout=timeout) as res:
                declared=res.headers.get("Content-Length")
                if declared and int(declared)>cap: raise AcquisitionError("archive Content-Length exceeds cap")
                digest=hashlib.sha256(); total=0
                dest.parent.mkdir(parents=True,exist_ok=True)
                with tmp.open("wb") as stream:
                    while True:
                        chunk=res.read(1024*1024)
                        if not chunk: break
                        total+=len(chunk)
                        if total>cap: raise AcquisitionError("archive stream exceeded cap")
                        digest.update(chunk); stream.write(chunk)
                tmp.replace(dest)
                return total,digest.hexdigest()
        except AcquisitionError:
            tmp.unlink(missing_ok=True)
            raise
        except urllib.error.HTTPError as e:
            tmp.unlink(missing_ok=True)
            if e.code not in (403,429) and e.code<500: raise AcquisitionError("archive HTTP "+str(e.code)) from e
            retry=e.headers.get("Retry-After"); reset=e.headers.get("X-RateLimit-Reset")
            delay=max(1,int(retry)) if retry else (max(1,int(reset)-int(time.time())+2) if reset and e.headers.get("X-RateLimit-Remaining")=="0" else min(60*2**attempt,900))
            if attempt==4: raise AcquisitionError("archive retry budget exhausted") from e
            time.sleep(delay)
        except (urllib.error.URLError,TimeoutError) as e:
            tmp.unlink(missing_ok=True)
            if attempt==4: raise AcquisitionError("archive network failure: "+str(e)) from e
            time.sleep(min(3*2**attempt,30))
    raise AcquisitionError("archive download failed")
def archive_worktree(source,dest,sha,cap,required_paths=None):
    required_paths=required_paths or []
    for rel in required_paths:
        if not (source/rel).exists(): raise AcquisitionError("required source path missing: "+rel)
    dest.parent.mkdir(parents=True,exist_ok=True)
    with tarfile.open(dest,"w:gz") as archive:
        def safe_member(member):
            if ".git" in Path(member.name).parts: return None
            return member
        archive.add(source,arcname=safe_id(source.name)+"-"+sha[:12],filter=safe_member)
    size=dest.stat().st_size
    if size>cap:
        dest.unlink(missing_ok=True)
        raise AcquisitionError("git worktree archive exceeded cap")
    digest=hashlib.sha256(dest.read_bytes()).hexdigest()
    return size,digest

def download_git_worktree(url,sha,dest,cap,required_paths=None):
    with tempfile.TemporaryDirectory(prefix="ekta-git-") as tmp:
        worktree=Path(tmp)/"source"
        def git(args):
            try:
                return subprocess.run(["git","-C",str(worktree),*args],check=True,capture_output=True,text=True,timeout=900)
            except subprocess.CalledProcessError as e:
                detail=(e.stderr or e.stdout or "git command failed")[-1200:]
                raise AcquisitionError("git clone/checkout failed: "+detail) from e
            except subprocess.TimeoutExpired as e:
                raise AcquisitionError("git clone/checkout timed out") from e
        try:
            subprocess.run(["git","clone","--depth","1","--filter=blob:none","--no-checkout",url,str(worktree)],check=True,capture_output=True,text=True,timeout=900)
        except subprocess.CalledProcessError as e:
            detail=(e.stderr or e.stdout or "git clone failed")[-1200:]
            raise AcquisitionError("git clone failed: "+detail) from e
        head=git(["rev-parse","HEAD"]).stdout.strip()
        if head!=sha:
            git(["fetch","--depth","1","origin",sha])
        git(["checkout","--detach",sha])
        if (worktree/".gitmodules").exists():
            git(["submodule","update","--init","--recursive","--depth","1"])
        actual=git(["rev-parse","HEAD"]).stdout.strip()
        if actual!=sha: raise AcquisitionError("git worktree commit mismatch")
        return archive_worktree(worktree,dest,sha,cap,required_paths)

def validate_archive(path,required_paths=None):
    required_paths=required_paths or []
    try:
        with tarfile.open(path,"r:gz") as archive:
            members=archive.getmembers()
            if any(m.name.startswith("/") or ".." in Path(m.name).parts for m in members): raise AcquisitionError("source archive contains unsafe path")
            names=[m.name.replace("\\\\","/") for m in members]
            files=[m for m in members if m.isfile()]
            if not files: raise AcquisitionError("source archive contains no files")
            for rel in required_paths:
                if not any(name.endswith("/"+rel) or name==rel for name in names):
                    raise AcquisitionError("source archive missing required path: "+rel)
    except (tarfile.TarError,OSError) as e:
        raise AcquisitionError("source archive is not a valid gzip tarball: "+str(e)) from e

def get_json(url,token): return json.loads(get_bytes(url,token,8*1024*1024,45).decode("utf-8"))
def load_registry(path):
 d=json.loads(path.read_text(encoding="utf-8")); a=d.get("repositories")
 if not isinstance(a,list): raise AcquisitionError("repositories array missing")
 ids=[x.get("id") for x in a]; names=[x.get("repo") for x in a]
 if len(ids)!=len(set(ids)) or len(names)!=len(set(names)): raise AcquisitionError("duplicate IDs/repositories")
 for x in a:
  if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+",x.get("repo","")): raise AcquisitionError("invalid repo identifier")
 return d
def select(d,profile):
 if profile=="all": a=d["repositories"]
 else:
  ids=set(d["profiles"].get(profile,[]))
  if not ids: raise AcquisitionError("unknown/empty profile")
  a=[x for x in d["repositories"] if x["id"] in ids]
 return sorted(a,key=lambda x:(x.get("tier","P9"),x["repo"]))
def select_batch(data,profile,start_index,max_repos):
 if start_index<0 or not 1<=max_repos<=20: raise AcquisitionError("invalid batch offset or size")
 ordered=select(data,profile)
 return ordered[start_index:start_index+max_repos]
def acquire(x,out,token,cap,dry):
 repo=x["repo"]; meta=get_json(API+"/repos/"+repo,token); lic=meta.get("license") or {}
 r={"id":x["id"],"repo":repo,"html_url":meta.get("html_url"),"license_spdx":lic.get("spdx_id") or "NOASSERTION","license_name":lic.get("name"),"license_review":"REQUIRED","default_branch":meta.get("default_branch"),"github_size_kb":meta.get("size"),"pushed_at":meta.get("pushed_at"),"profiles":x.get("profiles",[]),"tier":x.get("tier"),"acquired_at":now()}
 if meta.get("archived"): r["status"]="SKIPPED_ARCHIVED"; return r
 if int(meta.get("size") or 0)>cap*1024: r["status"]="SKIPPED_REPOSITORY_SIZE"; return r
 b=meta.get("default_branch")
 sha=x.get("commit")
 if sha is not None and not re.fullmatch(r"[0-9a-f]{40,64}",sha): raise AcquisitionError("invalid pinned commit SHA")
 if not sha:
  if not b: r["status"]="FAILED_NO_DEFAULT_BRANCH"; return r
  sha=get_json(API+"/repos/"+repo+"/commits/"+urllib.parse.quote(b,safe=""),token).get("sha")
 if not sha or not re.fullmatch(r"[0-9a-f]{40,64}",sha): raise AcquisitionError("could not resolve commit SHA")
 r["commit"]=sha
 if dry: r["status"]="DRY_RUN_METADATA_RESOLVED"; return r
 name=safe_id(x["id"])+"-"+sha[:12]+".tar.gz"
 dest=out/"repositories"/name
 if x.get("acquisition_mode")=="GIT_WORKTREE":
  size,digest=download_git_worktree("https://github.com/"+repo+".git",sha,dest,cap*1024*1024,x.get("required_paths",[]))
 else:
  size,digest=download_to_file(API+"/repos/"+repo+"/tarball/"+sha,dest,cap*1024*1024,180)
  validate_archive(dest,x.get("required_paths",[]))
 r.update(status="DOWNLOADED",archive=str(dest.relative_to(out)),bytes=size,sha256=digest,acquisition_mode=x.get("acquisition_mode","GITHUB_TARBALL"))
 return r
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument("--registry",type=Path,default=Path("SOURCE/compute-atlas/repository-set.json"))
 p.add_argument("--profile",choices=["core","creative","engineering","ai","simulation","hardware","large","special","license-review","all"],default="core")
 p.add_argument("--output",type=Path,default=Path.home()/".cache/ekta/source-acquisitions")
 p.add_argument("--max-repos",type=int,default=10);p.add_argument("--start-index",type=int,default=0,help="Zero-based offset into the sorted profile list");p.add_argument("--max-total-mb",type=int,default=2048);p.add_argument("--max-repo-mb",type=int,default=500);p.add_argument("--dry-run",action="store_true");a=p.parse_args()
 if not 1<=a.max_repos<=20:p.error("--max-repos must be 1..20")
 if not 0<=a.start_index<=1000:p.error("--start-index must be 0..1000")
 if not 1<=a.max_total_mb<=8192 or not 1<=a.max_repo_mb<=8192:p.error("invalid size budget")
 try:
  d=load_registry(a.registry);ordered=select(d,a.profile);chosen=select_batch(d,a.profile,a.start_index,a.max_repos);out=a.output.resolve();out.mkdir(parents=True,exist_ok=True)
  token=os.getenv("GITHUB_TOKEN") or os.getenv("GH_TOKEN");results=[];total=0
  for x in chosen:
   try:
    remaining_mb=(a.max_total_mb*1024*1024-total)//(1024*1024)
    if remaining_mb < 1:
     results.append({"id":x["id"],"repo":x["repo"],"status":"SKIPPED_TOTAL_BUDGET"});continue
    effective_cap=min(a.max_repo_mb,remaining_mb)
    r=acquire(x,out,token,effective_cap,a.dry_run);n=int(r.get("bytes",0));total+=n
    results.append(r);print(r["status"]+": "+x["repo"],flush=True)
   except AcquisitionError as e:
    results.append({"id":x["id"],"repo":x["repo"],"status":"FAILED","error":str(e)});print("FAILED "+x["repo"]+": "+str(e),file=sys.stderr)
  manifest={"schema_version":"1.0.0","generated_at":now(),"profile":a.profile,"dry_run":a.dry_run,"limits":{"max_repos":a.max_repos,"start_index":a.start_index,"selected_count":len(chosen),"profile_count":len(ordered),"max_total_mb":a.max_total_mb,"max_repo_mb":a.max_repo_mb,"parallel_downloads":1},"downloaded_bytes":total,"results":results}
  (out/"manifest.json").write_text(json.dumps(manifest,indent=2)+"\n",encoding="utf-8")
  (out/"LICENSE-REVIEW.md").write_text("# License review queue\n\nUpstream API metadata only; not legal approval.\n\n"+"\n".join("- "+x["status"]+" — "+x["repo"]+" — SPDX "+x.get("license_spdx","UNKNOWN")+"; review required." for x in results)+"\n",encoding="utf-8")
  print("Manifest: "+str(out/"manifest.json")+"; bytes="+str(total))
  return 0 if any(x["status"] in ("DOWNLOADED","DRY_RUN_METADATA_RESOLVED") for x in results) else 2
 except (AcquisitionError,OSError,json.JSONDecodeError) as e: print("ERROR: "+str(e),file=sys.stderr);return 2
if __name__=="__main__":raise SystemExit(main())
