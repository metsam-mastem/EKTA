import tempfile, unittest, json, hashlib, zipfile
from pathlib import Path
from scripts.ekta_curated_source_archive import collect

class CuratedSourceArchiveTests(unittest.TestCase):
    def test_requires_exactly_50_verified_repositories(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td)
            manifest=root/"manifest.json"
            manifest.write_text(json.dumps({"verified":True,"resource_count":1,"resources":[]}))
            with self.assertRaisesRegex(ValueError,"exactly 50"):
                collect(root,manifest)

    def test_rejects_hash_mismatch(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td); p=root/"repo.tar.gz";p.write_bytes(b"repo")
            resources=[]
            for i in range(50):
                q=root/f"r{i}.tar.gz";q.write_bytes(b"repo"+str(i).encode())
                resources.append({"id":f"r{i}","archive":q.name,"sha256":"0"*64})
            manifest=root/"manifest.json"
            manifest.write_text(json.dumps({"verified":True,"resource_count":50,"resources":resources}))
            with self.assertRaisesRegex(ValueError,"SHA-256 mismatch"):
                collect(root,manifest)

if __name__=="__main__": unittest.main()
