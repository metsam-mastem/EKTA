# EKTA Repository Harvester

**Status:** IMPLEMENTED — discovery utility and scheduled read-only workflow.
**Scope:** GitHub repository discovery, metadata capture, deduplication and append-only snapshots.
**Ownership:** Extends the existing RAG source register and Software Intelligence Atlas; no competing canonical registry.

## Delivered

- 100 candidate repositories in [SOURCE_REGISTER.csv](SOURCE_REGISTER.csv).
- Dependency-free Python GitHub Search API harvester.
- Search packs for RAG, knowledge graphs, vector/lexical search, parsing, crawling, embeddings, evaluation, MCP and workflow orchestration.
- Stable identity, metadata capture, duplicate marking and JSON/CSV snapshots.
- Scheduled GitHub Actions workflow with downloadable artifacts.

## Completeness and safety

The 100 entries are a curated initial shortlist, not an exhaustive universe and not proof that every capability, license, release or security claim has been verified. GitHub search is ranked and rate-limited. Raw results are preserved and duplicates are marked, never silently dropped.

The harvester does **not** clone, vendor, mirror, install, execute or redistribute upstream code. It records metadata and links only. Source acquisition is a separate, license-aware and explicitly authorized workflow.

## Quick start

```bash
python tools/repository_harvester/harvest.py --output-dir artifacts/repository-harvest
```

Set GITHUB_TOKEN in the environment for authenticated API limits. Never commit credentials.

## Output

Each run creates a unique timestamped directory containing repositories.json, repositories.csv, raw-search-results.json and run-manifest.json. Existing snapshots are not overwritten. The manifest records warnings and partial failures.

## Review lifecycle

DISCOVERED → IDENTIFIED → METADATA_REVIEWED → CAPABILITY_REVIEWED → TESTED → FIELD_VALIDATED.

Archived, duplicate, stale or unsuitable projects remain recorded with a reason. Search rank, stars and README claims are not verification. Check exact upstream license and revision, releases, security posture, supported platforms and dependency footprint before adoption.

## Next stages

- Add release and commit freshness snapshots.
- Add source-level license and security evidence collection.
- Add fork/similarity detection without deleting candidates.
- Map approved records to canonical EKTA software IDs and typed graph edges.
- Connect the registry to lexical, vector and graph indexes.
- Add safe isolated SBOM/dependency inspection after separately authorized source acquisition.

## Acceptance

No upstream code is downloaded or executed; API failures are surfaced; records retain source query and canonical URL; duplicates are marked; snapshots are immutable; no project is called tested or approved solely because it appeared in search results.
