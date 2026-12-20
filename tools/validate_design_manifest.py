#!/usr/bin/env python3
"""Validate EKTA design-resource manifest policies without network access."""
import json, pathlib, sys
p=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else "resources/design/manifest.json")
m=json.loads(p.read_text(encoding="utf-8"))
errors=[]
styles={x["id"] for x in m.get("styles",[])}
topics={x["id"]:x["max_assets"] for x in m.get("topics",[])}
seen=set(); style_counts={k:0 for k in styles}; topic_counts={k:0 for k in topics}
for a in m.get("assets",[]):
    if a["id"] in seen: errors.append(f"duplicate id: {a['id']}")
    seen.add(a["id"])
    if a.get("style") not in styles: errors.append(f"{a['id']}: unknown style {a.get('style')}")
    elif a.get("download_status")!="excluded": style_counts[a["style"]]+=1
    if a.get("topic") not in topics: errors.append(f"{a['id']}: unknown topic {a.get('topic')}")
    elif a.get("download_status")!="excluded": topic_counts[a["topic"]]+=1
    if a.get("download_status")=="queued":
        if a.get("kind")!="source-archive" or not a.get("download_url"): errors.append(f"{a['id']}: queued item lacks source archive URL")
        if a.get("license_verified") is not True: errors.append(f"{a['id']}: queued item license not verified")
for k,v in style_counts.items():
    if v!=m["download_limits"]["assets_per_style"]: errors.append(f"style {k}: expected {m['download_limits']['assets_per_style']}, found {v}")
for k,v in topic_counts.items():
    if v>topics[k]: errors.append(f"topic {k}: cap {topics[k]}, found {v}")
if errors:
    print("\n".join("ERROR: "+e for e in errors)); sys.exit(1)
print(json.dumps({"status":"PASS","assets":len(m["assets"]),"styles":style_counts,"topics":topic_counts,
 "queued_archives":sum(a.get("download_status")=="queued" for a in m["assets"])},indent=2))
