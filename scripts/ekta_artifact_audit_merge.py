#!/usr/bin/env python3
"""Merge per-part byte-level artifact audit manifests into one report."""
import argparse,json
from collections import defaultdict
from pathlib import Path
def merge(plan_path,part_paths,output):
    plan=json.loads(Path(plan_path).read_text());artifacts=[]
    for p in part_paths:artifacts.extend(json.loads(Path(p).read_text()).get("artifacts",[]))
    if len(artifacts)!=plan["unique_artifact_count"]:raise ValueError(f"Expected {plan['unique_artifact_count']} unique artifact audits, got {len(artifacts)}")
    ids=[x["artifact_id"] for x in artifacts]
    if len(ids)!=len(set(ids)):raise ValueError("Duplicate artifact audit records")
    expected={int(a["id"]) for part in plan["parts"] for a in part["artifacts"]}
    if set(ids)!=expected:raise ValueError("Audited artifact IDs do not match the planned canonical inventory")
    hashes=defaultdict(list);empty=[];file_count=member_bytes=0
    for a in artifacts:
        for f in a["files"]:
            file_count+=1;member_bytes+=f["bytes"]
            if f["bytes"]==0:empty.append({"artifact_id":a["artifact_id"],"artifact_name":a["name"],"path":f["path"]})
            else:hashes[f["sha256"]].append({"artifact_id":a["artifact_id"],"artifact_name":a["name"],"path":f["path"],"bytes":f["bytes"]})
    duplicates=[];duplicate_bytes=0
    for digest,items in hashes.items():
        if len(items)>1:
            duplicates.append({"sha256":digest,"bytes":items[0]["bytes"],"occurrences":len(items),"files":items});duplicate_bytes+=sum(x["bytes"] for x in items[1:])
    report={"schema_version":"1.0.0","verified":True,"inventory_artifact_count":plan["artifact_count"],"unique_artifact_count":plan["unique_artifact_count"],
        "exact_duplicate_artifact_count":plan["duplicate_artifact_count"],"original_reported_bytes":plan["reported_bytes"],"retained_reported_bytes":plan["unique_reported_bytes"],
        "exact_duplicate_artifact_bytes_omitted":plan["duplicate_reported_bytes"],"exact_duplicate_artifacts":plan["duplicate_artifacts"],
        "audited_artifact_count":len(artifacts),"file_count":file_count,"uncompressed_member_bytes":member_bytes,
        "duplicate_file_content_groups":len(duplicates),"duplicate_file_occurrences_excess":sum(x["occurrences"]-1 for x in duplicates),
        "duplicate_file_bytes_excess_estimate":duplicate_bytes,"zero_byte_file_count":len(empty),"zero_byte_files":empty,
        "duplicate_file_content":duplicates,"deletion_policy":"Only byte-identical whole artifact ZIPs are omitted from the aggregate package. Files inside retained artifacts are not removed because their path/context may be required."}
    Path(output).write_text(json.dumps(report,indent=2)+"\n")
    return {k:v for k,v in report.items() if k not in ("exact_duplicate_artifacts","duplicate_file_content","zero_byte_files")}
def main():
    p=argparse.ArgumentParser();p.add_argument("--plan",required=True);p.add_argument("--parts",nargs="+",required=True);p.add_argument("--output",required=True)
    a=p.parse_args();print(json.dumps(merge(a.plan,a.parts,a.output),indent=2))
if __name__=="__main__":main()
