from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from asea.validate_records import SCHEMA_BY_TYPE, SCHEMA_DIR, validate


class AseaRecordValidationTests(unittest.TestCase):
    def test_all_example_records_validate(self) -> None:
        self.assertEqual(validate(), [])

    def test_schema_set_covers_core_record_types(self) -> None:
        self.assertEqual(
            set(SCHEMA_BY_TYPE),
            {"SystemCase", "SystemElement", "Requirement", "InterfaceContract", "VerificationRecord"},
        )
        for filename in SCHEMA_BY_TYPE.values():
            self.assertTrue((SCHEMA_DIR / filename).is_file(), filename)


if __name__ == "__main__":
    unittest.main()
