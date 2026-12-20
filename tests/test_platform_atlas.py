import unittest

from tools.validate_platform_atlas import validate


class PlatformAtlasValidationTests(unittest.TestCase):
    def test_seed_catalogs_are_consistent(self):
        result = validate()
        self.assertEqual(result["status"], "PASS")
        self.assertGreaterEqual(result["platforms"], 10)
        self.assertGreaterEqual(result["communities"], 5)
        self.assertGreaterEqual(result["sources"], 10)

    def test_no_live_opportunities_are_fabricated(self):
        result = validate()
        self.assertEqual(result["opportunities"], 0)


if __name__ == "__main__":
    unittest.main()
