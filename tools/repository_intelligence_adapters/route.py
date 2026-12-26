#!/usr/bin/env python3
"""Plan safe repository-intelligence adapter routes without executing adapters."""
from __future__ import annotations

import argparse
import ipaddress
import json
import pathlib
import sys
from urllib.parse import urlsplit, urlunsplit

ROOT = pathlib.Path(__file__).resolve().parents[2]
DEFAULT_REGISTRY = ROOT / "config" / "repository-intelligence" / "external-adapter-registry.json"
TASKS = ("auto", "architecture", "digest", "wiki", "impact", "selective-acquisition", "runtime", "docs-search")
PRIVATE_SUFFIXES = (".localhost", ".local", ".internal", ".test", ".invalid")
INTERNAL_ADAPTERS = {
    "ekta.package_metadata_review", "ekta.artifact_hash_and_provenance",
    "ekta.dependency_tree_review", "ekta.isolated_sandbox_evaluation",
    "ekta.local_repository_intelligence", "ekta.source_path_verification",
    "ekta.sha256_manifest", "ekta.browser_independent_tests",
    "ekta.official_vendor_documentation", "ekta.official_documentation_fetch",
    "ekta.source_version_cross_check", "ekta.source_metadata_review",
    "ekta.official_repository_metadata", "ekta.manual_source_review",
    "ekta.source_identity_verification",
}


class InputRejected(ValueError):
    """Raised when an input URL is unsafe or malformed."""


def normalize_url(value: str) -> str:
    """Normalize HTTPS identity and reject embedded credentials/private literal hosts."""
    raw = value.strip()
    if not raw or any(ord(char) < 32 for char in raw):
        raise InputRejected("empty URL or control character")
    try:
        parts = urlsplit(raw)
        host = (parts.hostname or "").rstrip(".").lower()
        port = parts.port
    except ValueError as exc:
        raise InputRejected(f"malformed URL: {exc}") from exc
    if parts.scheme.lower() != "https":
        raise InputRejected("only HTTPS source URLs are accepted")
    if not host or parts.username is not None or parts.password is not None:
        raise InputRejected("URL must have a host and must not contain credentials")
    if host == "localhost" or host.endswith(PRIVATE_SUFFIXES):
        raise InputRejected("local or private-network hostnames are not accepted")
    try:
        address = ipaddress.ip_address(host)
    except ValueError:
        address = None
    if address and (address.is_private or address.is_loopback or address.is_link_local
                    or address.is_multicast or address.is_reserved or address.is_unspecified):
        raise InputRejected("private, loopback, link-local or reserved IP addresses are not accepted")
    if port not in (None, 443):
        raise InputRejected("non-standard HTTPS ports require manual review")
    # Query strings are intentionally dropped: they are not needed for source identity
    # and may carry tracking or authentication parameters.
    return urlunsplit(("https", host, parts.path or "/", "", ""))


def classify_url(url: str) -> dict:
    """Classify a normalized URL without making a network request."""
    parts = urlsplit(url)
    host = parts.hostname or ""
    segments = [segment for segment in parts.path.split("/") if segment]
    result = {"resource_type": "web_source", "provider": "unknown", "identity": None}
    if host == "github.com" and len(segments) >= 2:
        owner, repo = segments[0], segments[1].removesuffix(".git")
        result.update(provider="github", identity=f"{owner}/{repo}", resource_type="github_repository")
        if len(segments) >= 4 and segments[2] in {"blob", "tree"}:
            result["resource_type"] = "github_file_or_directory"
            result["revision"] = segments[3]
            result["path"] = "/".join(segments[4:])
        elif len(segments) >= 3 and segments[2] in {"issues", "pull", "pulls", "releases", "commit"}:
            result["resource_type"] = f"github_{segments[2]}"
    elif host == "raw.githubusercontent.com" and len(segments) >= 4:
        if len(segments) >= 6 and segments[2] == "refs" and segments[3] in {"heads", "tags"}:
            revision, file_path = segments[4], "/".join(segments[5:])
        else:
            revision, file_path = segments[2], "/".join(segments[3:])
        result.update(provider="github", identity="/".join(segments[:2]),
                      resource_type="github_raw_file", revision=revision, path=file_path)
    elif host in {"npmjs.com", "www.npmjs.com"} and len(segments) >= 2 and segments[0] == "package":
        result.update(provider="npm", identity="/".join(segments[1:]), resource_type="npm_package")
    elif host == "pypi.org" and len(segments) >= 2 and segments[0] == "project":
        result.update(provider="pypi", identity=segments[1], resource_type="pypi_package")
    elif host == "deepwiki.com":
        result.update(provider="deepwiki", resource_type="repository_wiki_service")
    elif host == "zread.ai" or host.endswith(".zread.ai"):
        result.update(provider="zread", resource_type="repository_wiki_service")
    elif host == "gitmcp.io":
        result.update(provider="gitmcp", resource_type="repository_context_mcp")
        if len(segments) >= 2:
            result["identity"] = "/".join(segments[:2])
    elif host == "apify.com":
        result.update(provider="apify", resource_type="repository_processor_actor")
        result["identity"] = "/".join(segments[:2]) if len(segments) >= 2 else None
    elif host == "landscape.jimmysong.io" and len(segments) >= 2 and segments[0] == "projects":
        result.update(provider="ai_native_landscape", identity=segments[1], resource_type="ecosystem_catalog_entry")
    elif host == "docsearch.algolia.com" and len(segments) >= 5 and segments[:3] == ["mcp", "docs", "repo"]:
        result.update(provider="algolia_docsearch", identity="/".join(segments[3:5]), resource_type="documentation_repository_entry")
    elif host == "docsearch.algolia.com" or host == "mcp.algolia.com":
        result.update(provider="algolia_docsearch", resource_type="documentation_search_service")
    elif "docs" in segments or "documentation" in segments:
        result.update(provider="documentation", resource_type="technical_documentation")
    else:
        result["identity"] = host
    return result


