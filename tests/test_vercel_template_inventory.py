import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INVENTORY_PATH = ROOT / "data" / "vercel-template-gallery-inventory.json"


class VercelTemplateInventoryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.inventory = json.loads(INVENTORY_PATH.read_text(encoding="utf-8"))

    def test_partial_gallery_snapshot_counts(self):
        coverage = self.inventory["coverage"]
        self.assertEqual(coverage["pages_enumerated"], 41)
        self.assertEqual(coverage["template_routes_observed"], 486)
        self.assertEqual(coverage["unique_template_routes"], 486)
        self.assertEqual(coverage["detail_pages_fetched"], 5)
        self.assertEqual(coverage["license_reviews_completed"], 2)
        self.assertEqual(coverage["pages_content_observed"], 41)
        self.assertEqual(coverage["pages_route_enumerated"], 41)
        self.assertEqual(coverage["detail_pages_reviewed"], 5)
        self.assertEqual(coverage["detail_pages_fully_audited"], 0)
        self.assertEqual(coverage["security_config_reviews"], 2)
        self.assertEqual(coverage["license_metadata_reviews"], 5)
        self.assertEqual(coverage["next_page"], None)

    def test_page_routes_and_forward_pagination(self):
        pages = self.inventory["pages"]
        self.assertEqual(len(pages), 41)
        self.assertEqual([p["page"] for p in pages], list(range(1, 42)))
        for page in pages:
            self.assertEqual(len(page["template_routes"]), 6 if page["page"] == 41 else 12)
            self.assertTrue(all(url.startswith("https://vercel.com/templates/") for url in page["template_routes"]))
        self.assertEqual(pages[-1]["forward_page"], None)


    def test_page_observations_match_enumerated_routes(self):
        observations = self.inventory["page_observations"]
        self.assertEqual([item["page"] for item in observations], list(range(29, 42)))
        self.assertTrue(all(item["route_extraction_state"] == "EXTRACTED" for item in observations))
        self.assertEqual(self.inventory["coverage"]["template_routes_observed"], 486)

    def test_payload_starter_review_is_pinned_and_not_approved_for_redistribution(self):
        reviews = self.inventory["detail_reviews"]
        self.assertEqual(len(reviews), 5)
        review = reviews[0]
        self.assertEqual(review["template_id"], "payload-website-starter")
        self.assertEqual(review["source_revision"], "c3bb921197a77055b2870b1f63206c935adb3893")
        self.assertEqual(review["package_license"], "MIT")
        self.assertEqual(review["build_test_state"], "NOT_RUN")
        self.assertEqual(review["redistribution_state"], "NOT_APPROVED")
        by_id = {item["template_id"]: item for item in reviews}
        self.assertEqual(by_id["next-js-and-shadcn-ui-admin-dashboard"]["root_repository_license"], "MIT")
        self.assertEqual(by_id["mcp-apps-next-js-starter"]["license_state"], "NOASSERTION_NO_LICENSE_FILE_FOUND")
        self.assertEqual(by_id["ai-sdk-internal-knowledge-base"]["root_repository_license"], "Apache-2.0")
        self.assertEqual(by_id["ai-sdk-internal-knowledge-base"]["adoption_assessment"], "ARCHIVED_ARCHITECTURE_REFERENCE_ONLY")
        self.assertEqual(review["operational_review_state"], "CONFIG_AND_ACCESS_RULES_REVIEWED")
        self.assertTrue(any("empty string" in note for note in review["risk_notes"]))


    def test_category_gallery_samples_are_separate_and_non_exhaustive(self):
        categories = self.inventory["category_observations"]
        self.assertEqual([item["category"] for item in categories], ["next.js", "react", "saas", "other", "starter", "ai"])
        self.assertTrue(all(item["route_count"] == 12 for item in categories))
        self.assertTrue(all(item["coverage_state"] == "SAMPLED_CATEGORY_PAGE_ONLY" for item in categories))
        self.assertEqual(self.inventory["coverage"]["category_pages_observed"], 6)
        self.assertEqual(self.inventory["coverage"]["category_template_routes_observed"], 72)
        self.assertEqual(self.inventory["coverage"]["unique_category_template_routes"], 62)
        self.assertEqual(self.inventory["coverage"]["category_coverage_state"], "SAMPLED_NOT_EXHAUSTIVE")

    def test_template_routes_are_unique_and_unverified(self):
        templates = self.inventory["templates"]
        self.assertEqual(len(templates), 486)
        urls = [item["url"] for item in templates]
        ids = [item["template_id"] for item in templates]
        self.assertEqual(len(urls), len(set(urls)))
        self.assertEqual(len(ids), len(set(ids)))
        for item in templates:
            self.assertEqual(item["url"], "https://vercel.com" + item["path"])
            self.assertEqual(item["source_state"], "GALLERY_ROUTE_CAPTURED")
            self.assertEqual(item["source_code_state"], "NOT_VERIFIED")
            self.assertEqual(item["license_state"], "NOT_REVIEWED")


if __name__ == "__main__":
    unittest.main()
