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
