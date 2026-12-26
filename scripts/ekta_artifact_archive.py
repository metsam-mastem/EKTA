#!/usr/bin/env python3
"""Plan and create ten lossless, nested ZIP archives from GitHub Actions artifacts."""
import argparse, hashlib, json, os, re, subprocess, sys, zipfile
from pathlib import Path

LIMIT = 2_100_000_000
PARTS = 10

def plan_artifacts(rows):
    rows = list(rows)
    if not rows:
        raise ValueError("Artifact inventory is empty")
    ids = [int(x["id"]) for x in rows]
    if len(ids) != len(set(ids)):
        raise ValueError("Duplicate artifact IDs in inventory")
    if any(x.get("expired") for x in rows):
        raise ValueError("Inventory contains expired artifacts")
    bins = [{"part": i + 1, "bytes": 0, "artifacts": []} for i in range(PARTS)]
    for item in sorted(rows, key=lambda x: int(x["size_in_bytes"]), reverse=True):
        size = int(item["size_in_bytes"])
        if size > LIMIT:
            raise ValueError(f"Artifact {item['id']} exceeds per-part limit")
        choices = [b for b in bins if b["bytes"] + size <= LIMIT]
        if not choices:
            raise ValueError(f"Cannot fit artifact {item['id']} into ten parts")
        target = min(choices, key=lambda b: b["bytes"])
        target["artifacts"].append(item)
        target["bytes"] += size
    if any(not b["artifacts"] for b in bins):
        raise ValueError("Planner produced an empty part")
    return {"schema_version":"1.0.0","artifact_count":len(rows),
            "reported_bytes":sum(int(x["size_in_bytes"]) for x in rows),
            "part_limit_bytes":LIMIT,"parts":bins}

def sha256(path):
    h=hashlib.sha256()
    with open(path,"rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""): h.update(chunk)
    return h.hexdigest()

def pack_part(plan_path, part_number, output):
    plan=json.loads(Path(plan_path).read_text())
    part=next((x for x in plan["parts"] if x["part"]==part_number),None)
    if part is None: raise ValueError("Unknown part number")
    token=os.environ.get("GH_TOKEN")
    repo=os.environ.get("GITHUB_REPOSITORY")
    if not token or not repo: raise ValueError("GH_TOKEN and GITHUB_REPOSITORY are required")
    output=Path(output)
    manifest=[]
    with zipfile.ZipFile(output,"w",allowZip64=True,compression=zipfile.ZIP_STORED) as outer:
        for item in part["artifacts"]:
            aid=int(item["id"])
            name=re.sub(r"[^A-Za-z0-9._-]+","_",item.get("name") or "artifact")
            rel=f"artifacts/{aid}_{name}.zip"
            tmp=output.parent/f".artifact-{aid}.zip"
            url=f"https://api.github.com/repos/{repo}/actions/artifacts/{aid}/zip"
            subprocess.run(["curl","--fail","--location","--silent","--show-error",
                "-H",f"Authorization: Bearer {token}",
                "-H","Accept: application/vnd.github+json",url,"--output",str(tmp)],check=True)
            if not zipfile.is_zipfile(tmp): raise ValueError(f"Artifact {aid} is not a valid ZIP")
            actual=tmp.stat().st_size
            digest=sha256(tmp)
            info=zipfile.ZipInfo(rel)
            info.compress_type=zipfile.ZIP_STORED
            with open(tmp,"rb") as src, outer.open(info,"w",force_zip64=True) as dst:
                while True:
                    chunk=src.read(1024*1024)
                    if not chunk: break
                    dst.write(chunk)
            manifest.append({"artifact_id":aid,"name":item.get("name"),
                "workflow_run_id":item.get("workflow_run",{}).get("id"),
                "reported_size":int(item["size_in_bytes"]),"actual_download_size":actual,
                "sha256":digest,"relative_path":rel,"expired":False})
            tmp.unlink()
        outer.writestr("part-manifest.json",json.dumps({"part":part_number,
            "artifact_count":len(manifest),"artifacts":manifest},indent=2)+"\n")
    if output.stat().st_size >= 2*1024**3:
        raise ValueError("Final part exceeds GitHub's 2 GiB per-asset limit")
    return {"part":part_number,"bytes":output.stat().st_size,"sha256":sha256(output),
            "artifact_count":len(manifest)}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("mode",choices=["plan","pack"])
    p.add_argument("--inventory")
    p.add_argument("--plan")
    p.add_argument("--part",type=int)
    p.add_argument("--output")
    a=p.parse_args()
    if a.mode=="plan":
        rows=[json.loads(line) for line in Path(a.inventory).read_text().splitlines() if line.strip()]
        result=plan_artifacts(rows)
        Path(a.output).write_text(json.dumps(result,indent=2)+"\n")
        print(json.dumps({"artifact_count":result["artifact_count"],"reported_bytes":result["reported_bytes"],
            "parts":[{"part":x["part"],"count":len(x["artifacts"]),"reported_bytes":x["bytes"]} for x in result["parts"]]}))
    else:
        print(json.dumps(pack_part(a.plan,a.part,a.output)))

if __name__=="__main__": main()
