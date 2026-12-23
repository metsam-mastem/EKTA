from __future__ import annotations

import argparse
import json
import re
from datetime import date, timedelta
from pathlib import Path

VALIDATION_STATES = {"PASS", "FAIL", "NOT_RUN", "BLOCKED", "PARTIAL"}
SHA = re.compile(r"^[0-9a-f]{40}$")
VERSION = re.compile(r"^[0-9]+\.[0-9]+\.[0-9]+$")


def validate_registry(registry_path: Path, repo_root: Path, today: date):
    errors = []
    warnings = []
    try:
        data = json.loads(registry_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        return [f"cannot read registry: {exc}"], []
    if not isinstance(data, dict):
        return ["registry root must be a JSON object"], []
    if data.get("schema_version") != 1:
        errors.append("schema_version must equal 1")
    policy_ref = data.get("policy_reference")
    if not isinstance(policy_ref, str) or not policy_ref.strip():
        errors.append("policy_reference must be a non-empty repository path")
    else:
        policy_path = (repo_root / policy_ref).resolve()
        if repo_root.resolve() not in policy_path.parents or not policy_path.is_file():
            errors.append(f"policy_reference is missing or outside repository: {policy_ref}")
    vocabulary = data.get("status_vocabulary")
    if not isinstance(vocabulary, list) or not vocabulary:
        errors.append("status_vocabulary must be a non-empty list")
        vocabulary = []
    elif not all(isinstance(value, str) and value for value in vocabulary):
        errors.append("status_vocabulary values must be non-empty strings")
        vocabulary = []
    elif len(vocabulary) != len(set(vocabulary)):
        errors.append("status_vocabulary contains duplicate values")
    docs = data.get("documents")
    if not isinstance(docs, list):
        return errors + ["documents must be a list"], warnings
    seen_ids = set()
    seen_paths = set()
    successor_links = []
    for index, item in enumerate(docs):
        label = f"documents[{index}]"
        if not isinstance(item, dict):
            errors.append(f"{label} must be an object")
            continue
        required = ("id", "path", "owner", "status", "version", "created_at", "reviewed_at", "review_interval_days", "validation", "successor")
        missing = [key for key in required if key not in item]
        if missing:
            errors.append(f"{label} missing fields: {', '.join(missing)}")
            continue
        doc_id, relpath = item["id"], item["path"]
        if not isinstance(doc_id, str) or not doc_id.strip():
            errors.append(f"{label}.id must be a non-empty string")
        elif not re.fullmatch(r"[A-Z0-9][A-Z0-9-]+", doc_id):
            errors.append(f"{label}.id must use uppercase canonical ID syntax")
        elif doc_id in seen_ids:
            errors.append(f"duplicate document id: {doc_id}")
        else:
            seen_ids.add(doc_id)
        if not isinstance(relpath, str) or not relpath.strip():
            errors.append(f"{label}.path must be a non-empty string")
            continue
        if relpath in seen_paths:
            errors.append(f"duplicate document path: {relpath}")
        seen_paths.add(relpath)
        target = (repo_root / relpath).resolve()
        root = repo_root.resolve()
        if root not in target.parents:
            errors.append(f"{label}.path escapes repository root: {relpath}")
        elif not target.is_file():
            errors.append(f"{label}.path does not exist: {relpath}")
        for key in ("owner",):
            if not isinstance(item[key], str) or not item[key].strip():
                errors.append(f"{label}.{key} must be a non-empty string")
        if not isinstance(item["status"], str) or item["status"] not in vocabulary:
            errors.append(f"{label}.status is not in status_vocabulary: {item['status']}")
        if not isinstance(item["version"], str) or not VERSION.fullmatch(item["version"]):
            errors.append(f"{label}.version must use MAJOR.MINOR.PATCH")
        parsed = {}
        try:
            parsed["created_at"] = date.fromisoformat(item["created_at"])
        except (TypeError, ValueError):
            errors.append(f"{label}.created_at must be an ISO date")
        if item["reviewed_at"] is None:
            warnings.append(f"{label} has not been reviewed")
        else:
            try:
                parsed["reviewed_at"] = date.fromisoformat(item["reviewed_at"])
            except (TypeError, ValueError):
                errors.append(f"{label}.reviewed_at must be an ISO date or null")
        interval = item["review_interval_days"]
        if not isinstance(interval, int) or isinstance(interval, bool) or interval < 1:
            errors.append(f"{label}.review_interval_days must be a positive integer")
        elif "reviewed_at" in parsed:
            due = parsed["reviewed_at"] + timedelta(days=interval)
            if due < today:
                warnings.append(f"{label} review overdue since {due.isoformat()}")
        if "created_at" in parsed and "reviewed_at" in parsed and parsed["reviewed_at"] < parsed["created_at"]:
            errors.append(f"{label}.reviewed_at cannot precede created_at")
        validation = item["validation"]
        if not isinstance(validation, dict) or not isinstance(validation.get("status"), str) or validation.get("status") not in VALIDATION_STATES:
            errors.append(f"{label}.validation.status is invalid")
        elif item["status"] == "VALIDATED":
            if validation.get("status") != "PASS" or not isinstance(validation.get("commit_sha"), str) or not SHA.fullmatch(validation["commit_sha"]):
                errors.append(f"{label} marked VALIDATED requires PASS and an exact 40-character commit_sha")
        if item["status"] == "SUPERSEDED":
            if not (isinstance(item["successor"], str) and item["successor"].strip()):
                errors.append(f"{label} marked SUPERSEDED requires successor")
            else:
                successor_links.append((label, item["successor"]))
    for label, successor in successor_links:
        if successor not in seen_ids:
            errors.append(f"{label} successor does not reference a registered document: {successor}")
    return errors, warnings


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate EKTA document lifecycle metadata (read-only)")
    parser.add_argument("--registry", type=Path, default=Path(__file__).with_name("document-registry.json"))
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--today", type=date.fromisoformat, default=date.today())
    args = parser.parse_args()
    errors, warnings = validate_registry(args.registry, args.root, args.today)
    for warning in warnings:
        print(f"WARNING DOCG101: {warning}")
    for error in errors:
        print(f"ERROR DOCG001: {error}")
    print(f"Document governance: {len(errors)} error(s), {len(warnings)} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
