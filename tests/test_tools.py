import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "runtime"))
import validate_docs
import build_graph
from ekta_runtime.content import ConceptRecord, load_yaml_file
from ekta_runtime.graph import build_graph as build_typed_graph


class EktaToolTests(unittest.TestCase):
    def test_documentation_validation(self):
        self.assertEqual(validate_docs.validate(), [])

    def test_all_operational_domains_have_territory_mapping(self):
        domains = {
            item["id"]
            for item in load_yaml_file(ROOT / "taxonomy" / "domains.yml")["domains"]
        }
        territories = load_yaml_file(ROOT / "taxonomy" / "territories.yml")["territories"]
        mapped = {
            domain_id
            for territory in territories
            for domain_id in territory.get("domain_ids", [])
        }
        self.assertEqual(domains - mapped, set())

    def test_graph_contains_concepts(self):
        graph = build_graph.build()
        self.assertGreaterEqual(len(graph["nodes"]), 7)
        ids = {node["id"] for node in graph["nodes"]}
        self.assertIn("EKTA-CON-000001", ids)
        self.assertIn("EKTA-CON-000003", ids)

    def test_graph_does_not_silently_resolve_ambiguous_alias(self):
        def record(identifier, name, aliases=(), body=""):
            return ConceptRecord(
                id=identifier,
                canonical_name=name,
                status="PROPOSED",
                revision="0.1.0",
                domains=(),
                layers=(),
                knowledge_types=(),
                aliases=tuple(aliases),
                source_file=f"encyclopedia/concepts/{identifier}.md",
                body=body,
                metadata={},
            )

        records = [
            record("EKTA-CON-000101", "Alpha Controller", aliases=("Controller",)),
            record("EKTA-CON-000102", "Beta Controller", aliases=("Controller",)),
            record("EKTA-CON-000103", "Control System", body=(
                "## Relationships\n- USES: Controller\n"
            )),
        ]
        graph = build_typed_graph(records, {"USES"})
        edge = next(item for item in graph["edges"] if item["source"] == "EKTA-CON-000103")
        self.assertIsNone(edge["target"])
        self.assertEqual(edge["status"], "ambiguous_target")
        self.assertEqual(
            edge["candidate_target_ids"],
            ["EKTA-CON-000101", "EKTA-CON-000102"],
        )
        self.assertEqual(graph["summary"]["ambiguous_edge_count"], 1)
        self.assertEqual(graph["summary"]["unresolved_edge_count"], 1)
        self.assertEqual(graph["summary"]["unresolved_target_count"], 0)

    def test_graph_reports_invalid_predicate_independently_of_target(self):
        record = ConceptRecord(
            id="EKTA-CON-000104",
            canonical_name="Known Concept",
            status="PROPOSED",
            revision="0.1.0",
            domains=(),
            layers=(),
            knowledge_types=(),
            aliases=(),
            source_file="encyclopedia/concepts/known.md",
            body="",
            metadata={},
        )
        source = ConceptRecord(
            id="EKTA-CON-000105",
            canonical_name="Source Concept",
            status="PROPOSED",
            revision="0.1.0",
            domains=(),
            layers=(),
            knowledge_types=(),
            aliases=(),
            source_file="encyclopedia/concepts/source.md",
            body="## Relationships\n- UNKNOWN_RELATION: Known Concept\n",
            metadata={},
        )
        graph = build_typed_graph([record, source], {"USES"})
        edge = next(item for item in graph["edges"] if item["source"] == source.id)
        self.assertEqual(edge["target"], record.id)
        self.assertFalse(edge["predicate_valid"])
        self.assertEqual(edge["status"], "invalid_predicate")
        self.assertEqual(graph["summary"]["invalid_predicate_count"], 1)
        self.assertEqual(graph["summary"]["unresolved_edge_count"], 1)
        self.assertEqual(graph["summary"]["unresolved_target_count"], 0)


    def test_graph_extracts_double_quoted_relationship_target(self):
        target = ConceptRecord(
            id="EKTA-CON-000106",
            canonical_name="Quoted Target",
            status="PROPOSED",
            revision="0.1.0",
            domains=(),
            layers=(),
            knowledge_types=(),
            aliases=(),
            source_file="encyclopedia/concepts/quoted-target.md",
            body="",
            metadata={},
        )
        source = ConceptRecord(
            id="EKTA-CON-000107",
            canonical_name="Quoted Source",
            status="PROPOSED",
            revision="0.1.0",
            domains=(),
            layers=(),
            knowledge_types=(),
            aliases=(),
            source_file="encyclopedia/concepts/quoted-source.md",
            body='## Relationships\\n- USES: "Quoted Target"\\n',
            metadata={},
        )
        graph = build_typed_graph([target, source], {"USES"})
        edge = next(item for item in graph["edges"] if item["source"] == source.id)
        self.assertEqual(edge["target"], target.id)
        self.assertEqual(edge["target_resolution"], "resolved")


    def test_graph_resolves_persian_arabic_label_variants(self):
        target = ConceptRecord(
            id="EKTA-CON-000108",
            canonical_name="کیبورد",
            status="PROPOSED",
            revision="0.1.0",
            domains=(),
            layers=(),
            knowledge_types=(),
            aliases=(),
            source_file="encyclopedia/concepts/keyboard.md",
            body="",
            metadata={},
        )
        source = ConceptRecord(
            id="EKTA-CON-000109",
            canonical_name="Arabic Label Source",
            status="PROPOSED",
            revision="0.1.0",
            domains=(),
            layers=(),
            knowledge_types=(),
            aliases=(),
            source_file="encyclopedia/concepts/arabic-label-source.md",
            body="## Relationships\\n- USES: كيبورد\\n",
            metadata={},
        )
        graph = build_typed_graph([target, source], {"USES"})
        edge = next(item for item in graph["edges"] if item["source"] == source.id)
        self.assertEqual(edge["target"], target.id)
        self.assertEqual(edge["target_resolution"], "resolved")


if __name__ == "__main__":
    unittest.main()
