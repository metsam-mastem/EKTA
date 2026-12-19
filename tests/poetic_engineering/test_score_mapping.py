import unittest

from tools.poetic_engineering.score_mapping import evaluate_mapping, jaccard


def complete_record():
    names = [
        "structure", "function", "relations", "constraints", "context",
        "evidence", "differences", "clarity", "utility",
    ]
    return {
        "mapping_id": "TEST-001",
        "dimensions": {
            name: {
                "source_features": ["source", "shared"],
                "target_features": ["target", "shared"],
                "review_rating": 4,
            }
            for name in names
        },
    }


class MappingScoreTests(unittest.TestCase):
    def test_jaccard_overlap(self):
        self.assertAlmostEqual(jaccard({"a", "b"}, {"b", "c"}), 1 / 3)

    def test_complete_record_scores(self):
        result = evaluate_mapping(complete_record())
        self.assertEqual(result["status"], "SCORED")
        self.assertEqual(result["score_0_to_100"], 80.0)
        self.assertEqual(result["assessed_weight"], 100)

    def test_missing_dimension_abstains_from_total(self):
        record = complete_record()
        del record["dimensions"]["context"]
        result = evaluate_mapping(record)
        self.assertEqual(result["status"], "INCOMPLETE")
        self.assertIsNone(result["score_0_to_100"])
        self.assertIn("context", result["missing_dimensions"])

    def test_not_assessed_is_not_zero(self):
        record = complete_record()
        record["dimensions"]["utility"] = {"status": "NOT_ASSESSED"}
        result = evaluate_mapping(record)
        self.assertEqual(result["status"], "INCOMPLETE")
        self.assertIsNone(result["score_0_to_100"])

    def test_invalid_rating_rejected(self):
        record = complete_record()
        record["dimensions"]["function"]["review_rating"] = 6
        with self.assertRaises(ValueError):
            evaluate_mapping(record)

    def test_non_array_features_rejected(self):
        record = complete_record()
        record["dimensions"]["function"]["source_features"] = "flow"
        with self.assertRaises(ValueError):
            evaluate_mapping(record)


if __name__ == "__main__":
    unittest.main()
