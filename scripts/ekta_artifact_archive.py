#!/usr/bin/env python3
"""Lossless archive planner with exact SHA-256 deduplication and byte auditing."""
import argparse,hashlib,json,os,re,subprocess,zipfile
from collections import defaultdict
from pathlib import Path,PurePosixPath
LIMIT=2_100_000_000
PARTS=10
def _digest_value(item):
    value=item.get("digest") or ""
    return value.removeprefix("sha256:").lower() or None
def plan_artifacts(rows):
    rows=list(rows)
    if not rows:raise ValueError("Artifact inventory is empty")
    ids=[int(x["id"]) for x in rows]
    if len(ids)!=len(set(ids)):raise ValueError("Duplicate artifact IDs in inventory")
    if any(x.get("expired") for x in rows):raise ValueError("Inventory contains expired artifacts")
    groups=defaultdict(list)
    for item in rows:
        digest=_digest_value(item)
        if digest:
            if not re.fullmatch(r"[0-9a-f]{64}",digest):raise ValueError("Invalid SHA-256 digest for artifact "+str(item["id"]))
            groups[digest].append(item)
    canonical=[];duplicates=[]
    for digest,items in groups.items():
        if len({int(x["size_in_bytes"]) for x in items})!=1:raise ValueError("Same artifact digest has inconsistent reported sizes: "+digest)
        ordered=sorted(items,key=lambda x:int(x["id"]));keep=ordered[0];canonical.append(keep)
        for extra in ordered[1:]:
            duplicates.append({"artifact_id":int(extra["id"]),"name":extra.get("name"),"workflow_run_id":extra.get("workflow_run",{}).get("id"),
                "canonical_artifact_id":int(keep["id"]),"sha256":digest,"reported_size":int(extra["size_in_bytes"])})
    canonical.extend(x for x in rows if not _digest_value(x))
    bins=[{"part":i+1,"bytes":0,"artifacts":[]} for i in range(PARTS)]
    for item in sorted(canonical,key=lambda x:int(x["size_in_bytes"]),reverse=True):
        size=int(item["size_in_bytes"])
        if size>LIMIT:raise ValueError("Artifact "+str(item["id"])+" exceeds per-part limit")
        choices=[b for b in bins if b["bytes"]+size<=LIMIT]
        if not choices:raise ValueError("Cannot fit artifact "+str(item["id"])+" into ten parts")
        target=min(choices,key=lambda b:b["bytes"]);target["artifacts"].append(item);target["bytes"]+=size
    if any(not b["artifacts"] for b in bins):raise ValueError("Planner produced an empty part")
    return {"schema_version":"1.1.0","artifact_count":len(rows),"unique_artifact_count":len(canonical),
        "duplicate_artifact_count":len(duplicates),"reported_bytes":sum(int(x["size_in_bytes"]) for x in rows),
        "unique_reported_bytes":sum(int(x["size_in_bytes"]) for x in canonical),"duplicate_reported_bytes":sum(x["reported_size"] for x in duplicates),
        "duplicate_artifacts":duplicates,"part_limit_bytes":LIMIT,"parts":bins}
