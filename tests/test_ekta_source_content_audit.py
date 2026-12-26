import hashlib,io,json,tarfile,tempfile,unittest
from pathlib import Path
from scripts.ekta_source_content_audit import audit
class SourceAuditTests(unittest.TestCase):
    def test_reports_duplicate_content_and_empty_files_without_deleting(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td);items=[];ledger=[]
            for i in range(50):
                p=root/f"r{i}.tar.gz"
                with tarfile.open(p,"w:gz") as t:
                    b=b"same-content" if i<2 else f"unique-{i}".encode()
                    info=tarfile.TarInfo(f"repo{i}/file.bin");info.size=len(b);t.addfile(info,io.BytesIO(b))
                    if i==0:
                        info=tarfile.TarInfo("repo0/empty");info.size=0;t.addfile(info,io.BytesIO(b""))
                h=hashlib.sha256(p.read_bytes()).hexdigest()
                items.append({"id":f"r{i}","repo":f"org/r{i}","commit":f"c{i}","archive":p.name,"sha256":h})
                ledger.append({"id":f"r{i}","repo":f"org/r{i}","commit":f"c{i}","archive_bytes":p.stat().st_size,"sha256":h,"file_count":2 if i==0 else 1})
            m=root/"manifest.json";m.write_text(json.dumps({"verified":True,"resource_count":50,"resources":items}))
            l=root/"ledger.json";l.write_text(json.dumps({"repositories":ledger,"total_archive_bytes":sum(x["archive_bytes"] for x in ledger)}))
            r=audit(root,m,l)
            self.assertTrue(r["verified"]);self.assertEqual(r["duplicate_content_groups"],1)
            self.assertEqual(r["duplicate_occurrences_excess"],1);self.assertEqual(r["zero_byte_file_count"],1)
            self.assertEqual(len(list(root.glob("*.tar.gz"))),50)
    def test_rejects_archive_hash_mismatch(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td);items=[]
            for i in range(50):
                p=root/f"r{i}.tar.gz"
                with tarfile.open(p,"w:gz"):pass
                items.append({"id":f"r{i}","archive":p.name,"sha256":"0"*64})
            m=root/"manifest.json";m.write_text(json.dumps({"verified":True,"resource_count":50,"resources":items}))
            with self.assertRaisesRegex(ValueError,"SHA-256 mismatch"):audit(root,m)
if __name__=="__main__":unittest.main()
