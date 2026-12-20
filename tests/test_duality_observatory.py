import unittest
from tools.validate_duality_observatory import validate

class DualityObservatoryTests(unittest.TestCase):
    def test_canonical_data_contract(self):
        self.assertTrue(validate().startswith("OK: 2 QR records"))

if __name__ == "__main__":
    unittest.main()
