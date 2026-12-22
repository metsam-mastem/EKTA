#!/usr/bin/env python3
"""Validate the ECP 2.0 request contract and Agent Skill package."""
from __future__ import annotations
import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any
import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
ECP_DIR = ROOT / "docs" / "HUMAN_AI_COLLABORATION" / "ECP_2.0"
REQUEST_SCHEMA = ECP_DIR / "REQUEST_CONTRACT.schema.json"
AGENT_TASK_SCHEMA = ROOT / "schemas" / "agent-task.schema.json"
SKILL_FILE = ROOT / ".agents" / "skills" / "ekta-collaboration-protocol" / "SKILL.md"
STATUS_TO_AGENT_TASK = {"PLANNED": "PLANNED", "AWAITING_APPROVAL": "PROPOSED", "RUNNING": "RUNNING", "PASS": "PASS", "FAIL": "FAIL", "NOT RUN": "NOT_RUN", "BLOCKED": "BLOCKED"}

def map_status(status: str) -> str:
    """Project ECP display states onto canonical Agent Task status vocabulary."""
    try:
        return STATUS_TO_AGENT_TASK[status]
    except KeyError as exc:
        raise ValueError(f"Unsupported ECP status: {status}") from exc

def validate_request_schema(schema_path: Path = REQUEST_SCHEMA) -> list[str]:
    errors: list[str] = []
    try:
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
    except Exception as exc:
        return [f"request schema could not be loaded or validated: {exc}"]
    if not AGENT_TASK_SCHEMA.is_file():
        return [f"canonical Agent Task schema missing: {AGENT_TASK_SCHEMA.relative_to(ROOT)}"]
    try:
        agent_schema = json.loads(AGENT_TASK_SCHEMA.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(agent_schema)
    except Exception as exc:
        return [f"canonical Agent Task schema is invalid: {exc}"]
    ecp_statuses = set(schema.get("properties", {}).get("status", {}).get("enum", []))
    agent_statuses = set(agent_schema.get("properties", {}).get("status", {}).get("enum", []))
    for ecp_status, agent_status in STATUS_TO_AGENT_TASK.items():
        if ecp_status not in ecp_statuses:
            errors.append(f"ECP status missing from request schema: {ecp_status}")
        if agent_status not in agent_statuses:
            errors.append(f"mapped status missing from Agent Task schema: {agent_status}")
    return errors

def validate_skill(skill_path: Path = SKILL_FILE, root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    try:
        content = skill_path.read_text(encoding="utf-8")
    except OSError as exc:
        return [f"Agent Skill cannot be read: {exc}"]
    match = re.match(r"^---\\s*\\n(.*?)\\n---\\s*\\n", content, flags=re.DOTALL)
    if not match:
        return ["Agent Skill must start with YAML frontmatter delimited by ---"]
    try:
        metadata: Any = yaml.safe_load(match.group(1))
    except yaml.YAMLError as exc:
        return [f"Agent Skill YAML frontmatter is invalid: {exc}"]
    if not isinstance(metadata, dict):
        return ["Agent Skill frontmatter must be a YAML mapping"]
    name, description = metadata.get("name"), metadata.get("description")
    expected_name = skill_path.parent.name
    if not isinstance(name, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
        errors.append("Agent Skill name must use lowercase letters, digits and single hyphens")
    elif name != expected_name:
        errors.append(f"Agent Skill name '{name}' does not match directory '{expected_name}'")
    if not isinstance(description, str) or not description.strip():
        errors.append("Agent Skill description must be a non-empty string")
    elif len(description) > 1024:
        errors.append("Agent Skill description exceeds 1024 characters")
    for heading in ("## Canonical references", "## Workflow", "## TEIR", "## Stop conditions"):
        if heading not in content:
            errors.append(f"Agent Skill missing required section: {heading}")
    refs = re.findall(r"^\\s*-\\s+`((?:docs|schemas|orchestration)/[^`]+)`", content, flags=re.MULTILINE)
    for reference in refs:
        if not (root / reference).is_file():
            errors.append(f"Agent Skill reference does not resolve: {reference}")
    return errors

def validate_all() -> list[str]:
    return validate_request_schema() + validate_skill()

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="emit machine-readable result")
    args = parser.parse_args()
    errors = validate_all()
    result = {"status": "FAIL" if errors else "PASS", "errors": errors}
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    elif errors:
        print("ECP validation: FAIL")
        for error in errors:
            print(f"- {error}")
    else:
        print("ECP validation: PASS")
        print("- Request and canonical Agent Task schemas are valid")
        print("- ECP status projection is complete")
        print("- Agent Skill metadata, sections and references are valid")
    return 1 if errors else 0

if __name__ == "__main__":
    sys.exit(main())
