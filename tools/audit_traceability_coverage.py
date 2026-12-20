#!/usr/bin/env python3
"""Audit typed claim/source/evidence/link coverage at an exact EKTA Git revision."""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from collections import defaultdict
from pathlib import Path, PurePosixPath
from typing import Any

import jsonschema
import yaml

GENERATOR_VERSION = "0.1.0"
MANIFEST_PATH = "config/traceability-collections.yml"
MANIFEST_SCHEMA_PATH = "schemas/traceability-collections.schema.json"
REPORT_SCHEMA_PATH = "schemas/traceability-coverage-report.schema.json"
MATURE_CLAIM_STATUSES = {"VERIFIED", "IMPLEMENTED", "VALIDATED"}


class AuditError(RuntimeError):
    """Raised when an exact-revision traceability audit cannot safely proceed."""


def _git(root: Path, *args: str) -> bytes:
    try:
        result = subprocess.run(["git", *args], cwd=root, check=True, capture_output=True, timeout=60)
    except FileNotFoundError as exc:
        raise AuditError("Git executable is not available") from exc
    except subprocess.CalledProcessError as exc:
        detail = exc.stderr.decode("utf-8", errors="replace").strip()
        raise AuditError(detail or f"Git command failed: {' '.join(args)}") from exc
    except subprocess.TimeoutExpired as exc:
        raise AuditError(f"Git command timed out: {' '.join(args)}") from exc
    return result.stdout


def _safe_path(value: str) -> str:
    if not isinstance(value, str) or not value:
        raise ValueError("manifest path must be a non-empty string")
    path = PurePosixPath(value)
    if path.is_absolute() or ":" in value or "\\" in value or ".." in path.parts or "." in path.parts:
        raise ValueError(f"manifest path escapes or ambiguously addresses the repository: {value}")
    return path.as_posix()


def _read(root: Path, revision: str, relative: str) -> bytes:
    return _git(root, "show", f"{revision}:{_safe_path(relative)}")


