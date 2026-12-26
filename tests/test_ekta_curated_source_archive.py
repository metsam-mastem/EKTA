import hashlib,json,tempfile,unittest,zipfile
from pathlib import Path
from scripts.ekta_curated_source_archive import collect,pack
class CuratedSourceArchiveTests(unittest.TestCase):
    def test_requires_exactly_50_verified_repositories(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td);m=root/"manifest.json";m.write_text(json.dumps({"verified":True,"resource_count":1,"resources":[]}))
            with self.assertRaisesRegex(ValueError,"exactly 50"):collect(root,m)
    def test_rejects_hash_mismatch(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td);items=[]
            for i in range(50):
                p=root/f"r{i}.tar.gz";p.write_bytes(f"repo{i}".encode());items.append({"id":f"r{i}","archive":p.name,"sha256":"0"*64})
            m=root/"manifest.json";m.write_text(json.dumps({"verified":True,"resource_count":50,"resources":items}))
            with self.assertRaisesRegex(ValueError,"SHA-256 mismatch"):collect(root,m)
    def test_builds_two_volumes_after_catalog_crosscheck(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td);items=[];ledger=[];allow=[]
            for i in range(50):
                p=root/f"r{i}.tar.gz";p.write_bytes(f"repo-content-{i}".encode());h=hashlib.sha256(p.read_bytes()).hexdigest()
                x={"id":f"r{i}","repo":f"org/r{i}","commit":f"commit{i}","archive":p.name,"bytes":p.stat().st_size,"sha256":h,"manifest":"manifest.json"}
                items.append(x);ledger.append({"id":x["id"],"repo":x["repo"],"commit":x["commit"],"sha256":h,"archive_bytes":p.stat().st_size})
                allow.append({"id":x["id"],"repo":x["repo"],"commit":x["commit"],"review":"AUDITED_KEEP","tier":"P0"})
            m=root/"preservation.json";m.write_text(json.dumps({"verified":True,"resource_count":50,"resources":items}))
            l=root/"ledger.json";l.write_text(json.dumps({"expected_repositories":50,"valid_repositories":50,"total_archive_bytes":sum(x["archive_bytes"] for x in ledger),"repositories":ledger}))
            a=root/"allow.json";a.write_text(json.dumps({"repositories":allow}))
            r=pack(root,m,root/"out",l,a)
            self.assertTrue(r["verified"]);self.assertEqual(r["catalog_verification"]["matched_repositories"],50);self.assertEqual(len(r["volumes"]),2)
            for v in r["volumes"]:
                with zipfile.ZipFile(root/"out"/v["file"]) as z:self.assertIn("volume-manifest.json",z.namelist())
    def test_rejects_catalog_mismatch(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td);items=[];ledger=[];allow=[]
            for i in range(50):
                p=root/f"r{i}.tar.gz";p.write_bytes(f"repo{i}".encode());h=hashlib.sha256(p.read_bytes()).hexdigest()
                items.append({"id":f"r{i}","repo":f"org/r{i}","commit":f"c{i}","archive":p.name,"bytes":p.stat().st_size,"sha256":h,"manifest":"m"})
                ledger.append({"id":f"r{i}","repo":f"org/r{i}","commit":f"c{i}","sha256":h,"archive_bytes":p.stat().st_size})
                allow.append({"id":f"r{i}","repo":f"org/r{i}","commit":f"c{i}","review":"AUDITED_KEEP","tier":"P0"})
            allow[0]["commit"]="wrong"
            m=root/"m.json";m.write_text(json.dumps({"verified":True,"resource_count":50,"resources":items}))
            l=root/"l.json";l.write_text(json.dumps({"expected_repositories":50,"valid_repositories":50,"total_archive_bytes":sum(x["archive_bytes"] for x in ledger),"repositories":ledger}))
            a=root/"a.json";a.write_text(json.dumps({"repositories":allow}))
            with self.assertRaisesRegex(ValueError,"commit mismatch"):pack(root,m,root/"out",l,a)
if __name__=="__main__":unittest.main()
