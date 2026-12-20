#!/usr/bin/env python3
"""Run Office and Design resource pipelines concurrently and report measured sizes."""
import argparse, concurrent.futures, hashlib, json, pathlib, subprocess, sys, zipfile
from datetime import datetime, timezone

def run(name,script,manifest,out,max_mb):
    cmd=[sys.executable,script,"--manifest",manifest,"--output",out]
    if name=="design": cmd.extend(["--max-mb",str(max_mb)])
    p=subprocess.run(cmd,capture_output=True,text=True)
    try: result=json.loads(p.stdout)
    except Exception: result={"stdout":p.stdout[-4000:]}
    return {"layer":name,"exit_code":p.returncode,"result":result,"stderr":p.stderr[-2000:]}

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root",default="build/resource-launch")
    ap.add_argument("--dry-run",action="store_true")
    ap.add_argument("--max-mb",type=int,default=100)
    a=ap.parse_args()
    root=pathlib.Path(a.root); root.mkdir(parents=True,exist_ok=True)
    jobs=[
      ("office","tools/office_resources.py","resources/office/manifest.json",str(root/"office"),a.max_mb),
      ("design","tools/design_resources.py","resources/design/manifest.json",str(root/"design"),a.max_mb)
    ]
    if a.dry_run:
      jobs=[(n,s,m,o) for n,s,m,o in jobs]
      cmds=[[sys.executable,s,"--manifest",m,"--output",o,"--dry-run"] + (["--max-mb",str(a.max_mb)] if name=="design" else []) for name,s,m,o,_ in jobs]
      for (name,*_),cmd in zip(jobs,cmds):
        p=subprocess.run(cmd,capture_output=True,text=True)
        print(f"--- {name} (exit {p.returncode}) ---\n{p.stdout}\n{p.stderr}")
      return 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
      results=list(pool.map(lambda x:run(*x),jobs))
    payload=0
    for r in results:
      d=r["result"]
      payload+=int(d.get("payload_bytes",0))
    bundle=root/"ekta-resource-launch.zip"
    with zipfile.ZipFile(bundle,"w",compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
      for p in sorted(root.rglob("*")):
        if p.is_file() and p!=bundle:
          z.write(p,p.relative_to(root).as_posix())
    report={"created_at":datetime.now(timezone.utc).isoformat(),"layers":results,
      "measured_payload_bytes":payload,"combined_bundle_bytes":bundle.stat().st_size,
      "combined_bundle":str(bundle),"status":"PASS" if all(x["exit_code"]==0 for x in results) else "PARTIAL_FAILURE"}
    (root/"launch-report.json").write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding="utf-8")
    print(json.dumps(report,indent=2,ensure_ascii=False))
    return 0 if report["status"]=="PASS" else 2
if __name__=="__main__": sys.exit(main())
