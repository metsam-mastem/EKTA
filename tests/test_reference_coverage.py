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


def test_reference_groups_crosswalk_to_canonical_taxonomy():
    data = load_matrix()
    domains = yaml.safe_load(
        (MATRIX.parents[1] / "taxonomy" / "domains.yml").read_text(encoding="utf-8")
    )
    territories = yaml.safe_load(
        (MATRIX.parents[1] / "taxonomy" / "territories.yml").read_text(encoding="utf-8")
    )
    domain_ids = {item["id"] for item in domains["domains"]}
    territory_ids = {item["id"] for item in territories["territories"]}

    for group in data["domains"]:
        assert group["mapping_status"] in {"MAPPED", "PARTIAL", "UNMAPPED"}
        mapped_domains = set(group["canonical_domain_ids"])
        mapped_territories = set(group["canonical_territory_ids"])
        assert mapped_domains <= domain_ids
        assert mapped_territories <= territory_ids
        if group["mapping_status"] == "MAPPED":
            assert mapped_domains or mapped_territories
            assert not group.get("unmapped_scope")
        elif group["mapping_status"] == "PARTIAL":
            assert group.get("unmapped_scope")
            assert mapped_domains or mapped_territories
        else:
            assert group.get("unmapped_scope")
            assert not mapped_domains and not mapped_territories


def test_security_coverage_includes_reproducible_implementation():
    data = load_matrix()
    security = next(
        item for item in data["domains"] if item["id"] == "security-safety-reliability"
    )
    assert "D" in {source["class"] for source in security["sources"]}


def test_non_https_source_is_rejected():
    data = load_matrix()
    data["domains"][0]["sources"][0]["url"] = "http://example.org/source"
    assert any("must be HTTPS" in error for error in audit(data))
