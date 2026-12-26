import unittest
from scripts.ekta_artifact_archive import plan_artifacts,LIMIT

def rows(sizes):
    return [{"id":str(i+1),"name":f"artifact-{i}","size_in_bytes":n,"expired":False,"digest":"sha256:"+f"{i+1:064x}"} for i,n in enumerate(sizes)]

class PlannerTests(unittest.TestCase):
    def test_assigns_every_unique_artifact_once_to_ten_bounded_parts(self):
        r=plan_artifacts(rows([1_900_000_000]+[1_800_000_000]*9+[100_000_000]*20))
        ids=[int(a["id"]) for p in r["parts"] for a in p["artifacts"]]
        self.assertEqual(sorted(ids),list(range(1,31)))
        self.assertEqual(len(r["parts"]),10)
        self.assertTrue(all(p["bytes"]<=LIMIT for p in r["parts"]))
    def test_deduplicates_exact_digest_and_preserves_aliases(self):
        d=rows([100,100]+[10]*9);d[1]["digest"]=d[0]["digest"];r=plan_artifacts(d)
        self.assertEqual((r["artifact_count"],r["unique_artifact_count"],r["duplicate_artifact_count"]),(11,10,1))
        self.assertEqual(r["duplicate_artifacts"][0]["artifact_id"],2)
        ids=[int(a["id"]) for p in r["parts"] for a in p["artifacts"]]
        self.assertEqual(sorted(ids),[1,3,4,5,6,7,8,9,10,11])
    def test_rejects_digest_size_conflict(self):
        d=rows([100,101]);d[1]["digest"]=d[0]["digest"]
        with self.assertRaisesRegex(ValueError,"inconsistent"): plan_artifacts(d)
    def test_rejects_expired_and_duplicate_ids(self):
        d=rows([100]);d[0]["expired"]=True
        with self.assertRaisesRegex(ValueError,"expired"): plan_artifacts(d)
        d=rows([100,100]);d[1]["id"]=d[0]["id"]
        with self.assertRaisesRegex(ValueError,"Duplicate"): plan_artifacts(d)
    def test_rejects_oversized_artifact(self):
        with self.assertRaisesRegex(ValueError,"exceeds"): plan_artifacts(rows([LIMIT+1]+[1]*9))
if __name__=="__main__": unittest.main()
