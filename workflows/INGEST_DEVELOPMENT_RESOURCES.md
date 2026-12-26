# Development Resource Discovery and Acquisition Workflow

**Workflow ID:** ESIA-WF-DEVRES-0001  
**Status:** PROPOSED — METADATA DISCOVERY BASELINE  
**Owner:** ESIA + SOURCE/RAKE

## Procedure

1. Resolve exact platform surface; do not conflate consumer plan, API, cloud runtime and builder.
2. Enumerate gallery pages, filters and pagination. Save page count, cursor, timestamp and retrieval outcome.
3. Record template identity, canonical URL, owner, framework, deployment target and linked repository.
4. For repositories, pin default branch and commit SHA; inspect LICENSE, NOTICE, package manifests, build scripts and release metadata.
5. Record external services, required environment variables, database migrations, authentication providers and paid dependencies.
6. Route design assets to Design Resource Atlas; application identities to Application Atlas; software identities to ESIA; source archives to SOURCE/RAKE.
7. Use METADATA_ONLY unless acquisition is explicitly approved and technically supported.
8. Acquire source only through approved public Git/archive endpoints or user-authorized export. Never bypass access controls.
9. Validate archive path safety, symlinks, file count, expanded size, compression ratio, checksum and license notices before extraction.
10. Keep downloaded binaries, media and large archives outside ordinary Git history. Commit only metadata, provenance, hashes and bounded source files permitted by license.
11. Run dependency, secret, static, build, unit, integration, E2E, accessibility and RTL checks in an isolated environment.
12. Record evidence against the exact repository commit or export version.
13. Promote only after rights review, security review and acceptance checks.

## Required record fields

resource_id, title, source_platform, artifact_type, source_url, repository_url, commit_sha, version, frameworks, dependencies, license_expression, license_evidence_url, acquisition_mode, rights_status, evidence_state, canonical_owner, discovered_at, acquired_at, sha256, security_status, build_status, test_status, review_due.

Unknown fields remain null or NOT_EVALUATED; do not infer them.

## Safety and rights

- Public URL does not imply permission to mirror or commercially redistribute.
- Figma Community, fonts, icons, images, model weights, media and datasets require item-level rights checks.
- No secrets or personal account data in Git.
- No downloaded code is executed during discovery.
- Generated source is treated as untrusted until reviewed and tested.
- Hosted service access, paid API usage, project creation, publication and domain changes require explicit authorization.

## Run report

Report per platform: pages discovered, pages fetched, pagination completeness, candidates, repository matches, rights reviewed, acquired, hash verified, build tested, failed, blocked and not run. Distinguish gallery enumeration coverage from source acquisition coverage.
