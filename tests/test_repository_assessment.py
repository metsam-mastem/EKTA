import datetime as dt
import unittest
from tools.repository_harvester.assess import assess, ecosystem_score, footprint_score, license_score, maintenance_score, request_json
from io import BytesIO
from unittest.mock import patch
from urllib.error import HTTPError

class RepositoryAssessmentTests(unittest.TestCase):
    def setUp(self):
        self.now = dt.datetime(2026, 12, 20, tzinfo=dt.timezone.utc)
        self.row = {"id":"RAG-SRC-001","project":"Example","repository":"https://github.com/acme/example","category":"rag-framework","role":"Composable RAG framework","ekta_disposition":"FRAMEWORK_CANDIDATE"}

    def test_license_policy_distinguishes_permissive_and_copyleft(self):
        self.assertEqual(license_score({"spdx_id":"MIT","name":"MIT"})[0], 5)
        self.assertEqual(license_score({"spdx_id":"AGPL-3.0","name":"GNU AGPL"})[0], 2)
        self.assertEqual(license_score(None)[0], 0)

    def test_footprint_bands_are_monotonic(self):
        self.assertGreater(footprint_score(1000), footprint_score(2_000_000))
        self.assertEqual(footprint_score(None), 0)

    def test_archived_repo_has_zero_maintenance_score(self):
        self.assertEqual(maintenance_score({"archived":True}, self.now), 0)

    def test_ecosystem_signal_is_not_binary(self):
        self.assertLess(ecosystem_score(20, 2), ecosystem_score(5000, 500))

    def test_assessment_keeps_use_and_provenance(self):
        repo = {"html_url":self.row["repository"],"size":1200,"stargazers_count":300,"forks_count":40,
          "subscribers_count":20,"open_issues_count":5,"language":"Python","topics":["rag"],
          "archived":False,"disabled":False,"created_at":"2024-01-01T00:00:00Z",
          "updated_at":"2026-12-01T00:00:00Z","pushed_at":"2026-12-10T00:00:00Z",
          "license":{"spdx_id":"MIT","name":"MIT"}}
        result = assess(self.row, repo, self.now)
        self.assertEqual(result["assessment_status"], "METADATA_CAPTURED")
        self.assertEqual(result["intended_use"], self.row["role"])
        self.assertEqual(result["license_spdx"], "MIT")
        self.assertGreater(result["triage_score"], 0)
        self.assertIn("heuristic", result["value_notes"].lower())

    def test_failed_fetch_does_not_invent_license_or_score(self):
        result = assess(self.row, None, self.now)
        self.assertEqual(result["assessment_status"], "FETCH_FAILED")
        self.assertNotIn("triage_score", result)
        self.assertEqual(result["license_review"], "UNKNOWN")

    def test_request_json_retries_transient_503(self):
        error = HTTPError("https://api.github.com/repos/acme/example", 503, "Service Unavailable", {"Retry-After": "0"}, None)
        response = BytesIO(b'{"ok": true}')
        with patch("tools.repository_harvester.assess.urllib.request.urlopen", side_effect=[error, response]) as urlopen, \
             patch("tools.repository_harvester.assess.time.sleep") as sleep:
            result = request_json("https://api.github.com/repos/acme/example", None)
        self.assertEqual(result, {"ok": True})
        self.assertEqual(urlopen.call_count, 2)
        sleep.assert_called_once()

    def test_request_json_does_not_retry_not_found(self):
        error = HTTPError("https://api.github.com/repos/acme/example", 404, "Not Found", {}, None)
        with patch("tools.repository_harvester.assess.urllib.request.urlopen", side_effect=error) as urlopen, \
             patch("tools.repository_harvester.assess.time.sleep") as sleep:
            with self.assertRaises(HTTPError):
                request_json("https://api.github.com/repos/acme/example", None)
        self.assertEqual(urlopen.call_count, 1)
        sleep.assert_not_called()

if __name__ == "__main__":
    unittest.main()
