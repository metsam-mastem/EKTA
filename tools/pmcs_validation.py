from collections import Counter
import jsonschema
DIMS={"IDENTITY","BASELINE","SCOPE","OWNERSHIP","DEPENDENCIES","DELIVERY","QUALITY","RISK","GOVERNANCE","CONFIGURATION"}
def validate_projects(records,schema):
 errors=[]; records=list(records); v=jsonschema.Draft202012Validator(schema,format_checker=jsonschema.FormatChecker()); ids=[]; byid={}
 for i,r in enumerate(records):
  if not isinstance(r,dict): errors.append(f"project[{i}]: expected an object"); continue
  for e in v.iter_errors(r): errors.append(f"project[{i}] {'.'.join(map(str,e.path)) or 'project'}: {e.message}")
  if isinstance(r.get("project_id"),str): ids.append(r["project_id"]); byid[r["project_id"]]=r
 for x,n in Counter(ids).items():
  if n>1: errors.append(f"duplicate project ID: {x} ({n} records)")
 for pid,r in byid.items():
  ps=r.get("work_packages",[])
  if not isinstance(ps,list): errors.append(f"{pid}: work_packages must be a list"); ps=[]
  pids=[p["id"] for p in ps if isinstance(p,dict) and isinstance(p.get("id"),str)]
  for x,n in Counter(pids).items():
   if n>1: errors.append(f"{pid}: duplicate work package ID: {x} ({n} records)")
  for p in ps:
   if isinstance(p,dict) and isinstance(p.get("dependencies",[]),list):
    for dep in p.get("dependencies",[]):
     if isinstance(dep,str) and dep not in pids: errors.append(f"{pid}: work package {p.get('id')} references unknown dependency {dep}")
  errors.extend(_cycles(pid,ps))
  gs=r.get("acceptance_gates",[])
  if isinstance(gs,list):
   dims=[g.get("dimension") for g in gs if isinstance(g,dict)]
   for d,n in Counter(dims).items():
    if n>1: errors.append(f"{pid}: duplicate gate dimension: {d}")
   for d in sorted(DIMS-set(dims)): errors.append(f"{pid}: missing required gate dimension: {d}")
   for g in gs:
    if not isinstance(g,dict):continue
    if g.get("status")=="NOT APPLICABLE" and (g.get("required",True) or len(str(g.get("rationale","")).strip())<10):errors.append(f"{pid}: NOT APPLICABLE gate {g.get('id')} must be optional and have a rationale")
    for e in g.get("evidence",[]) if isinstance(g.get("evidence",[]),list) else []:
     if isinstance(e,dict) and e.get("status")=="PASS" and not(e.get("revision") or e.get("artifact_id")):errors.append(f"{pid}: PASS evidence for gate {g.get('id')} requires revision or artifact_id")
 return errors
def _cycles(pid,ps):
 graph={p["id"]:p.get("dependencies",[]) for p in ps if isinstance(p,dict) and isinstance(p.get("id"),str) and isinstance(p.get("dependencies",[]),list)}
 visiting=set();done=set();cycles=set()
 def visit(n,path):
  if n in visiting:cycles.add(tuple(path[path.index(n):]+[n]));return
  if n in done:return
  visiting.add(n)
  for d in graph.get(n,[]):
   if d in graph:visit(d,path+[d])
  visiting.remove(n);done.add(n)
 for n in sorted(graph):visit(n,[n])
 return [f"{pid}: dependency cycle detected: {' -> '.join(c)}" for c in sorted(cycles)]
def evaluate_gates(record):
 out=[]
 for g in record.get("acceptance_gates",[]):
  if not isinstance(g,dict):continue
  st=g.get("status","NOT RUN");ev=g.get("evidence",[]);ev=[x for x in ev if isinstance(x,dict)] if isinstance(ev,list) else []
  if any(x.get("status")=="FAIL" for x in ev):st="FAIL"
  elif st=="PASS":
   passed=[x for x in ev if x.get("status")=="PASS"]
   if not passed or not any(x.get("revision") or x.get("artifact_id") for x in passed):st="NOT RUN"
  out.append({"gate_id":g.get("id"),"dimension":g.get("dimension"),"required":g.get("required",True),"status":st})
 req=[x for x in out if x["required"]]
 overall="FAIL" if any(x["status"]=="FAIL" for x in req) else "BLOCKED" if any(x["status"]=="BLOCKED" for x in req) else "NOT RUN" if any(x["status"]=="NOT RUN" for x in req) else "PASS"
 return {"project_id":record.get("project_id"),"overall":overall,"gates":out}
