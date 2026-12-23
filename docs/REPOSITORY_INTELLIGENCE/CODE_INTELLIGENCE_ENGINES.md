# Code Intelligence Engines — Reverse Engineering and EKTA Integration

**Document ID:** EKTA-RI-ENG-0001  
**Version:** 0.1.0  
**Status:** RESEARCHED / INTEGRATION DECISION PROPOSAL  
**Date:** 2026-12-23  
**Scope:** GitNexus, Codebase Memory MCP, and the adapter boundary into EKTA Repository Intelligence

## 1. Executive result

Two code-graph engines are materially relevant, but their commercial and runtime profiles differ:

| Criterion | GitNexus | Codebase Memory MCP |
|---|---|---|
| Upstream version observed | 1.6.12 | 0.13.0 |
| Implementation | TypeScript / Node.js + native Tree-sitter and LadybugDB | Native C backend + vendored Tree-sitter grammars |
| Graph store | LadybugDB | SQLite |
| MCP tool count | 19 (17 repository tools + 2 group tools) | 17 |
| Language coverage reported upstream | 18 providers + experimental R | 165 grammar directories |
| Client integrations | MCP, CLI, web UI, editor plugins | 48 agent/client surfaces |
| Deployment | Node CLI/MCP, browser WASM UI, HTTP bridge | Static native binary, daemon, MCP/CLI, optional local web UI |
| License | PolyForm Noncommercial 1.0.0 | MIT |
| Commercial EKTA use | BLOCKED without separate commercial grant | License-compatible candidate |
| Android/Termux | Node/native dependency compatibility NOT VERIFIED | Linux ARM64 portable binary exists; Android ABI NOT VERIFIED |

**Decision:** keep EKTA's own local analyzer and RINGFORGE as the canonical baseline. Evaluate Codebase Memory MCP first as an optional local sidecar for commercially usable graph analysis. Keep GitNexus as a noncommercial reference/evaluation candidate unless a commercial license is acquired. Do not bundle both graph engines into the default runtime.

## 2. GitNexus reverse-engineering model

### 2.1 Architecture

GitNexus separates expensive indexing from query execution. Its native CLI/MCP mode and browser UI share graph concepts but use different storage and parser drivers.

- CLI + MCP: Node.js runtime, native Tree-sitter bindings, LadybugDB persistent storage under a local .gitnexus index.
- Web UI: React/Vite, Tree-sitter WASM and LadybugDB WASM or an HTTP bridge to a locally indexed server.
- Bridge: gitnexus serve exposes an HTTP/SSE bridge for the web UI to browse CLI-indexed repositories.
- MCP: stdio server with repository policy, tools, URI resources and prompt workflows.
- Multi-repository groups: federated repository indexes plus a group.yaml contract manifest and a bridge database for cross-repository relationships.

### 2.2 Indexing data flow

~~~mermaid
flowchart TD
  A["Repository checkout + revision pin"] --> B["File scan (.gitignore / .gitnexusignore)"]
  B --> C["Chunked worker pool"]
  C --> D["Tree-sitter AST + query captures"]
  D --> E["Symbols / definitions / imports / calls"]
  E --> F["Import and scope resolution"]
  F --> G["Call resolution + inheritance / MRO"]
  G --> H["Framework routes / entry-point scoring"]
  H --> I["Optional PDG / taint analysis"]
  I --> J["Leiden communities + process traces"]
  J --> K["In-memory KnowledgeGraph"]
  K --> L["CSV staging + LadybugDB bulk load"]
  L --> M["BM25 / full-text indexes"]
  L --> N["Optional semantic embeddings"]
  M --> O["MCP / CLI / Web UI query"]
  N --> O
  O --> P["Evidence normalization in EKTA"]
~~~

The documented pipeline uses parallel parsing workers, content-addressed parse caching, S-expression Tree-sitter queries, cross-file import resolution, tiered call resolution, inheritance/MRO processing, framework detection, entry-point scoring and graph analytics. It separates index construction from query-time retrieval.

### 2.3 Graph and retrieval model

The engine builds code entities and relationships rather than treating source as unstructured text. Its graph can represent functions, classes, files, modules, imports, calls, inheritance, routes, execution processes and cross-repository contracts. Querying combines BM25/full-text search with optional semantic vector search. Graph traversal and process traces are used to answer questions such as:

- Which symbols call this function?
- What is the impact radius of a changed symbol?
- Which route or entry point reaches a particular code path?
- Which functional community contains this symbol?
- Which provider/consumer contracts connect two repositories?
- Which source paths support a generated explanation?

The exact edge vocabulary and confidence semantics must be taken from the pinned upstream graph schema before any import into EKTA. Never infer a verified call edge from generated prose.

### 2.4 MCP surface and mutation boundary

The current MCP reference lists 19 tools:

