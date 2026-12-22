import json
from pathlib import Path
import yaml
from pmcs_validation import evaluate_gates,validate_projects
ROOT=Path(__file__).resolve().parents[1]
def main():
 s=json.loads((ROOT/"schemas/pmcs-project.schema.json").read_text());d=ROOT/"upds/pmcs/projects";paths=sorted(d.glob("*.yml"))+sorted(d.glob("*.yaml"));records=[]
 for p in paths:
  try:r=yaml.safe_load(p.read_text())
  except yaml.YAMLError as e:print(f"FAIL: {p}: {e}");return 1
  if not isinstance(r,dict):print(f"FAIL: {p}: expected mapping");return 1
  records.append(r)
 if not records:print("FAIL: no PMCS records");return 1
 errors=validate_projects(records,s)
 if errors:
  [print("FAIL:",e) for e in errors];return 1
 for r in records:
  x=evaluate_gates(r);print(x["overall"],x["project_id"])
  for g in x["gates"]:print(" ",g["status"],g["gate_id"],g["dimension"])
 print(f"PASS: validated {len(records)} PMCS record(s)");return 0
if __name__=="__main__":raise SystemExit(main())