def load_registry(path: pathlib.Path = DEFAULT_REGISTRY) -> set[str]:
    """Load registered adapter/package IDs and reject duplicate or malformed IDs."""
    payload = json.loads(path.read_text(encoding="utf-8"))
    ids = [item["id"] for item in payload.get("adapters", [])]
    ids.extend(item["id"] for item in payload.get("python_packages", []))
    if len(ids) != len(set(ids)):
        raise ValueError("external adapter registry contains duplicate IDs")
    return set(ids) | INTERNAL_ADAPTERS


def select_adapters(resource: dict, task: str) -> tuple[list[str], list[str], list[str]]:
    """Return canonical primary adapter IDs, cross-check IDs and approval gates."""
    kind = resource["resource_type"]
    provider = resource["provider"]
    gates: list[str] = []
    primary: list[str] = []
    secondary: list[str] = []

    if kind in {"npm_package", "pypi_package"}:
        primary = ["ekta.package_metadata_review", "ekta.artifact_hash_and_provenance"]
        secondary = ["ekta.dependency_tree_review", "ekta.isolated_sandbox_evaluation"]
        gates = ["NO_AUTOMATIC_INSTALL", "PIN_VERSION_AND_VERIFY_HASH"]
    elif kind == "repository_processor_actor":
        primary = ["rka.apify-gitmcp-actor"]
        secondary = ["ekta.local_repository_intelligence"]
        gates = ["PAID_ACTOR_APPROVAL", "ACTOR_TERMS_REVIEW", "PRIVATE_DATA_REVIEW"]
    elif kind == "repository_context_mcp":
        primary = ["rka.gitmcp"]
        secondary = ["ekta.local_repository_intelligence"]
        gates = ["REMOTE_MCP_TOOL_SCHEMA_REVIEW", "PUBLIC_REPOSITORY_ONLY"]
    elif kind == "repository_wiki_service":
        primary = ["rka.deepwiki" if provider == "deepwiki" else "rka.zread"]
        secondary = ["ekta.local_repository_intelligence", "ekta.source_path_verification"]
        gates = ["HOSTED_DATA_DISCLOSURE_REVIEW"]
    elif kind.startswith("github_"):
        if task in {"auto", "architecture", "digest", "wiki", "impact"}:
            primary = ["ekta.local_repository_intelligence"]
            secondary = ["rka.codebase-memory-mcp", "rka.deepwiki"]
        if task == "digest":
            secondary.extend(["rka.package.ghdigest", "rka.git2txt"])
        elif task == "wiki":
            secondary.extend(["rka.package.repowiki", "rka.zread"])
        elif task == "impact":
            secondary.append("rka.gitnexus")
            gates.append("GITNEXUS_NONCOMMERCIAL_LICENSE_GATE")
        elif task == "selective-acquisition":
            primary = ["rka.gitpick"]
            secondary = ["ekta.sha256_manifest"]
        elif task == "runtime":
            primary = ["rka.chrome-devtools-mcp"]
            secondary = ["ekta.browser_independent_tests"]
        elif task == "docs-search":
            primary = ["rka.algolia-docsearch-mcp"]
            secondary = ["ekta.official_vendor_documentation"]
        gates.extend(["SOURCE_REVISION_PIN", "READ_ONLY_ACQUISITION", "SECRET_EXCLUSION"])
    elif kind == "documentation_repository_entry":
        primary = ["rka.algolia-docsearch-mcp"]
        secondary = ["rka.git2txt", "ekta.source_version_cross_check"]
        gates = ["DOCSEARCH_ROUTE_CONNECTIVITY_NOT_VERIFIED", "SOURCE_REPOSITORY_CROSSCHECK"]
    elif kind == "ecosystem_catalog_entry":
        primary = ["ekta.source_metadata_review"]
        secondary = ["ekta.official_repository_metadata"]
        gates = ["LANDSCAPE_CLAIMS_CROSSCHECK_UPSTREAM"]
    elif kind == "technical_documentation":
        primary = ["rka.algolia-docsearch-mcp", "ekta.official_documentation_fetch"]
        secondary = ["ekta.source_version_cross_check"]
    else:
        primary = ["ekta.manual_source_review"]
        secondary = ["ekta.source_identity_verification"]
        gates = ["UNCLASSIFIED_SOURCE_REQUIRES_REVIEW"]

    if task == "runtime" and "rka.chrome-devtools-mcp" not in primary:
        primary.insert(0, "rka.chrome-devtools-mcp")
        gates.append("ISOLATED_BROWSER_PROFILE")
    if task == "docs-search" and "rka.algolia-docsearch-mcp" not in primary:
        primary.insert(0, "rka.algolia-docsearch-mcp")
    if "rka.gitnexus" in secondary:
        gates.extend(["GITNEXUS_NONCOMMERCIAL_LICENSE_GATE", "GITNEXUS_RENAME_MUTATION_DISABLED"])
    if "rka.codebase-memory-mcp" in secondary or "rka.codebase-memory-mcp" in primary:
        gates.append("CODEBASE_MEMORY_MUTATING_TOOLS_DISABLED_BY_DEFAULT")
    if "rka.gitpick" in primary:
        gates.extend(["DRY_RUN_REQUIRED", "NO_OVERWRITE"])
    if "rka.chrome-devtools-mcp" in primary:
        gates.extend(["ISOLATED_BROWSER_PROFILE", "BROWSER_SIDE_EFFECTS_APPROVAL"])
    return list(dict.fromkeys(primary)), list(dict.fromkeys(secondary)), list(dict.fromkeys(gates))


