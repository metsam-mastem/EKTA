import hashlib,json,tempfile,unittest,zipfile
from pathlib import Path
from scripts.ekta_artifact_archive import audit_archive_file
from scripts.ekta_artifact_audit_merge import merge
class ArtifactByteAuditTests(unittest.TestCase):
    def test_hashes_members_and_reports_zero_byte_files(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/"a.zip"
            with zipfile.ZipFile(p,"w") as z:z.writestr("same.txt",b"same");z.writestr("empty",b"")
            item={"id":"1","name":"a","size_in_bytes":p.stat().st_size,"digest":"sha256:"+hashlib.sha256(p.read_bytes()).hexdigest()}
            r=audit_archive_file(p,item);self.assertEqual(r["member_count"],2);self.assertEqual(r["zero_byte_members"],1)
    def test_rejects_archive_digest_mismatch(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/"a.zip"
            with zipfile.ZipFile(p,"w") as z:z.writestr("x",b"x")
            with self.assertRaisesRegex(ValueError,"SHA-256 mismatch"):audit_archive_file(p,{"id":"2","digest":"sha256:"+"0"*64})
    def test_merges_global_duplicate_member_hashes(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td);plan={"artifact_count":3,"unique_artifact_count":2,"duplicate_artifact_count":1,"reported_bytes":30,"unique_reported_bytes":20,"duplicate_reported_bytes":10,"duplicate_artifacts":[{"artifact_id":3}],"parts":[{"artifacts":[{"id":"1"}]},{"artifacts":[{"id":"2"}]}]}
            (root/"plan.json").write_text(json.dumps(plan))
            (root/"p1.json").write_text(json.dumps({"artifacts":[{"artifact_id":1,"name":"a","files":[{"path":"x","bytes":4,"sha256":"a"}]}]}))
            (root/"p2.json").write_text(json.dumps({"artifacts":[{"artifact_id":2,"name":"b","files":[{"path":"y","bytes":4,"sha256":"a"}]}]}))
            r=merge(root/"plan.json",[root/"p1.json",root/"p2.json"],root/"out.json")
            self.assertEqual(r["duplicate_file_content_groups"],1);self.assertEqual(r["duplicate_file_occurrences_excess"],1)
if __name__=="__main__":unittest.main()
