import json,sys,unittest
from pathlib import Path
import yaml
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
from pmcs_validation import evaluate_gates,validate_projects
ROOT=Path(__file__).resolve().parents[1]
D=["IDENTITY","BASELINE","SCOPE","OWNERSHIP","DEPENDENCIES","DELIVERY","QUALITY","RISK","GOVERNANCE","CONFIGURATION"]
class T(unittest.TestCase):
 @classmethod
 def setUpClass(c):c.s=json.loads((ROOT/"schemas/pmcs-project.schema.json").read_text())
 def rec(self):
  gs=[{"id":"G-"+d,"dimension":d,"required":True,"status":"PASS","evidence":[] if d=="QUALITY" else [{"ref":"test:"+d,"type":"TEST_REPORT","status":"PASS","revision":"abc123"}]} for d in D]
  return {"schema_version":"0.1.0","project_id":"EKTA-PRJ-TEST-001","title":"Test project control","lifecycle_state":"PROPOSED","priority":"P1","owner":"owner","approval_authority":"owner","objective":"Validate deterministic project control behavior.","scope":{"included":["test"],"excluded":[]},"baseline":{"revision":None,"status":"NOT_BASELINED","approval_evidence":None},"work_packages":[{"id":"WP-001","title":"First work","status":"READY","dependencies":[],"acceptance_criteria":["works"]},{"id":"WP-002","title":"Second work","status":"READY","dependencies":["WP-001"],"acceptance_criteria":["works"]}],"milestones":[{"id":"MS-001","title":"Milestone","due_date":"2027-01-15","status":"PLANNED"}],"acceptance_gates":gs}
 def test_schema_template(self):
  from jsonschema import Draft202012Validator
  Draft202012Validator.check_schema(self.s);r=yaml.safe_load((ROOT/"templates/project-control/project-record.yml").read_text());self.assertEqual(validate_projects([r],self.s),[])
 def test_required_fields(self):self.assertTrue(validate_projects([{"project_id":"X"}],self.s))
 def test_duplicate_project(self):
  r=self.rec();self.assertTrue(any("duplicate project ID" in x for x in validate_projects([r,r],self.s)))
 def test_unknown_dependency(self):
  r=self.rec();r["work_packages"][0]["dependencies"]=["missing"];self.assertTrue(any("unknown dependency" in x for x in validate_projects([r],self.s)))
 def test_cycle(self):
  r=self.rec();r["work_packages"][0]["dependencies"]=["WP-002"];self.assertTrue(any("dependency cycle" in x for x in validate_projects([r],self.s)))
 def test_duplicate_package(self):
  r=self.rec();r["work_packages"][1]["id"]="WP-001";self.assertTrue(any("duplicate work package ID" in x for x in validate_projects([r],self.s)))
 def test_bad_packages(self):
  r=self.rec();r["work_packages"]=None;self.assertTrue(validate_projects([r],self.s))
 def test_missing_gate(self):
  r=self.rec();r["acceptance_gates"].pop();self.assertTrue(any("missing required gate dimension" in x for x in validate_projects([r],self.s)))
 def test_duplicate_gate(self):
  r=self.rec();g=dict(r["acceptance_gates"][0]);g["id"]="G-DUP";r["acceptance_gates"].append(g);self.assertTrue(any("duplicate gate dimension" in x for x in validate_projects([r],self.s)))
 def test_pass_requires_evidence(self):
  r=self.rec();x=evaluate_gates(r);self.assertEqual(x["overall"],"NOT RUN");self.assertEqual(x["gates"][6]["status"],"NOT RUN")
 def test_fail_evidence_dominates_pass(self):
  r=self.rec();r["acceptance_gates"][0]["evidence"].append({"ref":"counter","type":"TEST_REPORT","status":"FAIL","revision":"abc123"});self.assertEqual(evaluate_gates(r)["overall"],"FAIL")
 def test_na_rationale(self):
  r=self.rec();g=r["acceptance_gates"][-1];g.update(required=False,status="NOT APPLICABLE",rationale="Not in project scope.");self.assertEqual(validate_projects([r],self.s),[]);g["required"]=True;self.assertTrue(validate_projects([r],self.s))
 def test_pass_evidence_identity(self):
  r=self.rec();r["acceptance_gates"][0]["evidence"][0].pop("revision");self.assertTrue(any("requires revision or artifact_id" in x for x in validate_projects([r],self.s)))
 def test_optional_not_run(self):
  r=self.rec();r["acceptance_gates"][6]["required"]=False;self.assertEqual(evaluate_gates(r)["overall"],"PASS")

 def test_all_registered_projects_validate(self):
  records_dir=ROOT/"upds"/"pmcs"/"projects"
  records=[yaml.safe_load(p.read_text(encoding="utf-8")) for p in sorted(records_dir.glob("*.yml"))]
  self.assertTrue(records)
  self.assertEqual(validate_projects(records,self.s),[])
if __name__=="__main__":unittest.main()
