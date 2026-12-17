import json,tempfile,unittest
from pathlib import Path
from source_fetcher import load_registry,select,safe_id,AcquisitionError
class Tests(unittest.TestCase):
 def test_safe_id(self):self.assertEqual(safe_id("a/b:c"),"a_b_c")
 def test_profile(self):
  d={"repositories":[{"id":"b","repo":"o/b","tier":"P1"},{"id":"a","repo":"o/a","tier":"P0"}],"profiles":{"core":["a"]}}
  self.assertEqual([x["id"] for x in select(d,"core")],["a"])
 def test_duplicate(self):
  with tempfile.TemporaryDirectory() as td:
   p=Path(td)/"r.json";p.write_text(json.dumps({"repositories":[{"id":"a","repo":"o/a"},{"id":"b","repo":"o/a"}]}))
   with self.assertRaises(AcquisitionError):load_registry(p)
if __name__=="__main__":unittest.main()
