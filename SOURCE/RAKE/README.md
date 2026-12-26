# EKTA RAKE — Resource Acquisition & Knowledge Engine

**ID:** EKTA-SOURCE-RAKE-0001  
**Version:** 0.1.0  
**Status:** implementation slice; CI and runtime integration pending  
**Authority:** SOURCE registry and acquisition policy.

## Purpose

RAKE is a manifest-driven control plane for resource acquisition and local archival. It plans jobs, acquires approved HTTP(S) resources, resumes interrupted transfers, deduplicates bytes by SHA-256, verifies integrity and explicitly extracts ZIP/TAR archives into new isolated destinations. The existing SOURCE/scripts/source_fetcher.py remains the specialized GitHub repository snapshot adapter; RAKE does not replace it. The AI Foundry model_fetch.py remains the model-weight adapter and retains its separate approval gate.

## Data flow

User command or batch manifest -> SOURCE registry and policy review -> RAKE planner -> explicit approval gate -> bounded sequential transfer -> SHA-256 content-addressed cache -> verification report -> explicit safe extraction -> EKTA taxonomy, provenance and knowledge-ingestion contracts.

## Storage layout

Default cache: ~/.cache/ekta/rake/

    blobs/sha256/<first-two-hex>/<sha256>
    staging/<resource-id>.part
    staging/<resource-id>.resume.json
    index.json
    reports/last-acquisition.json

Git stores manifests, schemas, provenance and reports. Large raw archives, model weights and datasets do not belong in ordinary Git history. Use configured Git LFS or an object store with verified restore. GitHub Actions artifacts are staging only and expire.

## CLI

    python SOURCE/scripts/resource_engine.py plan --manifest SOURCE/manifests/my-resources.json
    python SOURCE/scripts/resource_engine.py acquire --manifest SOURCE/manifests/my-resources.json
    python SOURCE/scripts/resource_engine.py acquire --manifest SOURCE/manifests/my-resources.json --rate-limit-bps 262144
    python SOURCE/scripts/resource_engine.py acquire --manifest SOURCE/manifests/my-resources.json --id resource-id
    python SOURCE/scripts/resource_engine.py verify
    python SOURCE/scripts/resource_engine.py extract ./archive.zip --destination ./workspace/extracted

Transfers are sequential by default. The optional rate limit is expressed in bytes/second and applies to each resource transfer; 262144 is 256 KiB/s. It controls transfer rate and congestion, but does not reduce the number of bytes billed by an operator. A partial .part file is resumed with HTTP Range and If-Range when supported; if the server does not honor Range, the transfer safely restarts. Completed objects are finalized atomically into the SHA-256 store. Identical bytes share one blob. The acquisition report separates payload bytes acquired from payload bytes reused from the local cache; this is a payload-level estimate of avoided repeat transfer, not a carrier billing statement or wire-overhead measurement.

## Manifest and approval

See SOURCE/schemas/resource-manifest.schema.json. Every resource has a stable ID, class, source URL, byte cap, taxonomy category/tags and explicit license review. An expected SHA-256 and immutable revision should be supplied whenever the upstream provides them. Acquisition is denied unless approved_for_local_acquisition=true, license_reviewed=true and license_review_note is non-empty. Redistribution is a separate permission and defaults to false. These fields are operator attestations, not legal determinations.

## Security

- Downloaded artifacts are data only; RAKE never installs or executes them.
- Streaming writes, per-resource byte caps and SHA-256 verification bound resource use.
- Cache index writes are atomic; partial transfers remain in staging.
- Archive extraction rejects traversal, absolute paths, links, special files, existing destinations and excessive file/byte counts.
- Extraction is explicit and preserves the original archive.
- Do not place tokens or credentials in manifests or URLs; use authenticated provider adapters.

## Integration status

| Capability | State |
|---|---|
| Generic HTTP(S) acquisition | Implemented; CI pending |
| HTTP Range resume | Implemented; server-dependent |
| SHA-256 content-addressed deduplication | Implemented |
| Per-resource transfer rate limiting | Implemented in this change; CI pending |
| Explicit license-review gate | Implemented |
| Safe ZIP/TAR extraction | Implemented; CI pending |
| GitHub source snapshots | Reuse SOURCE/scripts/source_fetcher.py |
| Hugging Face model weights | Reuse tools/ai_foundry/model_fetch.py |
| DVC, ORAS, Dropbox and Git LFS backends | Not implemented |
| Knowledge graph and taxonomy ingestion | Integration pending |
| UI and natural-language command router | CLI only |

## License-unresolved source review queue — 2026-12-26

Two Vercel repositories were added to the isolated `license-review` profile: `vercel/platforms` (7,330 KiB) and `vercel-labs/mcp-apps-nextjs-starter` (202 KiB). GitHub API metadata reports `NOASSERTION`; no root LICENSE file was present at the pinned revisions. Local archival is authorized for inspection only; no redistribution, product incorporation or public mirroring is approved. Acquisition must preserve the exact pinned commits and record archive SHA-256. The profile is isolated from all ordinary source portfolios.

## Existing acquisition inventory — 2026-12-20

The SOURCE acquisition ledger reports 50/50 curated repository snapshots, 3.138 GiB of source archive bytes and 11 batches, including the corrected Ardour Git-worktree snapshot. The ledger records GitHub Actions artifact storage with temporary 30-day retention. This is not a durable offline vault. Preserve artifacts before expiry and migrate them to a configured durable backend with checksum verification and restore evidence.

The remaining resource classes in PDF_RESOURCE_REGISTER.md are separate queues: toolchains, package dependency closures, model weights, technical documents, knowledge datasets, device-service tools, reverse-engineering tools and automation stack. Their presence in the register does not mean they have been downloaded.

## Validation

    PYTHONPATH=SOURCE/scripts python -m unittest SOURCE/scripts/tests/test_resource_engine.py -v
    PYTHONPATH=SOURCE/scripts python -m unittest discover -s SOURCE/scripts/tests -v
    python -m json.tool SOURCE/schemas/resource-manifest.schema.json
