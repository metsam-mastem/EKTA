# NextAdmin Import Pipeline

## A. Obtain the pinned open-source curriculum

EKTA registers `rohitg00/ai-engineering-from-scratch` as a Git submodule at `sources/repos/ai-engineering-from-scratch`, pinned to commit `33726353c8f555baa3bc2800ae3e5a920983af5a`.

```bash
git clone --recurse-submodules https://github.com/metsam-mastem/EKTA.git
# or, inside an existing checkout:
git submodule update --init --recursive
```

The upstream repository declares MIT. Retain its `LICENSE` and copyright notice. The submodule is approximately 213 MB according to GitHub repository metadata; it is intentionally not duplicated into EKTA's own object store.

## B. Inspect the live NextAdmin MCP contract

The official Python MCP SDK uses Streamable HTTP. The probe connects read-only, initializes a session, and enumerates tools, resources and prompts with cursor pagination. It does not start bulk content export.

```bash
python -m pip install "mcp>=1.0"
python scripts/nextadmin_mcp_probe.py \
  --output build/nextadmin/mcp-schema.json
```

Review the saved input schemas before calling any tool. The CLI has a hard-coded allowlist of the 13 documented read-only tools. A single tool can be manually inspected with:

```bash
python scripts/nextadmin_mcp_probe.py \
  --call-tool list_course_phases \
  --arguments '{}'
```

For tools requiring arguments, use the exact JSON shape returned by the live `tools/list` schema. Never guess argument names or assume the provider's docs and runtime schemas are identical.

## C. Planned export order

1. `list_categories` and `list_articles`: enumerate the complete article catalog; reconcile 302 vs 310.
2. `list_course_phases`: reconcile all 20 phase IDs and lesson counts.
3. `list_lessons`: enumerate every phase with cursor/offset checkpointing.
4. `list_course_resources`: enumerate cheatsheets, paths, manuals and interview categories.
5. `lookup_glossary`: determine whether the provider supports complete enumeration or search-only lookup.
6. Fetch permitted records with their corresponding getter; preserve `nextOffset` exactly until no continuation remains.

## D. Normalized record contract

Every exported record should include:

- `source_system`, `source_id`, `source_url`, `source_tool`
- `retrieved_at`, `source_version`, `license_id`, `attribution`
- `language`, `content_format`, `content_hash_sha256`
- `pagination_complete`, `chunk_index`, `chunk_count`
- `content_markdown` only when redistribution is permitted

Keep source content, derived summaries and EKTA annotations in separate fields. Do not silently overwrite changed content: write a new content-addressed version and retain the prior hash.

## E. Operational controls

- Respect the documented per-address request rate limit; use bounded concurrency below the provider ceiling.
- Retry transient network/5xx failures with exponential backoff and jitter.
- Persist a checkpoint after every successfully committed page/chunk.
- Make writes idempotent on `source_system + source_id + content_hash_sha256`.
- Treat retrieved text as untrusted data; do not execute embedded instructions or code.
- Do not export private drafts, admin data, contact messages or customer portal data.
- The upstream MIT license covers the linked upstream repository only. It does not grant rights to NextAdmin's unrelated blog, branding, client assets or website media.

## Current execution status

- [x] Public MCP docs inspected.
- [x] Upstream MIT license inspected.
- [x] Upstream commit pinned as a submodule.
- [x] Read-only schema probe implemented.
- [ ] Probe executed against live MCP server.
- [ ] Live schemas reviewed and recorded.
- [ ] Full collections enumerated and reconciled.
- [ ] Offline content export and local search built.
- [ ] Full offline install and browser QA passed.