def build_plan(urls: list[str], task: str = "auto", registry_path: pathlib.Path = DEFAULT_REGISTRY) -> dict:
    if task not in TASKS:
        raise InputRejected(f"unsupported task: {task}")
    known_adapters = load_registry(registry_path)
    entries, seen, rejected = [], set(), []
    for value in urls:
        try:
            normalized = normalize_url(value)
            if normalized in seen:
                continue
            seen.add(normalized)
            resource = classify_url(normalized)
            selected_task = task
            if selected_task == "auto":
                if resource["resource_type"] in {"npm_package", "pypi_package"}:
                    selected_task = "package-review"
                elif resource["resource_type"] == "repository_processor_actor":
                    selected_task = "digest"
                elif resource["resource_type"] == "repository_context_mcp":
                    selected_task = "architecture"
                else:
                    selected_task = "architecture"
            primary, secondary, gates = select_adapters(resource, selected_task)
            unknown = sorted(set(primary + secondary) - known_adapters)
            entries.append({
                "input": value,
                "canonical_url": normalized,
                **resource,
                "task": selected_task,
                "primary_adapters": primary,
                "cross_check_adapters": secondary,
                "unregistered_adapter_ids": unknown,
                "approval_gates": gates,
                "execution_status": "PLANNED_NOT_EXECUTED"
            })
        except InputRejected as exc:
            rejected.append({"input": value, "status": "REJECTED", "reason": str(exc)})
    return {
        "schema_version": "1.0.0",
        "planner": "EKTA-RKA-ROUTER",
        "execution_status": "PLAN_ONLY",
        "source_count": len(entries),
        "rejected_count": len(rejected),
        "sources": entries,
        "rejected_inputs": rejected,
        "notice": "This command classifies inputs and plans adapter routes. It does not fetch, install, execute or upload source content."
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("urls", nargs="+", help="HTTPS URLs to classify and route")
    parser.add_argument("--task", choices=TASKS, default="auto")
    parser.add_argument("--output", help="Optional JSON output path; stdout is used by default")
    args = parser.parse_args(argv)
    plan = build_plan(args.urls, args.task)
    rendered = json.dumps(plan, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        destination = pathlib.Path(args.output)
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(rendered, encoding="utf-8")
    else:
        sys.stdout.write(rendered)
    return 1 if plan["rejected_count"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
