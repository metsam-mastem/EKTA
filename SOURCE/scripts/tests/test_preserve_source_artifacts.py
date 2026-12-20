import hashlib,json,tempfile,unittest
from pathlib import Path
from preserve_source_artifacts import PreservationError,verify_artifacts

class PreservationTests(unittest.TestCase):
 def test_valid_manifest_and_archive(self):
  with tempfile.TemporaryDirectory() as td:
   root=Path(td);folder=root/"batch"/"SOURCE_ACQUISITION";(folder/"repositories").mkdir(parents=True)
   payload=b"archive";(folder/"repositories"/"a.tar.gz").write_bytes(payload)
   data={"results":[{"id":"a","repo":"o/a","commit":"a"*40,"status":"DOWNLOADED","archive":"repositories/a.tar.gz","sha256":hashlib.sha256(payload).hexdigest()}]}
   (folder/"manifest.json").write_text(json.dumps(data))
   result=verify_artifacts(root);self.assertTrue(result["verified"]);self.assertEqual(result["resource_count"],1)
 def test_hash_mismatch_rejected(self):
  with tempfile.TemporaryDirectory() as td:
   root=Path(td);folder=root/"SOURCE_ACQUISITION";(folder/"repositories").mkdir(parents=True)
   (folder/"repositories"/"a.tar.gz").write_bytes(b"bad")
   (folder/"manifest.json").write_text(json.dumps({"results":[{"id":"a","status":"DOWNLOADED","archive":"repositories/a.tar.gz","sha256":"0"*64}]}))
   with self.assertRaises(PreservationError):verify_artifacts(root)
 def test_path_traversal_rejected(self):
  with tempfile.TemporaryDirectory() as td:
   root=Path(td);folder=root/"SOURCE_ACQUISITION";folder.mkdir()
   (folder/"manifest.json").write_text(json.dumps({"results":[{"id":"a","status":"DOWNLOADED","archive":"../escape.tar.gz","sha256":"0"*64}]}))
   with self.assertRaises(PreservationError):verify_artifacts(root)
if __name__=="__main__":unittest.main()
