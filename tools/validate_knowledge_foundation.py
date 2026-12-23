#!/usr/bin/env python3
"""Validate EKTA's global knowledge foundation using only the Python standard library."""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "registry" / "atlases.json"
GRAPH = ROOT / "registry" / "knowledge-map.json"

def fail(message):
    print(f"FAIL: {message}")
    raise SystemExit(1)

try:
    registry = json.loads(REGISTRY.read_text(encoding="utf-8"))
    graph = json.loads(GRAPH.read_text(encoding="utf-8"))
except Exception as exc:
    fail(f"cannot parse registry/graph JSON: {exc}")

entries = registry.get("entries", [])
ids = [item.get("atlas_id") for item in entries]
if len(ids) != len(set(ids)):
    fail("duplicate atlas IDs")
entry_by_id = {item["atlas_id"]: item for item in entries}

for item in entries:
    maturity = item.get("maturity", {})
    if item.get("status") != maturity.get("content"):
        fail(f"{item.get('atlas_id')}: status must match maturity.content")
    if maturity.get("content") == "SCAFFOLDED":
        target = ROOT / item.get("canonical_path", "")
        if not target.is_file():
            fail(f"{item.get('atlas_id')}: missing scaffold file {item.get('canonical_path')}")

nodes = graph.get("nodes", [])
node_ids = [item.get("id") for item in nodes]
if len(node_ids) != len(set(node_ids)):
    fail("duplicate graph node IDs")
node_set = set(node_ids)
for atlas_id in ids:
    if atlas_id not in node_set:
        fail(f"atlas missing from knowledge map: {atlas_id}")
for edge in graph.get("edges", []):
    if edge.get("from") not in node_set or edge.get("to") not in node_set:
        fail(f"dangling graph edge: {edge}")
    if edge.get("type") == "covers_universe" and not edge["to"].startswith("UKA-"):
        fail(f"invalid universe edge target: {edge['to']}")
    if edge.get("type") == "uses_shared_system" and not edge["to"].startswith("SYS-"):
        fail(f"invalid shared-system edge target: {edge['to']}")

print(f"PASS: {len(entries)} atlas records, {len(nodes)} knowledge nodes, {len(graph.get('edges', []))} relations")
