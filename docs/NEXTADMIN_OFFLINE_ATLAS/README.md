# NextAdmin Offline Atlas

**Status:** RESEARCHED / IMPLEMENTATION SCAFFOLD  
**Source:** https://nextadmin.net/  
**MCP:** https://nextadmin.net/mcp  
**Snapshot date:** 2026-12-23

## Scope

Build an independent, offline-first Persian knowledge portal that models the public NextAdmin information architecture and supports authorized content ingestion through its public, read-only MCP interface. This is not a pixel-perfect redistribution of proprietary page text, images, brand assets, or paid material.

## Verified source inventory

| Surface | Observed inventory | Evidence / qualification |
|---|---:|---|
| Blog | 302 articles on /blog; MCP docs state 310 | Count mismatch; reconcile by paginated MCP enumeration |
| AI Engineering course | 542 lessons / 20 phases | Public course overview |
| Course duration | 686+ hours | Source-reported |
| Cheatsheets | 156 | Course overview |
| Manuals | 4 guides / 198 sections | Course overview |
| Learning paths | 13 | Course overview |
| Glossary | 2,500+ terms | Course overview |
| Interview bank | 542 scenarios/questions | Course overview |
| MCP tools | 13 read-only tools | MCP documentation |

The homepage HTML returned by one earlier crawl is stale and does not represent the current homepage. The current site is a software studio with Services, Products, Clients, Blog, AI Engineering course and MCP documentation.

## Verified upstream curriculum source

The course overview links the public repository `rohitg00/ai-engineering-from-scratch`. Repository metadata and the root `LICENSE` were inspected directly. The upstream project explicitly declares MIT and the license file grants redistribution subject to retaining copyright and permission notices.

- Upstream: https://github.com/rohitg00/ai-engineering-from-scratch
- Pinned commit: `33726353c8f555baa3bc2800ae3e5a920983af5a`
- Pinned in EKTA as a Git submodule: `sources/repos/ai-engineering-from-scratch`
- Snapshot inventory: 28,260 Git tree entries; 4,044 phase files, 6,797 manuals files, 2,681 project files, 1,895 certification files, 1,761 site files, 1,040 landscape files, 943 interview files, 711 practice files and 314 cheatsheet files (Git tree inventory, not all lesson counts).
- Upstream root README states 542 lessons, 20 phases, five implementation languages (Python, TypeScript, Rust, Julia, Go).
- Upstream `i18n/fa/README.md` exists, but phase lesson documents observed in the pinned tree are English (`docs/en.md`). Do not label all lesson text as Persian without verifying the actual localized corpus.
- The submodule is pinned to a commit for reproducibility. Updating it requires a reviewed source-diff, license check and manifest refresh.

The source repository is MIT-licensed. Preserve its `LICENSE` and copyright notice in any redistributed copies. The NextAdmin website's Persian translation/adaptation and other site materials must be assessed separately; the upstream MIT grant does not automatically license NextAdmin branding, article content, client assets or unrelated website material.

## Operational runbook

See [IMPORT_PIPELINE.md](./IMPORT_PIPELINE.md) for submodule acquisition, live MCP schema discovery, pagination strategy, normalized record contract and execution status. See [SITE_CONTENT_INVENTORY.md](./SITE_CONTENT_INVENTORY.md) for the extracted public page and content inventory.

## Repository placement

- `apps/nextadmin-offline/`: static PWA shell, browser UI, local search and offline cache.
- `docs/NEXTADMIN_OFFLINE_ATLAS/`: research, sitemap, MCP contract, provenance and ingestion specifications.
- `data/nextadmin/` (future): normalized, license-tagged, content-addressed records and import manifests.

No existing EKTA subsystem is replaced. This app is additive and isolated.

## Information architecture

1. Studio: Home, Services, Products, Clients, Contact.
2. Blog: Search, category index, paginated article catalog, article detail.
3. AI Engineering: Course overview, 20 phases, lesson index/detail, glossary, cheatsheets, manuals, learning paths, interviews.
4. MCP: connection instructions, tool/resource/prompt reference, security and limits.
5. Offline: local catalog, reading queue, bookmarks, learning progress, export/import and cache status.

## Content rights and attribution

- The course overview identifies the Persian course as a translation/adaptation of *AI Engineering from Scratch* by Rohit Ghumare under MIT. Preserve the upstream copyright and MIT license text with any imported course content; verify the exact license file and translation attribution before redistribution.
- Blog article bodies, studio copy, brand assets, client marks, project screenshots and other media are not assumed to be openly licensed. Store metadata, URLs, source excerpts within lawful limits, and independently authored summaries unless explicit reuse rights are documented.
- Third-party manuals and linked materials retain their own licenses. Do not mirror binaries, proprietary assets, or restricted content.
- Public availability is not a license grant.

## Import architecture

1. Discover MCP endpoint and protocol version.
2. Enumerate categories, articles, phases, lessons and side resources using pagination.
3. Fetch each permitted record using the corresponding read-only getter and continue until no nextOffset remains.
4. Normalize to UTF-8 Markdown / JSON; strip volatile HTML and preserve code blocks.
5. Attach canonical URL, source ID, retrieved timestamp, license, attribution, language, content hash and MCP tool provenance.
6. Deduplicate by stable source ID and SHA-256; never overwrite a changed source silently.
7. Generate search indexes and offline asset manifests.
8. Validate record counts, links, schema, hash stability and license gates before packaging.

## Acceptance criteria

- PWA shell loads without network after first install.
- Persian RTL layout and keyboard-accessible navigation.
- Search works against locally indexed catalog data.
- Course progress and bookmarks persist locally.
- Source records retain URL, provenance, license state and content hash.
- MCP importer handles pagination, retries, rate limits and partial failures.
- Blog body ingestion remains blocked until reuse rights are confirmed.
- No secret, session token or credential is stored in the static app.

## Current limitations

This initial commit contains a navigation prototype and source inventory, not the complete content archive. The live MCP endpoint has been documented but its full tool-by-tool export has not yet been executed. Full parity, visual QA, browser E2E, offline bundle size and content reconciliation remain NOT RUN.
