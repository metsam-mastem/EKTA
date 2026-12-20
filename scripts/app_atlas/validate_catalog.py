#!/usr/bin/env python3
"""Validate EKTA APP ATLAS JSONL records, schemas, categories and cross-references."""
from __future__ import annotations
import argparse, json, sys
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker

def read_json(path: Path):
    with path.open(encoding="utf-8") as f:
        return json.load(f)

def read_jsonl(path: Path):
    rows=[]
    with path.open(encoding="utf-8") as f:
        for line_no,line in enumerate(f,1):
            if not line.strip():
                continue
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError as exc:
                raise ValueError(f"{path}:{line_no}: {exc}") from exc
    return rows

def validate_rows(rows, schema, label):
    validator=Draft202012Validator(schema, format_checker=FormatChecker())
    errors=[]
    for i,row in enumerate(rows,1):
        for err in validator.iter_errors(row):
            errors.append(f"{label}[{i}]/{'/'.join(map(str,err.absolute_path))}: {err.message}")
    return errors

def unique(rows,key,label):
    seen=set(); errors=[]
    for i,row in enumerate(rows,1):
        value=row.get(key)
        if value in seen:
            errors.append(f"{label}[{i}]: duplicate {key}={value}")
        seen.add(value)
    return errors

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--atlas",type=Path,default=Path("docs/APP_ATLAS"))
    p.add_argument("--schemas",type=Path,default=Path("schemas"))
    a=p.parse_args()
    obs=read_jsonl(a.atlas/"catalog/candidate-observations.jsonl")
    apps=read_jsonl(a.atlas/"catalog/applications.jsonl")
    evidence=read_jsonl(a.atlas/"catalog/evidence.jsonl")
    resources=read_jsonl(a.atlas/"catalog/repository-resources.jsonl")
    slots=read_jsonl(a.atlas/"catalog/icon-slots.jsonl")
    categories=read_json(a.atlas/"catalog/categories.json")
    errors=[]
    datasets=[
        (obs,a.schemas/"app-atlas-observation.schema.json","observations"),
        (apps,a.schemas/"app-atlas-record.schema.json","applications"),
        (evidence,a.schemas/"app-atlas-evidence.schema.json","evidence"),
        (resources,a.schemas/"app-atlas-repository-resource.schema.json","resources"),
        (slots,a.schemas/"app-atlas-icon-slot.schema.json","icon_slots"),
    ]
    for rows,path,label in datasets:
        errors += validate_rows(rows,read_json(path),label)
    errors += unique(obs,"observation_id","observations")
    errors += unique(apps,"id","applications")
    errors += unique(evidence,"evidence_id","evidence")
    errors += unique(resources,"resource_id","resources")
    errors += unique(slots,"slot_id","icon_slots")
    app_ids={x["id"] for x in apps}
    obs_ids={x["observation_id"] for x in obs}
    evidence_ids={x["evidence_id"] for x in evidence}
    category_ids={x["id"] for x in categories}
    for app in apps:
        for oid in app.get("observation_ids",[]):
            if oid not in obs_ids: errors.append(f"{app['id']}: missing observation {oid}")
        for eid in app.get("evidence_ids",[]):
            if eid not in evidence_ids: errors.append(f"{app['id']}: missing evidence {eid}")
        for cid in app.get("categories",[]):
            if cid not in category_ids: errors.append(f"{app['id']}: unknown category {cid}")
    for slot in slots:
        linked=slot.get("matched_observation_id")
        if linked and linked not in obs_ids:
            errors.append(f"{slot['slot_id']}: missing observation {linked}")
    for ev in evidence:
        if ev["application_id"] not in app_ids: errors.append(f"{ev['evidence_id']}: missing application {ev['application_id']}")
    for res in resources:
        if res["application_id"] not in app_ids: errors.append(f"{res['resource_id']}: missing application {res['application_id']}")
        for eid in res.get("evidence_ids",[]):
            if eid not in evidence_ids: errors.append(f"{res['resource_id']}: missing evidence {eid}")
    if errors:
        print("\n".join(errors),file=sys.stderr)
        print(f"FAILED: {len(errors)} validation error(s)")
        return 1
    print(f"PASS: {len(obs)} observations, {len(slots)} icon slots, {len(apps)} application identities, {len(evidence)} evidence records, {len(resources)} repository resources, {len(categories)} categories.")
    return 0
if __name__=="__main__":
    raise SystemExit(main())