def _json_at(root: Path, revision: str, relative: str) -> Any:
    try:
        return json.loads(_read(root, revision, relative).decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ValueError(f"invalid JSON at {relative}@{revision}: {exc}") from exc


def _schema_at(root: Path, revision: str, relative: str) -> dict[str, Any]:
    schema = _json_at(root, revision, relative)
    if not isinstance(schema, dict):
        raise ValueError(f"schema root must be an object: {relative}")
    jsonschema.Draft202012Validator.check_schema(schema)
    return schema


def _add(findings: list[dict[str, str]], code: str, severity: str, collection: str,
         subject: str = "", reference: str = "", detail: str = "") -> None:
    findings.append({
        "code": code, "severity": severity, "collection_id": collection,
        "subject_id": subject, "reference_id": reference, "detail": detail,
    })


def analyze_coverage(repo_root: Path, revision: str = "HEAD") -> dict[str, Any]:
    root = Path(repo_root).resolve()
    if not root.is_dir():
        raise ValueError(f"repository root is not a directory: {root}")
    try:
        resolved = _git(root, "rev-parse", "--verify", "--end-of-options", f"{revision}^{{commit}}").decode().strip()
        manifest = yaml.safe_load(_read(root, resolved, MANIFEST_PATH).decode("utf-8"))
        manifest_schema = _schema_at(root, resolved, MANIFEST_SCHEMA_PATH)
    except AuditError as exc:
        raise ValueError(str(exc)) from exc

    manifest_errors = list(jsonschema.Draft202012Validator(
        manifest_schema, format_checker=jsonschema.FormatChecker()
    ).iter_errors(manifest))
    if manifest_errors:
        raise ValueError("invalid collection manifest: " + "; ".join(e.message for e in manifest_errors))

    collection_ids = [item["collection_id"] for item in manifest["collections"]]
    record_types = [item["record_type"] for item in manifest["collections"]]
    if len(set(collection_ids)) != len(collection_ids) or len(set(record_types)) != len(record_types):
        raise ValueError("collection_id and record_type values must be unique in the manifest")

    findings: list[dict[str, str]] = []
    collection_reports: list[dict[str, Any]] = []
    by_type: dict[str, dict[str, dict[str, Any]]] = defaultdict(dict)
    id_owner: dict[str, str] = {}
    collection_status: dict[str, str] = {}
    valid_count = invalid_count = duplicate_count = legacy_count = 0

    for collection in manifest["collections"]:
        cid, record_type, status = collection["collection_id"], collection["record_type"], collection["status"]
        collection_status[record_type] = status
        schema_path = _safe_path(collection["schema_path"])
        schema = _schema_at(root, resolved, schema_path)
        legacy_paths: list[str] = []
        for raw in collection.get("legacy_reference_paths", []):
            path = _safe_path(raw)
            try:
                _read(root, resolved, path)
                legacy_paths.append(path)
                legacy_count += 1
            except AuditError:
                _add(findings, "LEGACY_REFERENCE_PATH_MISSING", "ERROR", cid, reference=path,
                     detail="Declared legacy reference is absent at the audited revision.")

        if status == "NOT_REGISTERED":
            _add(findings, "COLLECTION_NOT_REGISTERED", "WARNING", cid,
                 detail=f"Typed {record_type} collection is not registered; no canonical records are inferred.")
            collection_reports.append({
                "collection_id": cid, "record_type": record_type, "status": status,
                "record_count": 0, "valid_record_count": 0, "invalid_record_count": 0,
                "duplicate_id_count": 0, "legacy_reference_paths": legacy_paths,
            })
            continue

        collection_path = _safe_path(collection["path"])
        try:
            data = _json_at(root, resolved, collection_path)
        except (AuditError, ValueError) as exc:
            _add(findings, "COLLECTION_READ_ERROR", "ERROR", cid, reference=collection_path, detail=str(exc))
            collection_reports.append({
                "collection_id": cid, "record_type": record_type, "status": status,
                "record_count": 0, "valid_record_count": 0, "invalid_record_count": 0,
                "duplicate_id_count": 0, "legacy_reference_paths": legacy_paths,
            })
            continue

        records = data.get(collection["records_key"]) if isinstance(data, dict) else None
        if not isinstance(records, list):
            _add(findings, "RECORD_LIST_MISSING", "ERROR", cid, reference=collection_path,
                 detail=f"Expected an array at key {collection['records_key']!r}.")
            records = []

        validator = jsonschema.Draft202012Validator(schema, format_checker=jsonschema.FormatChecker())
        c_valid = c_invalid = c_duplicates = 0
        for index, record in enumerate(records):
            record_id = record.get(collection.get("id_field", "id"), "") if isinstance(record, dict) else ""
            errors = list(validator.iter_errors(record))
            if errors:
                c_invalid += 1
                invalid_count += 1
                _add(findings, "INVALID_RECORD", "ERROR", cid, str(record_id),
                     detail=f"Record index {index}: " + "; ".join(e.message for e in errors[:4]))
            else:
                c_valid += 1
                valid_count += 1
            if not isinstance(record_id, str) or not record_id:
                continue
            if record_id in id_owner:
                c_duplicates += 1
                duplicate_count += 1
                _add(findings, "DUPLICATE_RECORD_ID", "ERROR", cid, record_id, id_owner[record_id],
                     "Identifier is declared more than once across registered collections.")
                continue
            id_owner[record_id] = cid
            by_type[record_type][record_id] = record

        collection_reports.append({
            "collection_id": cid, "record_type": record_type, "status": status,
            "record_count": len(records), "valid_record_count": c_valid,
            "invalid_record_count": c_invalid, "duplicate_id_count": c_duplicates,
            "legacy_reference_paths": legacy_paths,
        })

    claims, sources = by_type.get("claim", {}), by_type.get("source", {})
    evidence, links = by_type.get("evidence", {}), by_type.get("traceability_link", {})
    unresolved_source = unresolved_claim = unresolved_evidence = unverifiable_evidence = 0
    reciprocal: set[tuple[str, str]] = set()
    orphan_sources = claims_without_evidence = mature_without_evidence = 0

    for claim_id, claim in sorted(claims.items()):
        source_ids = claim.get("source_ids", [])
        evidence_ids = claim.get("evidence_ids", [])
        if not isinstance(source_ids, list):
            source_ids = []
        if not isinstance(evidence_ids, list):
            evidence_ids = []
        if not evidence_ids:
            claims_without_evidence += 1
            if isinstance(claim.get("status"), str) and claim.get("status") in MATURE_CLAIM_STATUSES:
                mature_without_evidence += 1
                _add(findings, "MATURE_CLAIM_WITHOUT_EVIDENCE", "ERROR", "claims", claim_id,
                     detail="VERIFIED, IMPLEMENTED and VALIDATED claims require typed evidence.")
        for source_id in source_ids:
            if not isinstance(source_id, str):
                _add(findings, "INVALID_REFERENCE_VALUE", "ERROR", "claims", claim_id,
                     detail="source_ids entries must be strings.")
                continue
            if collection_status.get("source") != "REGISTERED":
                _add(findings, "SOURCE_REFERENCE_UNVERIFIABLE", "WARNING", "claims", claim_id, source_id,
                     "Source collection is not registered at this revision.")
            elif source_id not in sources:
                unresolved_source += 1
                _add(findings, "UNRESOLVED_SOURCE_REFERENCE", "ERROR", "claims", claim_id, source_id,
                     "Claim references a source ID absent from the registered source collection.")
            else:
                supported_claims = sources[source_id].get("claims_supported", [])
                if not isinstance(supported_claims, list):
                    supported_claims = []
                if claim_id not in supported_claims:
                    reciprocal.add((claim_id, source_id))
                    _add(findings, "SOURCE_CLAIM_RECIPROCAL_MISMATCH", "ERROR", "claims", claim_id, source_id,
                         "Source does not list the claim in claims_supported.")
        for evidence_id in evidence_ids:
            if not isinstance(evidence_id, str):
                _add(findings, "INVALID_REFERENCE_VALUE", "ERROR", "claims", claim_id,
                     detail="evidence_ids entries must be strings.")
                continue
            if collection_status.get("evidence") != "REGISTERED":
                unverifiable_evidence += 1
                _add(findings, "EVIDENCE_REFERENCE_UNVERIFIABLE", "WARNING", "claims", claim_id, evidence_id,
                     "Evidence ID exists in a claim but no canonical typed evidence collection is registered.")
            elif evidence_id not in evidence:
                unresolved_evidence += 1
                _add(findings, "UNRESOLVED_EVIDENCE_REFERENCE", "ERROR", "claims", claim_id, evidence_id,
                     "Claim references an evidence ID absent from the registered evidence collection.")

    for source_id, source in sorted(sources.items()):
        supported = source.get("claims_supported", [])
        if not isinstance(supported, list):
            supported = []
        resolved_claims = [claim_id for claim_id in supported if isinstance(claim_id, str) and claim_id in claims]
        if not resolved_claims:
            orphan_sources += 1
        for claim_id in supported:
            if not isinstance(claim_id, str):
                _add(findings, "INVALID_REFERENCE_VALUE", "ERROR", "sources", source_id,
                     detail="claims_supported entries must be strings.")
                continue
            if claim_id not in claims:
                unresolved_claim += 1
                _add(findings, "UNRESOLVED_CLAIM_REFERENCE", "ERROR", "sources", source_id, claim_id,
                     "Source lists a claim ID absent from the registered claim collection.")
            else:
                claim_sources = claims[claim_id].get("source_ids", [])
                if not isinstance(claim_sources, list):
                    claim_sources = []
                if source_id not in claim_sources:
                    reciprocal.add((claim_id, source_id))
                    _add(findings, "SOURCE_CLAIM_RECIPROCAL_MISMATCH", "ERROR", "sources", source_id, claim_id,
                         "Claim does not list the source in source_ids.")

    for link_id, link in sorted(links.items()):
        for field in ("source_id", "target_id"):
            endpoint = link.get(field, "")
            if not isinstance(endpoint, str) or endpoint not in id_owner:
                _add(findings, "UNVERIFIABLE_LINK_ENDPOINT", "WARNING", "traceability_links", link_id,
                     str(endpoint) if endpoint is not None else "",
                     f"{field} cannot be resolved through registered typed collections.")

    registered = sum(status == "REGISTERED" for status in collection_status.values())
    unregistered = sum(status == "NOT_REGISTERED" for status in collection_status.values())
    errors = sum(item["severity"] == "ERROR" for item in findings)
    warnings = sum(item["severity"] == "WARNING" for item in findings)
    status = "FAIL" if errors else ("PARTIAL" if unregistered or warnings else "PASS")
    summary = {
        "claim_count": len(claims), "source_count": len(sources), "evidence_count": len(evidence),
        "traceability_link_count": len(links), "registered_collection_count": registered,
        "unregistered_collection_count": unregistered, "valid_record_count": valid_count,
        "invalid_record_count": invalid_count, "duplicate_id_count": duplicate_count,
        "unresolved_source_reference_count": unresolved_source, "unresolved_claim_reference_count": unresolved_claim,
        "unresolved_evidence_reference_count": unresolved_evidence,
        "unverifiable_evidence_reference_count": unverifiable_evidence,
        "reciprocal_mismatch_count": len(reciprocal), "orphan_source_count": orphan_sources,
        "claims_without_evidence_count": claims_without_evidence,
        "mature_claims_without_evidence_count": mature_without_evidence,
        "legacy_reference_path_count": legacy_count, "error_count": errors, "warning_count": warnings,
    }
    limitations = [
        "Only collections declared in the revision-bound manifest are audited; this is not a repository-wide scan.",
        "Legacy evidence indexes are references only and are not promoted into typed EKTA-EVT records.",
        "A source record establishes provenance, not the truth of every associated claim.",
        "Evidence and traceability-link coverage remains PARTIAL while those typed collections are NOT_REGISTERED.",
        "The audit does not allocate IDs, edit records, infer truth or approve claim promotion.",
    ]
    findings.sort(key=lambda x: (x["severity"], x["code"], x["collection_id"], x["subject_id"], x["reference_id"]))
    collection_reports.sort(key=lambda x: x["collection_id"])
    return {
        "report_id": "YEE-TRACEABILITY-COVERAGE-0001", "generator_version": GENERATOR_VERSION,
        "source_revision": resolved, "status": status, "summary": summary,
        "collections": collection_reports, "findings": findings, "limitations": limitations,
    }


def render_markdown(report: dict[str, Any]) -> str:
    lines = [
        "# EKTA Traceability Coverage Report", "",
        f"- Revision: `{report['source_revision']}`", f"- Status: **{report['status']}**", "",
        "## Summary", "", "| Measure | Count |", "|---|---:|",
    ]
    lines.extend(f"| {key.replace('_', ' ').title()} | {value} |" for key, value in report["summary"].items())
    lines.extend(["", "## Collections", "", "| Collection | Type | Status | Records | Valid | Invalid |", "|---|---|---|---:|---:|---:|"])
    lines.extend(
        f"| {x['collection_id']} | {x['record_type']} | {x['status']} | {x['record_count']} | {x['valid_record_count']} | {x['invalid_record_count']} |"
        for x in report["collections"]
    )
    lines.extend(["", "## Findings", ""])
    lines.extend(
        f"- **{x['severity']} · {x['code']}** — {x['subject_id'] or '—'} → {x['reference_id'] or '—'}: {x['detail']}"
        for x in report["findings"]
    )
    if not report["findings"]:
        lines.append("No findings.")
    lines.extend(["", "## Limitations", ""])
    lines.extend(f"- {item}" for item in report["limitations"])
    return "\n".join(lines) + "\n"


def _safe_output(root: Path, output: Path) -> Path:
    build = root / "build"
    if build.is_symlink():
        raise ValueError("build output root must not be a symlink")
    resolved_build, resolved_output = build.resolve(), output.resolve()
    if resolved_output == resolved_build or resolved_build not in resolved_output.parents:
        raise ValueError("output must be inside repository-local build/")
    return resolved_output


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--revision", default="HEAD")
    parser.add_argument("--format", choices=("json", "markdown"), default="json")
    parser.add_argument("--output", type=Path, help="optional output under ignored build/")
    args = parser.parse_args()
    root = args.root.resolve()
    try:
        report = analyze_coverage(root, args.revision)
        schema = _schema_at(root, report["source_revision"], REPORT_SCHEMA_PATH)
        jsonschema.Draft202012Validator(schema, format_checker=jsonschema.FormatChecker()).validate(report)
        rendered = json.dumps(report, ensure_ascii=False, indent=2) + "\n" if args.format == "json" else render_markdown(report)
        if args.output:
            output = _safe_output(root, args.output if args.output.is_absolute() else root / args.output)
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_text(rendered, encoding="utf-8")
            print(f"Traceability coverage report written to {output}")
        else:
            sys.stdout.write(rendered)
        return 1 if report["status"] == "FAIL" else 0
    except (AuditError, ValueError, OSError, json.JSONDecodeError, yaml.YAMLError,
            jsonschema.SchemaError, jsonschema.ValidationError) as exc:
        print(f"Traceability coverage: FAIL: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
