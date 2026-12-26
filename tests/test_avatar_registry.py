import unittest

from tools.avatar_engineering.validate import validate


class AvatarRegistryTests(unittest.TestCase):
    def test_catalog_snapshot_atlas_and_planner_are_consistent(self):
        results = validate()
        self.assertEqual(len(results), 5)
        self.assertTrue(all(item.startswith("PASS ") for item in results))


if __name__ == "__main__":
    unittest.main()
