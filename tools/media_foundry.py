#!/usr/bin/env python3
"""EKTA Media Foundry: offline-first project intake, validation and FFmpeg render MVP."""
from __future__ import annotations
import argparse, hashlib, json, mimetypes, shutil, subprocess, sys, tempfile
from datetime import datetime, timezone
from pathlib import Path
KINDS={"image":{".png",".jpg",".jpeg",".webp",".bmp",".tif",".tiff"},"video":{".mp4",".mov",".mkv",".webm",".avi",".m4v"},"audio":{".wav",".mp3",".flac",".ogg",".m4a",".aac"},"document":set(),"model3d":{".blend",".glb",".gltf",".obj",".fbx",".stl"}}
def sha256(p):
 h=hashlib.sha256()
 with p.open("rb") as f:
  for b in iter(lambda:f.read(1048576),b""): h.update(b)
 return h.hexdigest()
def load(root):
 p=root/"project.json"
 if not p.is_file(): raise ValueError(f"Not an EKTA Media Foundry project: {p}")
 return json.loads(p.read_text(encoding="utf-8"))
def save(root,d): (root/"project.json").write_text(json.dumps(d,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
def safe_file(root,rel):
 base=root.resolve(); p=(root/rel).resolve()
 if not p.is_relative_to(base): raise ValueError(f"Asset path escapes project root: {rel}")
 if not p.is_file(): raise ValueError(f"Asset does not exist: {rel}")
 return p
def init(root,name):
 if (root/"project.json").exists(): raise ValueError(f"Refusing to overwrite existing project: {root}")
 root.mkdir(parents=True,exist_ok=True)
 for d in ("assets/incoming","assets/derived","renders","proxies","cache","evidence"): (root/d).mkdir(parents=True,exist_ok=True)
 save(root,{"schema_version":"1.0","project_id":"media-"+hashlib.sha256((name+str(root.resolve())).encode()).hexdigest()[:12],"name":name,"created_at":datetime.now(timezone.utc).isoformat(),"frame_rate":{"numerator":24,"denominator":1},"canvas":{"width":1920,"height":1080},"assets":[],"timeline":{"video_clips":[]},"rights":{"status":"UNREVIEWED","notes":"Review source rights, consent and licenses before publication."}})
def ingest(root,src,kind,label=None):
 d=load(root)
 if kind not in KINDS or not src.is_file(): raise ValueError("Unsupported kind or missing source file")
 if KINDS[kind] and src.suffix.lower() not in KINDS[kind]: raise ValueError(f"Unsupported {kind} extension: {src.suffix}")
 digest=sha256(src); folder=root/"assets/incoming"; folder.mkdir(parents=True,exist_ok=True); dst=folder/(digest[:16]+src.suffix.lower())
 if dst.exists() and sha256(dst)!=digest: raise ValueError("Content-address collision")
 if not dst.exists(): shutil.copy2(src,dst)
 item={"asset_id":"asset-"+digest[:16],"kind":kind,"label":label or src.stem,"path":dst.relative_to(root).as_posix(),"original_name":src.name,"sha256":digest,"size_bytes":dst.stat().st_size,"media_type":mimetypes.guess_type(src.name)[0] or "application/octet-stream","ingested_at":datetime.now(timezone.utc).isoformat(),"rights_status":"UNREVIEWED"}
 if item["asset_id"] not in {a["asset_id"] for a in d["assets"]}: d["assets"].append(item); save(root,d)
 return item
def validate(root,d):
 errors=[]; assets=d.get("assets",[])
 if d.get("schema_version")!="1.0": errors.append("Unsupported schema_version")
 if not isinstance(d.get("project_id"),str) or not d["project_id"]: errors.append("project_id is required")
 if not isinstance(assets,list): errors.append("assets must be an array"); assets=[]
 ids=set()
 for i,a in enumerate(assets):
  if not isinstance(a,dict): errors.append(f"assets[{i}] must be an object"); continue
  aid=a.get("asset_id")
  if not aid or aid in ids: errors.append(f"assets[{i}] has missing/duplicate asset_id")
  ids.add(aid)
  if a.get("kind") not in KINDS: errors.append(f"assets[{i}] has unsupported kind"); continue
  try:
   p=safe_file(root,a.get("path",""))
   if KINDS[a["kind"]] and p.suffix.lower() not in KINDS[a["kind"]]: errors.append(f"assets[{i}] extension/kind mismatch")
   if a.get("sha256") and sha256(p)!=a["sha256"]: errors.append(f"assets[{i}] SHA-256 mismatch")
  except (ValueError,OSError) as e: errors.append(f"assets[{i}]: {e}")
 clips=d.get("timeline",{}).get("video_clips",[])
 if not isinstance(clips,list): errors.append("timeline.video_clips must be an array"); clips=[]
 for i,c in enumerate(clips):
  if not isinstance(c,dict): errors.append(f"clip[{i}] must be an object"); continue
  if c.get("asset_id") not in ids: errors.append(f"clip[{i}] references unknown asset_id")
  if not isinstance(c.get("duration"),(int,float)) or isinstance(c.get("duration"),bool) or c["duration"]<=0: errors.append(f"clip[{i}] duration must be positive")
  if not isinstance(c.get("in_point",0),(int,float)) or c.get("in_point",0)<0: errors.append(f"clip[{i}] in_point must be non-negative")
 return errors
def doctor():
 names=("ffmpeg","ffprobe","blender","kdenlive","audacity","comfyui","ollama","whisper-cli","espeak-ng")
 return {"network_used":False,"checked_at":datetime.now(timezone.utc).isoformat(),"engines":{n:{"executable":shutil.which(n),"available":bool(shutil.which(n)),"status":"DETECTED" if shutil.which(n) else "NOT_INSTALLED"} for n in names}}
def render(root,out,w=None,h=None,fps=None):
 d=load(root); errors=validate(root,d)
 if errors: raise ValueError("Validation failed: "+"; ".join(errors))
 ff=shutil.which("ffmpeg")
 if not ff: raise RuntimeError("FFmpeg missing; no network download attempted.")
 clips=d["timeline"]["video_clips"]
 if not clips: raise ValueError("Timeline has no video_clips")
 w=w or d["canvas"]["width"]; h=h or d["canvas"]["height"]; fps=fps or d["frame_rate"]["numerator"]
 if min(w,h,fps)<=0 or w%2 or h%2: raise ValueError("Width/height must be positive even integers; fps must be positive")
 amap={a["asset_id"]:a for a in d["assets"]}; out=out if out.is_absolute() else root/out; out.parent.mkdir(parents=True,exist_ok=True); out=out.resolve()
 if out.exists(): raise ValueError(f"Refusing to overwrite existing render: {out}")
 with tempfile.TemporaryDirectory(prefix="ekta-media-",dir=str(root/"cache")) as td:
  td=Path(td); parts=[]
  for i,c in enumerate(clips):
   a=amap[c["asset_id"]]; src=safe_file(root,a["path"]); seg=td/f"{i:05d}.mp4"
   cmd=[ff,"-hide_banner","-loglevel","error","-y"]
   if a["kind"]=="image": cmd += ["-loop","1","-framerate",str(fps),"-i",str(src),"-t",str(c["duration"])]
   elif a["kind"]=="video": cmd += ["-ss",str(c.get("in_point",0)),"-i",str(src),"-t",str(c["duration"])]
   else: raise ValueError("v0.1 renderer accepts image/video clips only")
   vf=f"scale={w}:{h}:force_original_aspect_ratio=decrease,pad={w}:{h}:(ow-iw)/2:(oh-ih)/2,setsar=1,fps={fps},format=yuv420p"
   cmd += ["-vf",vf,"-an","-c:v","libx264","-preset","medium","-crf","18","-r",str(fps),"-movflags","+faststart",str(seg)]
   subprocess.run(cmd,check=True,capture_output=True,text=True,timeout=3600); parts.append(seg)
  listing=td/"concat.txt"; listing.write_text("".join(f"file '{p.as_posix()}'\n" for p in parts),encoding="utf-8")
  subprocess.run([ff,"-hide_banner","-loglevel","error","-y","-f","concat","-safe","0","-i",str(listing),"-c","copy","-movflags","+faststart",str(out)],check=True,capture_output=True,text=True,timeout=3600)
 report={"status":"RENDERED","project_id":d["project_id"],"output":str(out),"output_sha256":sha256(out),"clip_count":len(clips),"canvas":{"width":w,"height":h,"fps":fps},"renderer":"FFmpeg","audio":"NOT_INCLUDED_IN_V0.1","generated_at":datetime.now(timezone.utc).isoformat()}
 (root/"evidence").mkdir(exist_ok=True); (root/"evidence"/(out.stem+".render.json")).write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8"); return report
def main():
 p=argparse.ArgumentParser(description=__doc__); s=p.add_subparsers(dest="cmd",required=True)
 a=s.add_parser("init"); a.add_argument("--project",type=Path,required=True); a.add_argument("--name",default="Untitled Media Project")
 a=s.add_parser("ingest"); a.add_argument("--project",type=Path,required=True); a.add_argument("--source",type=Path,required=True); a.add_argument("--kind",choices=sorted(KINDS),required=True); a.add_argument("--label")
 a=s.add_parser("validate"); a.add_argument("--project",type=Path,required=True)
 s.add_parser("doctor")
 a=s.add_parser("render"); a.add_argument("--project",type=Path,required=True); a.add_argument("--output",type=Path,default=Path("renders/master.mp4")); a.add_argument("--width",type=int); a.add_argument("--height",type=int); a.add_argument("--fps",type=int)
 x=p.parse_args()
 try:
  if x.cmd=="init": init(x.project,x.name); print("Project created")
  elif x.cmd=="ingest": print(json.dumps(ingest(x.project,x.source,x.kind,x.label),indent=2,ensure_ascii=False))
  elif x.cmd=="validate":
   e=validate(x.project,load(x.project)); print(json.dumps({"status":"PASS" if not e else "FAIL","errors":e},indent=2)); return 0 if not e else 2
  elif x.cmd=="doctor": print(json.dumps(doctor(),indent=2))
  elif x.cmd=="render": print(json.dumps(render(x.project,x.output,x.width,x.height,x.fps),indent=2))
  return 0
 except (ValueError,OSError,RuntimeError,subprocess.SubprocessError) as e: print(f"media-foundry: {e}",file=sys.stderr); return 2
if __name__=="__main__": raise SystemExit(main())
