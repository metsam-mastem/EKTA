import json
import tempfile
import unittest
from pathlib import Path
from validate_registry import validate_manifest, validate_registry

class RegistryValidationTests(unittest.TestCase):
    def write(self, text):
        tmp=tempfile.NamedTemporaryFile("w",encoding="utf-8",delete=False)
        tmp.write(text); tmp.close(); self.addCleanup(Path(tmp.name).unlink,missing_ok=True)
        return Path(tmp.name)

    def test_valid_registry(self):
        path=self.write('''schema_version: "1.0"
records:
  - id: "ekta.repository.demo"
    name: "Demo"
    repository: "owner/demo"
    kind: "tool"
    lifecycle: "active"
    maturity: "implemented"
    manifest_status: "pending"
''')
        self.assertEqual(validate_registry(path), [])

    def test_duplicate_repository_rejected(self):
        path=self.write('''records:
  - id: "ekta.repository.one"
    name: "One"
    repository: "owner/demo"
    kind: "tool"
    lifecycle: "active"
    maturity: "implemented"
    manifest_status: "pending"
  - id: "ekta.repository.two"
    name: "Two"
    repository: "owner/demo"
    kind: "tool"
    lifecycle: "active"
    maturity: "implemented"
    manifest_status: "pending"
''')
        self.assertTrue(any("duplicate repository" in e for e in validate_registry(path)))


    def test_portfolio_registry_has_25_unique_repositories(self):
        registry = Path(__file__).resolve().parents[3] / "docs/EKTA_GIT_ECOSYSTEM/REGISTRY.yml"
        records = __import__("validate_registry").parse_registry(registry)
        self.assertEqual(len(records), 25)
        self.assertEqual(len({record["repository"] for record in records}), 25)
\n    def test_valid_manifest(self):
        data={"schema_version":"1.0","id":"ekta.demo.tool","name":"Demo Tool","kind":"tool",
              "lifecycle":"proposed","maturity":"concept","ownership":{"team_or_owner":"EKTA"},
              "interfaces":["cli"],"dependencies":[]}
        self.assertEqual(validate_manifest(self.write(json.dumps(data))), [])

    def test_manifest_missing_owner_rejected(self):
        data={"schema_version":"1.0","id":"ekta.demo.tool","name":"Demo Tool","kind":"tool",
              "lifecycle":"proposed","maturity":"concept","ownership":{},
              "interfaces":[],"dependencies":[]}
        self.assertTrue(any("team_or_owner" in e for e in validate_manifest(self.write(json.dumps(data)))))

if __name__=="__main__": unittest.main()
