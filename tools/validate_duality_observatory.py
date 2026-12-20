#!/usr/bin/env python3
"""Structural validator for EKTA Duality Observatory data (stdlib only)."""
import json
import re
from pathlib import Path
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data/duality/duality.json"
APP = ROOT / "apps/duality-observatory/index.html"
CROSSWALK = ROOT / "data/duality/taxonomy-crosswalk.json"
CONCEPTS = ROOT / "encyclopedia/concepts"
EXPERIMENT_SCHEMA = ROOT / "schemas/duality-experiment.schema.json"
EXPERIMENT_TEMPLATE = ROOT / "data/duality/experiment-template.json"

def validate():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    html = APP.read_text(encoding="utf-8")
    match = re.search(r'<script id="duality-data" type="application/json">(.*?)</script>', html, re.S)
    assert match, "missing embedded canonical data block"
    embedded = json.loads(match.group(1))
    assert embedded == data, "embedded app data is stale; run tools/build_duality_app.py"
    assert data["project_id"] == "EKTA-PRJ-DUALITY-0001"
    assert len(data["qr_codes"]) == 2
    ids = [q["id"] for q in data["qr_codes"]]
    assert len(ids) == len(set(ids)), "duplicate QR IDs"
    for q in data["qr_codes"]:
        n = q["matrix_size"]
        assert len(q["rows"]) == n, f'{q["id"]}: row count mismatch'
        assert q["quiet_zone"] == 4, f'{q["id"]}: expected four-module quiet zone'
        values = []
        for row in q["rows"]:
            assert len(row) == (n + 3) // 4, f'{q["id"]}: invalid row width'
            value = int(row, 16)
            assert value >> (n - 4) == 0, f'{q["id"]}: left quiet zone is not blank'
            assert value & 0b1111 == 0, f'{q["id"]}: right quiet zone is not blank'
            values.append(value)
        assert all(value == 0 for value in values[:4] + values[-4:]), f'{q["id"]}: top/bottom quiet zone is not blank'
        assert q["payload"] and q["full_message"]
    tree = data["tree"]
    tree_ids = [x["id"] for x in tree]
    assert len(tree_ids) == len(set(tree_ids)), "duplicate tree node IDs"
    known = set(tree_ids)
    for node in tree:
        if node["parent"] is not None:
            assert node["parent"] in known, f'unknown parent for {node["id"]}'
    assert len(data["comparison"]) >= 3
    for node in tree:
        for child_id in node.get("children", []):
            assert child_id in known, f'unknown child {child_id} under {node["id"]}'
            child = next(item for item in tree if item["id"] == child_id)
            assert child.get("parent") == node["id"], f'parent/child mismatch for {child_id}'
    crosswalk = json.loads(CROSSWALK.read_text(encoding="utf-8"))
    crosswalk_nodes = {item["tree_node_id"] for item in crosswalk["branches"]}
    assert crosswalk_nodes <= known, "crosswalk references unknown tree nodes"
    concept_files = {path.stem.split("-", 3)[0] + "-" + path.stem.split("-", 3)[1] + "-" + path.stem.split("-", 3)[2]
                     for path in CONCEPTS.glob("EKTA-CON-*.md")}
    bindings = crosswalk.get("concept_bindings", [])
    binding_nodes = [item["tree_node_id"] for item in bindings]
    assert len(binding_nodes) == len(set(binding_nodes)), "duplicate concept binding node"
    for binding in bindings:
        assert binding["tree_node_id"] in known, f'unknown bound tree node {binding["tree_node_id"]}'
        for concept_id in binding.get("concept_ids", []):
            assert concept_id in concept_files, f'unknown canonical concept ID {concept_id}'
    assert data["safeguards"]
    experiment_schema = json.loads(EXPERIMENT_SCHEMA.read_text(encoding="utf-8"))
    experiment_template = json.loads(EXPERIMENT_TEMPLATE.read_text(encoding="utf-8"))
    errors = sorted(Draft202012Validator(experiment_schema).iter_errors(experiment_template),
                    key=lambda error: list(error.path))
    assert not errors, "invalid experiment template: " + "; ".join(
        f'{"/".join(map(str, error.path))}: {error.message}' for error in errors
    )
    return f'OK: {len(ids)} QR records, {len(tree)} tree nodes, {len(data["comparison"])} comparison dimensions'

if __name__ == "__main__":
    print(validate())
