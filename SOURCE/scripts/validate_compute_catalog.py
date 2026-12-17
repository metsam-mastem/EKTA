#!/usr/bin/env python3
"""Validate SOURCE catalog, repository allowlist and model candidate contracts."""
import json,re
from pathlib import Path
root=Path(__file__).resolve().parents[2]
cat=json.loads((root/"SOURCE/registry/catalog.json").read_text(encoding="utf-8"))
ids=[x.get("id") for x in cat.get("resources",[])]
assert len(ids)==len(set(ids)),"duplicate source IDs"
required={"id","name","category","upstream_url","license","acquisition_mode","offline_state","review_state"}
allowed={"id","name","category","upstream_url","version","commit","license","acquisition_mode","offline_state","review_state","artifact_refs","checksum","platforms","last_reviewed"}
modes={"METADATA_ONLY","GIT_REFERENCE","SOURCE_VENDOR","RELEASE_ARTIFACT","LOCAL_CACHE","ADAPTER"}
offline={"METADATA_ONLY","SOURCE_AVAILABLE","RUNTIME_AVAILABLE","MODEL_OR_DATA_AVAILABLE","OFFLINE_TESTED"}
states={"DISCOVERED","METADATA_RECORDED","LICENSE_REVIEWED","VERSION_PINNED","ACQUIRED","HASH_VERIFIED","SECURITY_REVIEWED","TESTED","ADAPTER_APPROVED","INTEGRATED","REJECTED"}
for x in cat["resources"]:
 assert required<=set(x),f"missing required fields: {x.get('id')}"
 assert set(x)<=allowed,f"unknown fields: {x.get('id')}"
 assert re.fullmatch(r"[a-z0-9][a-z0-9._-]{1,79}",x["id"]),x["id"]
 assert x["name"] and x["category"] and x["upstream_url"].startswith("https://")
 assert isinstance(x["license"],dict) and {"code","model","data","documentation"}<=set(x["license"])
 assert x["acquisition_mode"] in modes and x["offline_state"] in offline and x["review_state"] in states
 assert isinstance(x.get("artifact_refs",[]),list) and isinstance(x.get("platforms",[]),list)
 if x.get("checksum") is not None: assert re.fullmatch(r"[a-fA-F0-9]{64}",x["checksum"])
reg=json.loads((root/"SOURCE/compute-atlas/repository-set.json").read_text(encoding="utf-8"))
names=[x["repo"] for x in reg["repositories"]]
assert len(names)==len(set(names)),"duplicate repositories"
catalog_ids=set(ids);repo_ids={x["id"] for x in reg["repositories"]}
assert repo_ids<=catalog_ids,"repository entry missing SOURCE catalog resource"
for x in reg["repositories"]:
 assert re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+",x["repo"]),x["repo"]
for profile,values in reg["profiles"].items():
 assert set(values)<=repo_ids,profile
 if profile!="all":
  for source_id in values: assert profile in next(x for x in reg["repositories"] if x["id"]==source_id)["profiles"],(profile,source_id)
for source in reg["repositories"]:
 for profile in source["profiles"]: assert source["id"] in reg["profiles"].get(profile,[]),(source["id"],profile)
models=json.loads((root/"SOURCE/compute-atlas/model-candidates.json").read_text(encoding="utf-8"))
mids=[x["id"] for x in models["candidates"]]
assert len(mids)==len(set(mids)),"duplicate model IDs"
assert all("/" in x["repo_id"] for x in models["candidates"])
curated=json.loads((root/"SOURCE/compute-atlas/curated-repository-set.json").read_text(encoding="utf-8"))
curated_names=[x["repo"] for x in curated["repositories"]]
curated_ids={x["id"] for x in curated["repositories"]}
assert len(curated_names)==len(set(curated_names)),"duplicate curated repositories"
assert curated_ids<=catalog_ids,"curated repository entry missing SOURCE catalog resource"
for profile,values in curated["profiles"].items():
 assert set(values)<=curated_ids,("curated profile",profile)
 for source_id in values:
  assert profile in next(x for x in curated["repositories"] if x["id"]==source_id)["profiles"],(profile,source_id)
for source in curated["repositories"]:
 for profile in source["profiles"]:
  assert source["id"] in curated["profiles"].get(profile,[]),(source["id"],profile)
assert all(x.get("review")=="AUDITED_KEEP" for x in curated["repositories"])\nfor x in curated["repositories"]:\n assert re.fullmatch(r"[0-9a-f]{40,64}",x.get("commit","")),("missing/invalid pinned commit",x["id"])
print(f"PASS: {len(ids)} SOURCE records; {len(names)} discovery repositories; {len(mids)} model candidates; {len(curated_names)} curated repositories")
