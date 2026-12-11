from tools.audit_reference_coverage import audit
import yaml
from pathlib import Path


MATRIX = Path(__file__).resolve().parents[1] / "references" / "SOURCE_COVERAGE_MATRIX.yml"


def load_matrix():
    return yaml.safe_load(MATRIX.read_text(encoding="utf-8"))


def test_reference_matrix_has_balanced_domain_candidates():
    assert audit(load_matrix()) == []


def test_duplicate_candidate_identifier_is_rejected():
    data = load_matrix()
    data["domains"][1]["sources"][0]["id"] = data["domains"][0]["sources"][0]["id"]
    assert any("duplicate source id" in error for error in audit(data))


def test_domain_without_implementation_or_research_coverage_is_rejected():
    data = load_matrix()
    data["domains"][0]["sources"] = [
        source for source in data["domains"][0]["sources"] if source["class"] != "D"
    ]
    assert any("missing discovery classes" in error for error in audit(data))


def test_non_https_source_is_rejected():
    data = load_matrix()
    data["domains"][0]["sources"][0]["url"] = "http://example.org/source"
    assert any("must be HTTPS" in error for error in audit(data))
