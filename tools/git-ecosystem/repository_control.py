#!/usr/bin/env python3
"""Safe GitHub repository lifecycle control using the authenticated GitHub CLI.

Read-only commands are available by default. Mutations require --apply.
Repository deletion additionally requires an independently verified backup report,
--enable-destructive, and an exact typed repository name.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

OWNER_RE = re.compile(r"^[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})$")
REPO_RE = re.compile(r"^[A-Za-z0-9_.-]{1,100}$")


class ControlError(Exception):
    pass


def parse_full_name(value: str) -> tuple[str, str]:
    parts = value.split("/")
    if len(parts) != 2 or not OWNER_RE.fullmatch(parts[0]) or not REPO_RE.fullmatch(parts[1]):
        raise ControlError("Repository must use a valid owner/name form.")
    return parts[0], parts[1]


def validate_backup_report(path: Path, repository: str) -> dict[str, Any]:
    try:
        report = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ControlError(f"Cannot read backup verification report: {exc}") from exc
    if not isinstance(report, dict):
        raise ControlError("Backup verification report must be a JSON object.")
    required = {
        "repository": repository,
        "backup_status": "verified",
        "restore_test": "pass",
        "sha256_verified": True,
        "lfs_verified": True,
        "metadata_export_complete": True,
        "owner_approval": True,
    }
    mismatches = [key for key, expected in required.items() if report.get(key) != expected]
    if mismatches:
        raise ControlError("Backup report does not satisfy deletion gate: " + ", ".join(mismatches))
    return report


def verify_backup_signature(report_path: Path, signature_path: Path, public_key_path: Path) -> None:
    for candidate in (report_path, signature_path, public_key_path):
        if not candidate.is_file():
            raise ControlError(f"Required backup attestation file is missing: {candidate}")
    try:
        result = subprocess.run(
            ["openssl", "dgst", "-sha256", "-verify", str(public_key_path),
             "-signature", str(signature_path), str(report_path)],
            check=False, text=True, capture_output=True,
        )
    except FileNotFoundError as exc:
        raise ControlError("OpenSSL is required to verify the backup report signature.") from exc
    if result.returncode != 0 or "Verified OK" not in result.stdout:
        raise ControlError("Backup verification signature is invalid or untrusted.")


def run_gh(args: list[str], *, capture: bool = True) -> str:
    command = ["gh", "api", *args]
    try:
        result = subprocess.run(command, check=False, text=True, capture_output=capture)
    except FileNotFoundError as exc:
        raise ControlError("GitHub CLI (gh) is not installed or not on PATH.") from exc
    if result.returncode:
        detail = (result.stderr or result.stdout or "GitHub CLI request failed").strip()
        raise ControlError(detail)
    return result.stdout.strip() if capture else ""


def list_repositories(owner: str, organization: bool = False) -> Any:
    if not OWNER_RE.fullmatch(owner):
        raise ControlError("Invalid owner login.")
    endpoint = f"/orgs/{owner}/repos?per_page=100&type=all" if organization else f"/users/{owner}/repos?per_page=100&type=all"
    raw = run_gh(["--paginate", "--slurp", endpoint])
    try:
        pages = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise ControlError("GitHub CLI returned invalid JSON.") from exc
    if isinstance(pages, list):
        if all(isinstance(page, list) for page in pages):
            return [item for page in pages for item in page]
        return pages
    raise ControlError("Unexpected repository-list response. Check gh pagination output.")


def inspect_repository(full_name: str) -> Any:
    owner, name = parse_full_name(full_name)
    return json.loads(run_gh([f"/repos/{owner}/{name}"]))


def create_repository(owner: str, name: str, description: str, visibility: str, apply: bool, organization: bool) -> None:
    if not OWNER_RE.fullmatch(owner) or not REPO_RE.fullmatch(name):
        raise ControlError("Invalid owner or repository name.")
    if visibility not in {"private", "public", "internal"}:
        raise ControlError("Visibility must be private, public, or internal.")
    if visibility == "internal" and not organization:
        raise ControlError("Internal visibility is available only for organization repositories.")
    if not organization:
        authenticated = json.loads(run_gh(["/user"]))
        if authenticated.get("login", "").casefold() != owner.casefold():
            raise ControlError("For personal creation, --owner must match the authenticated GitHub user.")
    endpoint = f"/orgs/{owner}/repos" if organization else "/user/repos"
    fields = ["--method", "POST", endpoint, "-f", f"name={name}", "-f", f"description={description}"]
    fields += ["-F", f"private={'true' if visibility == 'private' else 'false'}"]
    if visibility == "internal":
        fields += ["-f", "visibility=internal"]
    if not apply:
        print("DRY RUN: gh api " + " ".join(fields))
        return
    response = json.loads(run_gh(fields))
    print(f"CREATED: {response.get('full_name', owner + '/' + name)}")
    if response.get("html_url"):
        print(response["html_url"])


def delete_repository(full_name: str, confirmation: str, report_path: Path,
                      signature_path: Path, public_key_path: Path,
                      enable_destructive: bool, apply: bool) -> None:
    owner, name = parse_full_name(full_name)
    if not enable_destructive:
        raise ControlError("Deletion is disabled. Pass --enable-destructive only after reviewing the backup gate.")
    if confirmation != full_name:
        raise ControlError("--confirm-repository must exactly match owner/name.")
    validate_backup_report(report_path, full_name)
    verify_backup_signature(report_path, signature_path, public_key_path)
    if not apply:
        print(f"DRY RUN: would delete {full_name}; backup report gate satisfied.")
        return
    run_gh(["--method", "DELETE", f"/repos/{owner}/{name}"])
    print(f"DELETED: {full_name}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="EKTA GitHub repository lifecycle controller")
    sub = parser.add_subparsers(dest="command", required=True)

    listing = sub.add_parser("list", help="List repositories for an owner")
    listing.add_argument("--owner", default="metsam-mastem")
    listing.add_argument("--organization", action="store_true", help="List repositories owned by an organization")

    inspect = sub.add_parser("inspect", help="Read repository metadata")
    inspect.add_argument("repository")

    create = sub.add_parser("create", help="Create a repository")
    create.add_argument("--owner", default="metsam-mastem")
    create.add_argument("--name", required=True)
    create.add_argument("--description", default="")
    create.add_argument("--visibility", choices=("private", "public", "internal"), default="private")
    create.add_argument("--organization", action="store_true", help="Create under the named organization instead of the authenticated user")
    create.add_argument("--apply", action="store_true", help="Perform the API mutation; otherwise dry-run")

    delete = sub.add_parser("delete", help="Delete a repository (strongly gated)")
    delete.add_argument("repository")
    delete.add_argument("--confirm-repository", required=True)
    delete.add_argument("--backup-verification", type=Path, required=True)
    delete.add_argument("--backup-signature", type=Path, required=True)
    delete.add_argument("--trusted-public-key", type=Path, required=True)
    delete.add_argument("--enable-destructive", action="store_true")
    delete.add_argument("--apply", action="store_true", help="Perform deletion; otherwise dry-run")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if args.command == "list":
            print(json.dumps(list_repositories(args.owner, args.organization), indent=2))
        elif args.command == "inspect":
            print(json.dumps(inspect_repository(args.repository), indent=2))
        elif args.command == "create":
            create_repository(args.owner, args.name, args.description, args.visibility, args.apply, args.organization)
        elif args.command == "delete":
            delete_repository(args.repository, args.confirm_repository, args.backup_verification,
                              args.backup_signature, args.trusted_public_key,
                              args.enable_destructive, args.apply)
        return 0
    except (ControlError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
