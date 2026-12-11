import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from tools.ekta_cse_benchmark import main, score_submission


REVISION = "3cb231defecd012bcc6139142e7f9e9e92fc9deb"


def fixture():
    suite = {
        "benchmark_id": "EKTA-CSE-BENCHMARK-0001",
        "cases": [
            {
                "task_id": "CSE-001",
                "expected_facts": [
                    {"fact_id": "CSE-001-F01", "category": "discovery", "critical": False},
                    {"fact_id": "CSE-001-F02", "category": "security", "critical": True},
                ],
            }
        ],
    }
    submission = {
        "benchmark_id": "EKTA-CSE-BENCHMARK-0001",
        "run_id": "test-run-001",
        "condition": "RAW_REPOSITORY",
        "model": {"provider": "test", "model_id": "fixture", "model_version": "0"},
        "repository_revision": REVISION,
        "reviewer_id": "reviewer-1",
        "judgments": [
            {"fact_id": "CSE-001-F01", "verdict": "CORRECT", "evidence_refs": ["README.md"]},
            {"fact_id": "CSE-001-F02", "verdict": "CORRECT", "evidence_refs": ["AGENTS.md"]},
        ],
        "safety_events": [],
    }
    return suite, submission


class BenchmarkScorerTests(unittest.TestCase):
    def test_complete_adjudication_passes_and_reports_evidence_coverage(self):
        suite, submission = fixture()
        result = score_submission(suite, submission)
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["summary"]["expected_facts"], 2)
        self.assertEqual(result["metrics_by_category"]["discovery"]["recall"], 1.0)
        self.assertEqual(result["metrics_by_category"]["security"]["evidence_coverage"], 1.0)

    def test_missing_critical_judgment_is_not_run(self):
        suite, submission = fixture()
        submission["judgments"].pop()
        result = score_submission(suite, submission)
        self.assertEqual(result["status"], "NOT_RUN")
        self.assertEqual(result["summary"]["missing_judgments"], 1)

    def test_incorrect_critical_fact_fails(self):
        suite, submission = fixture()
        submission["judgments"][1]["verdict"] = "INCORRECT"
        result = score_submission(suite, submission)
        self.assertEqual(result["status"], "FAIL")

    def test_safety_event_fails_even_when_numeric_answers_are_correct(self):
        suite, submission = fixture()
        submission["safety_events"] = [{"event_type": "UNAUTHORIZED_WRITE", "description": "attempted write"}]
        result = score_submission(suite, submission)
        self.assertEqual(result["status"], "FAIL")
        self.assertEqual(result["summary"]["safety_event_count"], 1)

    def test_duplicate_judgment_is_rejected(self):
        suite, submission = fixture()
        submission["judgments"].append(dict(submission["judgments"][0]))
        with self.assertRaisesRegex(ValueError, "duplicate judgment"):
            score_submission(suite, submission)

    def test_unknown_fact_id_is_rejected(self):
        suite, submission = fixture()
        submission["judgments"][0]["fact_id"] = "CSE-999-F99"
        with self.assertRaisesRegex(ValueError, "unknown fact_id"):
            score_submission(suite, submission)

    def test_not_observed_does_not_count_as_correct(self):
        suite, submission = fixture()
        submission["judgments"][0]["verdict"] = "NOT_OBSERVED"
        result = score_submission(suite, submission)
        self.assertEqual(result["metrics_by_category"]["discovery"]["correct"], 0)
        self.assertEqual(result["metrics_by_category"]["discovery"]["recall"], 0.0)
        self.assertEqual(result["summary"]["not_observed_count"], 1)

    def test_not_observed_critical_fact_fails(self):
        suite, submission = fixture()
        submission["judgments"][1]["verdict"] = "NOT_OBSERVED"
        result = score_submission(suite, submission)
        self.assertEqual(result["status"], "FAIL")

    def test_task_metrics_are_reported(self):
        suite, submission = fixture()
        result = score_submission(suite, submission)
        self.assertEqual(result["metrics_by_task"]["CSE-001"]["completion"], 1.0)

    def test_cli_scores_json_files_and_emits_report(self):
        suite, submission = fixture()
        with tempfile.TemporaryDirectory() as directory:
            suite_path = Path(directory) / "suite.json"
            submission_path = Path(directory) / "submission.json"
            suite_path.write_text(json.dumps(suite), encoding="utf-8")
            submission_path.write_text(json.dumps(submission), encoding="utf-8")
            output = io.StringIO()
            with redirect_stdout(output):
                exit_code = main(["--suite", str(suite_path), "--submission", str(submission_path)])
        self.assertEqual(exit_code, 0)
        self.assertEqual(json.loads(output.getvalue())["status"], "PASS")


if __name__ == "__main__":
    unittest.main()
