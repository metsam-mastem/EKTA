import unittest

from tools.physical_intelligence.discovery import (
    analyze,
    build_query_plan,
    marking_variants,
    normalize_marking,
    rank_candidate,
)


class PhysicalIntelligenceTests(unittest.TestCase):
    def test_normalize_preserves_literal_semantics(self):
        self.assertEqual(normalize_marking("  au1210   v3 "), "AU1210 V3")

    def test_variants_are_bounded_and_stable(self):
        variants = marking_variants("AU1210 V3")
        self.assertEqual(variants[0], "AU1210 V3")
        self.assertIn("AU1210V3", variants)
        self.assertLessEqual(len(variants), 12)
        self.assertEqual(len(variants), len(set(variants)))

    def test_query_plan_includes_independent_lanes(self):
        intake = {
            "case_id": "CASE-1",
            "object_class": "electronics.led_lighting_pcb",
            "observations": {
                "markings": ["AU1210 V3", "2.7K"],
                "led_count": 40,
                "led_layout": "5x8",
                "copper_pattern": "serpentine",
            },
        }
        plan = build_query_plan(intake)
        lanes = {item["lane"] for item in plan["queries"]}
        self.assertTrue({
            "exact_marking", "product_context", "manufacturer_document",
            "visual_fingerprint", "pcb_topology", "repository_discovery",
            "image_discovery",
        }.issubset(lanes))
        self.assertFalse(plan["network_search_performed"])

    def test_contradiction_blocks_candidate(self):
        result = rank_candidate({
            "candidate_id": "X",
            "evidence": {
                "exact_marking_match": True,
                "primary_source_available": True,
                "package_or_geometry_match": True,
            },
            "contradictions": ["pin count mismatch"],
        })
        self.assertEqual(result["triage_state"], "CONFLICT")
        self.assertFalse(result["verified"])

    def test_points_are_not_verification(self):
        result = rank_candidate({
            "candidate_id": "Y",
            "evidence": {
                "exact_marking_match": True,
                "package_or_geometry_match": True,
                "pinout_or_interface_match": True,
                "primary_source_available": True,
                "independent_corroboration": True,
            },
        })
        self.assertEqual(result["triage_state"], "HIGH_REVIEW_PRIORITY")
        self.assertFalse(result["verified"])

    def test_analyze_never_promotes_identity(self):
        result = analyze({
            "case_id": "CASE-2",
            "status": "AMBIGUOUS",
            "observations": {"markings": ["AU1210 V3"]},
            "candidate_evidence": [],
        })
        self.assertFalse(result["decision"]["canonical_identity_promoted"])
        self.assertEqual(result["decision"]["status"], "AMBIGUOUS")


if __name__ == "__main__":
    unittest.main()