def sha256(path):
    h=hashlib.sha256()
    with open(path,"rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""):h.update(chunk)
    return h.hexdigest()
def audit_archive_file(path,item):
    path=Path(path);aid=int(item["id"]);expected=_digest_value(item);actual=sha256(path)
    if expected and actual!=expected:raise ValueError(f"Artifact {aid} SHA-256 mismatch")
    if item.get("size_in_bytes") is not None and path.stat().st_size!=int(item["size_in_bytes"]):raise ValueError(f"Artifact {aid} reported size mismatch")
    files=[];seen=set();total=0;empty=0
    with zipfile.ZipFile(path,"r") as archive:
        for info in archive.infolist():
            if info.is_dir():continue
            member=PurePosixPath(info.filename.replace("\\","/"))
            if member.is_absolute() or ".." in member.parts:raise ValueError(f"Artifact {aid} has unsafe member path: {info.filename}")
            if info.filename in seen:raise ValueError(f"Artifact {aid} has duplicate member path: {info.filename}")
            seen.add(info.filename);h=hashlib.sha256();size=0
            with archive.open(info,"r") as stream:
                for chunk in iter(lambda:stream.read(1024*1024),b""):h.update(chunk);size+=len(chunk)
            if size!=info.file_size:raise ValueError(f"Artifact {aid} member size mismatch: {info.filename}")
            if size==0:empty+=1
            total+=size;files.append({"path":info.filename,"bytes":size,"sha256":h.hexdigest(),"crc32":f"{info.CRC:08x}"})
    return {"artifact_id":aid,"name":item.get("name"),"workflow_run_id":item.get("workflow_run",{}).get("id"),
        "archive_bytes":path.stat().st_size,"archive_sha256":actual,"member_count":len(files),"uncompressed_member_bytes":total,"zero_byte_members":empty,"files":files}
def audit_part(plan_path,part_number,output):
    plan=json.loads(Path(plan_path).read_text());part=next((x for x in plan["parts"] if x["part"]==part_number),None)
    if part is None:raise ValueError("Unknown part number")
    token=os.environ.get("GH_TOKEN");repo=os.environ.get("GITHUB_REPOSITORY")
    if not token or not repo:raise ValueError("GH_TOKEN and GITHUB_REPOSITORY are required")
    results=[];tmpdir=Path(output).parent;tmpdir.mkdir(parents=True,exist_ok=True)
    for item in part["artifacts"]:
        aid=int(item["id"]);tmp=tmpdir/f".audit-artifact-{aid}.zip";url=f"https://api.github.com/repos/{repo}/actions/artifacts/{aid}/zip"
        subprocess.run(["curl","--fail","--location","--retry","20","--retry-all-errors","--retry-delay","60","--silent","--show-error","-H",f"Authorization: Bearer {token}","-H","Accept: application/vnd.github+json",url,"--output",str(tmp)],check=True)
        try:results.append(audit_archive_file(tmp,item))
        finally:
            if tmp.exists():tmp.unlink()
    Path(output).write_text(json.dumps({"schema_version":"1.0.0","part":part_number,"artifact_count":len(results),"artifacts":results},indent=2)+"\n")
    return {"part":part_number,"artifact_count":len(results),"file_count":sum(x["member_count"] for x in results),"archive_bytes":sum(x["archive_bytes"] for x in results)}
def pack_part(plan_path,part_number,output):
    plan=json.loads(Path(plan_path).read_text());part=next((x for x in plan["parts"] if x["part"]==part_number),None)
    if part is None:raise ValueError("Unknown part number")
    token=os.environ.get("GH_TOKEN");repo=os.environ.get("GITHUB_REPOSITORY")
    if not token or not repo:raise ValueError("GH_TOKEN and GITHUB_REPOSITORY are required")
    output=Path(output);manifest=[]
    with zipfile.ZipFile(output,"w",allowZip64=True,compression=zipfile.ZIP_STORED) as outer:
        for item in part["artifacts"]:
            aid=int(item["id"]);name=re.sub(r"[^A-Za-z0-9._-]+","_",item.get("name") or "artifact")
            rel=f"artifacts/{aid}_{name}.zip";tmp=output.parent/f".artifact-{aid}.zip";url=f"https://api.github.com/repos/{repo}/actions/artifacts/{aid}/zip"
            subprocess.run(["curl","--fail","--location","--retry","20","--retry-all-errors","--retry-delay","60","--silent","--show-error","-H",f"Authorization: Bearer {token}","-H","Accept","application/vnd.github+json",url,"--output",str(tmp)],check=True)
            if not zipfile.is_zipfile(tmp):raise ValueError(f"Artifact {aid} is not a valid ZIP")
            actual_hash=sha256(tmp);expected=_digest_value(item)
            if expected and actual_hash!=expected:raise ValueError(f"Artifact {aid} SHA-256 mismatch")
            with zipfile.ZipFile(tmp) as inner:
                bad=inner.testzip()
                if bad is not None:raise ValueError(f"Artifact {aid} has corrupt ZIP member: {bad}")
            actual=tmp.stat().st_size;info=zipfile.ZipInfo(rel);info.compress_type=zipfile.ZIP_STORED
            with open(tmp,"rb") as src,outer.open(info,"w",force_zip64=True) as dst:
                while True:
                    chunk=src.read(1024*1024)
                    if not chunk:break
                    dst.write(chunk)
            manifest.append({"artifact_id":aid,"name":item.get("name"),"workflow_run_id":item.get("workflow_run",{}).get("id"),
                "reported_size":int(item["size_in_bytes"]),"actual_download_size":actual,"sha256":actual_hash,"relative_path":rel,"expired":False})
            tmp.unlink()
        pm={"schema_version":"1.1.0","part":part_number,"artifact_count":len(manifest),"artifacts":manifest}
        if part_number==1:pm.update({"exact_duplicate_artifacts":plan.get("duplicate_artifacts",[]),"inventory_artifact_count":plan["artifact_count"],"unique_artifact_count":plan["unique_artifact_count"]})
        outer.writestr("part-manifest.json",json.dumps(pm,indent=2)+"\n")
    if output.stat().st_size>=2*1024**3:raise ValueError("Final part exceeds GitHub's 2 GiB asset limit")
    return {"part":part_number,"bytes":output.stat().st_size,"sha256":sha256(output),"artifact_count":len(manifest)}
def main():
    p=argparse.ArgumentParser();p.add_argument("mode",choices=["plan","pack","audit"]);p.add_argument("--inventory");p.add_argument("--plan");p.add_argument("--part",type=int);p.add_argument("--output")
    a=p.parse_args()
    if a.mode=="plan":
        rows=[json.loads(x) for x in Path(a.inventory).read_text().splitlines() if x.strip()];r=plan_artifacts(rows);Path(a.output).write_text(json.dumps(r,indent=2)+"\n")
        print(json.dumps({k:r[k] for k in ("artifact_count","unique_artifact_count","duplicate_artifact_count","reported_bytes","unique_reported_bytes","duplicate_reported_bytes")}))
    elif a.mode=="pack":print(json.dumps(pack_part(a.plan,a.part,a.output)))
    else:print(json.dumps(audit_part(a.plan,a.part,a.output)))
if __name__=="__main__":main()
