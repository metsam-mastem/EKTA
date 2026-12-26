import hashlib,json,tempfile,unittest
from pathlib import Path
from SOURCE.scripts.preserve_source_artifacts import verify_artifacts,PreservationError
class PreservationTests(unittest.TestCase):
    def test_excludes_superseded_id_and_keeps_replacement(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td);d=root/"batch"/"SOURCE_ACQUISITION";d.mkdir(parents=True);entries=[]
            for rid in ("yocto-poky","openembedded-core"):
                p=d/f"{rid}.tar.gz";p.write_bytes(rid.encode())
                entries.append({"id":rid,"repo":"org/"+rid,"commit":"abc","status":"DOWNLOADED","archive":p.name,"sha256":hashlib.sha256(p.read_bytes()).hexdigest(),"file_count":2})
            (d/"manifest.json").write_text(json.dumps({"results":entries}))
            r=verify_artifacts(root,["yocto-poky"])
            self.assertTrue(r["verified"]);self.assertEqual(r["resource_count"],1)
            self.assertEqual(r["resources"][0]["id"],"openembedded-core")
            self.assertEqual(r["excluded_entries"][0]["id"],"yocto-poky")
    def test_rejects_hash_mismatch(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td);d=root/"SOURCE_ACQUISITION";d.mkdir();p=d/"x.tar.gz";p.write_bytes(b"bad")
            (d/"manifest.json").write_text(json.dumps({"results":[{"id":"x","status":"DOWNLOADED","archive":p.name,"sha256":"0"*64}]}))
            with self.assertRaisesRegex(PreservationError,"SHA-256 mismatch"):verify_artifacts(root)
if __name__=="__main__":unittest.main()
