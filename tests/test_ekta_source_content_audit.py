import hashlib,io,json,tarfile,tempfile,unittest
from pathlib import Path
from scripts.ekta_source_content_audit import audit

class SourceAuditTests(unittest.TestCase):
    def test_reports_duplicate_content_and_empty_files_without_deleting(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td);items=[]
            for i in range(50):
                p=root/f"r{i}.tar.gz"
                with tarfile.open(p,"w:gz") as t:
                    b=b"same-content" if i<2 else f"unique-{i}".encode()
                    info=tarfile.TarInfo(f"repo{i}/file.bin");info.size=len(b);t.addfile(info,io.BytesIO(b))
                    if i==0:
                        info=tarfile.TarInfo("repo0/empty");info.size=0;t.addfile(info,io.BytesIO(b""))
                items.append({"id":f"r{i}","archive":p.name,"sha256":hashlib.sha256(p.read_bytes()).hexdigest()})
            m=root/"manifest.json";m.write_text(json.dumps({"verified":True,"resource_count":50,"resources":items}))
            r=audit(root,m)
            self.assertTrue(r["verified"]);self.assertEqual(r["duplicate_content_groups"],1)
            self.assertEqual(r["duplicate_occurrences_excess"],1);self.assertEqual(r["zero_byte_file_count"],1)
            self.assertEqual(len(list(root.glob("*.tar.gz"))),50)
    def test_rejects_archive_hash_mismatch(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td);items=[]
            for i in range(50):
                p=root/f"r{i}.tar.gz"
                with tarfile.open(p,"w:gz"): pass
                items.append({"id":f"r{i}","archive":p.name,"sha256":"0"*64})
            m=root/"manifest.json";m.write_text(json.dumps({"verified":True,"resource_count":50,"resources":items}))
            with self.assertRaisesRegex(ValueError,"SHA-256 mismatch"): audit(root,m)
if __name__=="__main__":unittest.main()