- Repository/query: list_repos, query, context, impact, trace, detect_changes, check, cypher, route_map, tool_map, shape_check, api_impact, explain, pdg_query, read_file, grep.
- Group and mutating tools: group_list is READ-only; rename is a conditional write; group_sync is a WRITE operation.

rename previews changes by default but can apply a refactor when dry_run=false and a plan token is supplied. group_sync updates group contract state. The CLI analyze command writes local graph data and by default may also generate AGENTS.md / CLAUDE.md context and agent integration assets. setup modifies client MCP configuration.

Safe evaluation policy:
1. Use a disposable worktree and a pinned commit.
2. Run analyze --index-only when only an index is required.
3. Do not run setup against a user's home directory.
4. Allow read/query tools only; deny rename apply and group_sync until separately approved.
5. Restrict repository access with the upstream allowlist/default-repository policy.
6. Keep source-content retention at the minimum level required.
7. Do not import its noncommercial code into a commercial EKTA distribution.

### 2.5 License and runtime constraints

The upstream license is PolyForm Noncommercial 1.0.0. It is not a suitable default dependency for a commercial product. A separate commercial grant is required before embedding, bundling or deploying it in revenue-generating EKTA workflows.

The CLI requires Node.js 22.18+ or 24.11+ and native dependencies. A supported Linux ARM64 build does not prove Android/Termux compatibility. The Redmi/Termux target must be tested separately for Node ABI, native Tree-sitter and LadybugDB binaries before considering deployment.

## 3. Codebase Memory MCP reverse-engineering model

### 3.1 Architecture

Codebase Memory MCP uses a native C backend with vendored Tree-sitter grammars and a SQLite graph store. It provides a daemon, MCP JSON-RPC server, CLI, local HTTP/UI layer and client-integration installer. The current upstream README reports 165 grammar directories and 48 agent/client integration surfaces. The v0.13.0 release reports 17 MCP tools.

Its main pipeline is:

1. File discovery with .gitignore, .cbmignore and symlink handling.
2. Structural parsing and declaration extraction.
3. Definition, call, HTTP/API, configuration and test relationship passes.
4. Graph persistence and traversal in SQLite.
5. Structural, BM25 and semantic search.
6. MCP tools and optional local graph UI.
7. Git-diff mapping to affected symbols and change-aware test selection.

### 3.2 MCP tool contract

The upstream README lists 17 tools:

| Tool | Purpose | Default policy |
|---|---|---|
| index_repository | Build/update a project graph; supports daemon async and status | WRITE / explicit indexing approval |
| list_projects | Enumerate indexed projects | READ |
| delete_project | Delete project graph and ADR sidecar | DENY by default |
| index_status | Inspect graph freshness/status | READ |
| check_index_coverage | Check indexed paths and recorded gaps | READ |
| search_graph | Structural, BM25 and semantic retrieval | READ |
| trace_path | Caller/callee, data-flow, cross-service, topology and deployment traces | READ |
| detect_changes | Map git diff to affected symbols and risk | READ |
| query_graph | Read-only graph query language | READ |
| get_graph_schema | Node/edge/property schema inspection | READ |
| compare_graphs | Compare indexed snapshots | READ |
| get_code_snippet | Retrieve source snippet by qualified symbol | READ |
| get_file_outline | Declaration outline and paging | READ |
| get_architecture | Languages, packages, routes, hotspots, clusters and ADR | READ |
| search_code | Text search within indexed files | READ |
| manage_adr | Read/update/set sections for ADR documents | READ by default; WRITE modes require approval |
| ingest_traces | Store observed execution paths under a run label | WRITE / approval required |

A clean check_index_coverage result means only that no recorded gap was found; it is not proof of completeness. For long-running indexes, the daemon's async mode is required to avoid MCP client timeouts. index_repository can register auto-sync watches during an active MCP session, subject to auto_watch.

### 3.3 Supply-chain and operational signals

The v0.13.0 release provides platform binaries, a Linux ARM64 portable archive (~50.2 MB), SHA-256 checksums, SLSA Level 3 provenance, Sigstore signing and a documented release scanning process. This is stronger supply-chain evidence than an unprovenanced package archive, but it does not replace EKTA's own verification of the exact downloaded bytes.

Android/Termux compatibility is not stated by the upstream project. A Linux ARM64 portable build is a candidate for testing, not a PASS for Android.

## 4. Comparative fit and integration decision

### 4.1 Strengths

| Workload | Preferred candidate | Reason |
|---|---|---|
| Commercial local code graph | Codebase Memory MCP | MIT, native binary, broad grammar coverage, graph queries and 48 client integrations |
| High-resolution call/process graph and PDG | GitNexus (license-gated) | Detailed call resolution, process tracing, graph communities, optional PDG/taint and multi-repo contracts |
| Low-footprint repository digest | EKTA local analyzer first; git2txt/ghdigest as benchmarks | Avoid duplicating an additional graph runtime |
| Generated architecture wiki | DeepWiki / Zread / RepoWiki as secondary evidence | Useful navigation and explanations, but not canonical source |
| Selective source acquisition | GitHub API / GitPick | Retrieve only selected paths and pin commit |
| Runtime browser evidence | Chrome DevTools MCP | Console/network/performance evidence separate from static graph analysis |
| Official API documentation | Algolia DocSearch MCP | Public docs search with cited source URLs |

