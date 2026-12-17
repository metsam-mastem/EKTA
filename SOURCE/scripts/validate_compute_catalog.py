#!/usr/bin/env python3
import json,re
from pathlib import Path
root=Path(__file__).resolve().parents[2]
cat=json.loads((root/"SOURCE/registry/catalog.json").read_text(encoding="utf-8"));ids=[x["id"] for x in cat["resources"]]
assert len(ids)==len(set(ids)),"duplicate source IDs"
for x in cat["resources"]: assert re.fullmatch(r"[a-z0-9][a-z0-9._-]{1,79}",x["id"]) and x["upstream_url"].startswith("https://")
reg=json.loads((root/"SOURCE/compute-atlas/repository-set.json").read_text(encoding="utf-8"));names=[x["repo"] for x in reg["repositories"]]
assert len(names)==len(set(names)),"duplicate repositories";assert all(x["id"] in ids for x in reg["repositories"])
known={x["id"] for x in reg["repositories"]}
for p,values in reg["profiles"].items(): assert set(values)<=known,p
models=json.loads((root/"SOURCE/compute-atlas/model-candidates.json").read_text(encoding="utf-8"));mids=[x["id"] for x in models["candidates"]];assert len(mids)==len(set(mids))
print(f"PASS: {len(ids)} SOURCE records; {len(names)} GitHub repositories; {len(mids)} model candidates")
