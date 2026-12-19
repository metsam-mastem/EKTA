import json
from pathlib import Path

import jsonschema


ROOT = Path(__file__).resolve().parents[2]


def test_khayyam_candidate_matches_mapping_schema():
    schema = json.loads((ROOT / "schemas/poetic-engineering-mapping.schema.json").read_text(encoding="utf-8"))
    example = json.loads((ROOT / "examples/poetic_engineering/khayyam_ring_candidate.json").read_text(encoding="utf-8"))
    jsonschema.validate(example, schema)