### 4.2 Adapter boundary

Do not merge the native graph databases directly into EKTA. Each external engine must sit behind a versioned adapter:

~~~text
RepositorySnapshot
  -> AdapterRun
  -> NativeGraphSnapshot
  -> EvidenceNormalizer
  -> EKTA EvidenceRecord
  -> Typed KnowledgeGraphEdge
  -> Validated Output
~~~

Minimum normalized fields:
- source repository and full commit SHA;
- adapter ID/version and exact tool name;
- index generation and database snapshot identity;
- symbol/file locator and line range where available;
- relationship type and confidence as returned by the source engine;
- evidence class (STATIC_OBSERVATION, TEST_RESULT, RUNTIME_OBSERVATION, VENDOR_CLAIM);
- raw-output hash and artifact path;
- omissions, unresolved references, excluded files and coverage warnings.

External graphs remain derived indexes. EKTA's canonical evidence and graph contracts remain authoritative.

### 4.3 Proposed tool permission profiles

- RKA_READ: list, search, graph schema, trace, snippet, outline, architecture and compare.
- RKA_INDEX: create/update a local graph; requires explicit target path, pinned revision and resource budget.
- RKA_TRACE_WRITE: ingest observed runtime traces; requires run label and source provenance.
- RKA_ADR_WRITE: create/update ADR content; requires exact file and approval.
- RKA_DELETE: delete an indexed project/database; disabled by default and requires separate explicit approval.
- RKA_REFACTOR: apply code rename/refactor; preview-only until an approved patch is produced.

No broad "all tools" permission should be granted to a repository agent.

## 5. EKTA integration sequence

| Phase | Work | Exit evidence |
|---|---|---|
| 1 | Preserve current EKTA analyzer and benchmark corpus | Baseline report and fixture snapshots |
| 2 | Run Codebase Memory MCP in isolated Linux ARM64 environment | Binary checksum/provenance, startup, index, read-only MCP tests |
| 3 | Test Android/Termux compatibility separately | ABI, filesystem, process, SQLite and memory tests; no assumption from Linux ARM64 |
| 4 | Compare graph coverage against EKTA analyzer | Symbol/import/call/path coverage, false positives, unresolved edges, runtime and memory |
| 5 | Implement normalized read-only adapter | Contract tests, revision pinning, provenance and output hashes |
| 6 | Evaluate GitNexus only under noncommercial scope or separate commercial license | License approval plus benchmark report |
| 7 | Integrate selected adapter into Repository Platform/RINGFORGE | End-to-end evidence, approval gates, retry/partial-failure handling |

## 6. Status

- GitNexus upstream source and DeepWiki-generated architecture pages inspected: **PASS** (research only).
- Codebase Memory upstream README, MCP tool list, release and license inspected: **PASS** (research only).
- Commercial-use gate for GitNexus: **BLOCKED** pending separate license.
- Codebase Memory local installation: **NOT RUN**.
- Android/Termux compatibility: **NOT RUN**.
- External MCP connection from EKTA runtime: **NOT RUN**.
- Graph export/normalization into EKTA canonical graph: **NOT RUN**.
- Merge/publication: **NOT AUTHORIZED**.

## 7. References

- [GitNexus upstream](https://github.com/abhigyanpatwari/GitNexus)
- [GitNexus MCP reference](https://github.com/abhigyanpatwari/GitNexus/blob/main/docs/mcp-reference.md)
- [GitNexus architecture — DeepWiki](https://deepwiki.com/abhigyanpatwari/GitNexus/2-system-architecture)
- [GitNexus data flow — DeepWiki](https://deepwiki.com/abhigyanpatwari/GitNexus/2.6-data-flow-pipeline)
- [GitNexus MCP tools — DeepWiki](https://deepwiki.com/abhigyanpatwari/GitNexus/7-mcp-tools-and-resources)
- [GitNexus read-only policy — DeepWiki](https://deepwiki.com/abhigyanpatwari/GitNexus/7.4-repository-policy-and-read-only-safety)
- [GitNexus multi-repository groups — DeepWiki](https://deepwiki.com/abhigyanpatwari/GitNexus/11-multi-repo-groups-and-cross-repo-analysis)
- [Codebase Memory MCP upstream](https://github.com/DeusData/codebase-memory-mcp)
- [Codebase Memory MCP v0.13.0 release](https://github.com/DeusData/codebase-memory-mcp/releases/tag/v0.13.0)
