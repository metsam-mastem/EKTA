import unittest
from scripts.ekta_artifact_archive import plan_artifacts, LIMIT

def rows(sizes):
    return [{"id":str(i+1),"name":f"artifact-{i}","size_in_bytes":n,"expired":False}
            for i,n in enumerate(sizes)]

class PlannerTests(unittest.TestCase):
    def test_assigns_every_artifact_once_to_ten_bounded_parts(self):
        data=rows([1_900_000_000]+[1_800_000_000]*9+[100_000_000]*20)
        result=plan_artifacts(data)
        assigned=[int(a["id"]) for p in result["parts"] for a in p["artifacts"]]
        self.assertEqual(sorted(assigned),list(range(1,len(data)+1)))
        self.assertEqual(len(result["parts"]),10)
        self.assertTrue(all(p["bytes"]<=LIMIT for p in result["parts"]))

    def test_rejects_expired_artifacts(self):
        data=rows([100]); data[0]["expired"]=True
        with self.assertRaisesRegex(ValueError,"expired"):
            plan_artifacts(data)

    def test_rejects_duplicate_ids(self):
        data=rows([100,100]); data[1]["id"]=data[0]["id"]
        with self.assertRaisesRegex(ValueError,"Duplicate"):
            plan_artifacts(data)

    def test_rejects_artifact_larger_than_part_limit(self):
        with self.assertRaisesRegex(ValueError,"exceeds"):
            plan_artifacts(rows([LIMIT+1]+[1]*9))

if __name__=="__main__": unittest.main()
