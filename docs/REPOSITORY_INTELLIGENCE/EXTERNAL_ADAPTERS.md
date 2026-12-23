# External Repository Intelligence Adapters

**Document ID:** EKTA-RI-EXT-0001  
**Version:** 0.1.0  
**Status:** RESEARCHED / INTEGRATION DESIGN  
**Date:** 2026-12-23  
**Parent subsystem:** `docs/REPOSITORY_INTELLIGENCE/`  
**Integration boundary:** Existing Repository Intelligence, Repository Harvester, Repository Platform and RINGFORGE

## 1. Purpose

This document registers external repository-analysis systems and Python/Node packages as optional adapters to EKTA's existing repository-intelligence pipeline. It does not establish a second repository crawler, a second canonical source registry, or a replacement for RINGFORGE.

The intended flow is:

1. Accept one or more URLs, repository identifiers, package names or local paths.
2. Normalize each input and identify its resource type.
3. Resolve immutable identity (repository commit, package version, document revision where available).
4. Select one or more adapters according to task, evidence coverage, privacy class, license and resource budget.
5. Acquire outputs without executing untrusted source code.
6. Normalize findings into EKTA evidence records and typed graph edges.
7. Compare external claims with local static analysis, manifests, tests and runtime evidence.
8. Generate a user-requested output from the whole relevant EKTA knowledge base, not only the submitted link.
9. Store only source references, provenance, reviewed findings and approved artifacts; keep transient raw outputs under ignored build/artifact storage.

## 2. Existing capabilities to reuse

| Existing EKTA component | Reuse contract |
|---|---|
| `tools/repo_intelligence.py` | Local bounded file inventory, Python AST/import analysis, digest and Mermaid outputs |
| `tools/repository_harvester/` | GitHub metadata discovery and metadata-only assessment |
| `docs/REPOSITORY_INTELLIGENCE/` | Canonical procedures, source references and evidence rules |
| `SOURCE/registry/` | Canonical resource registration and provenance |
| `apps/repository-platform/` | User-facing repository intake and navigation |
| `RINGFORGE` (PR #446) | Bounded recursive exploration, task closure and append-only execution journal |
| `SOURCE/scripts/source_fetcher.py` | Existing source acquisition policy and fetch implementation; inspect before extending |
| Existing knowledge graph / atlas registries | Canonical knowledge linking and discovery |

**Non-duplication rule:** an adapter may acquire or enrich evidence, but must not create a competing source registry, recursive traversal engine, repository identity model, or graph store.

## 3. Adapter catalog

The machine-readable record is `config/repository-intelligence/external-adapter-registry.json`.

| Adapter | Primary capability | Best EKTA use | Constraints / disposition |
|---|---|---|---|
| [GitNexus](https://github.com/abhigyanpatwari/GitNexus) | Tree-sitter parsing, symbol/call/dependency/execution-flow graph, 19 MCP tools, CLI and browser graph UI | Deep code-relationship analysis and impact reasoning | Version 1.6.12; Node 22.18+ / 24.11+; PolyForm Noncommercial 1.0.0. Commercial use blocked pending a separate license. Use `--index-only` to avoid default context-file writes. |
| [DeepWiki](https://deepwiki.com/) / [DeepWiki MCP](https://mcp.deepwiki.com/mcp) | Generated repository wiki; remote MCP tools `ask_question`, `read_wiki_structure`, `read_wiki_contents` | Fast architecture questions and wiki retrieval for public repositories | Public repo service; private repo indexing requires Devin account. Treat generated wiki as secondary evidence. |
| [Zread](https://zread.ai/) / [Zread CLI](https://github.com/ZreadAI/zread_cli) | AI-generated structured repository documentation and local reader; configurable LLM provider and document language | Alternative wiki/documentation engine | UI languages listed are English/Chinese; document language is configurable. Persian output quality depends on the selected model and is not independently guaranteed. Service/API terms and source license require review. |
| [GitMCP](https://gitmcp.io/docs) | Remote MCP server for public GitHub repository docs and code search; generic endpoint or repo-pinned endpoint | Read repository docs/code and fetch linked public documentation through MCP | No API key for public repositories according to provider docs. Not a clone/command execution service; use source revision and scope limits. |
| [Apify GitMCP Universal Repository Processor](https://apify.com/theguide/gitmcp-universal-repository-processor) | Community Actor that packages code/docs/issues/history into a ZIP, manifest and dataset; offers MCP-ready output | Batch knowledge-pack creation when a ZIP/JSON export is required | Community-maintained Actor, not an official Apify first-party product. Pay-per-event pricing shown as $500 / 1,000 processed repositories; API token required. Verify actor code, exact output schema, terms and data retention before use. |
| [GitPick](https://www.npmjs.com/package/gitpick) | Selective file/folder/branch/revision retrieval from GitHub, GitLab, Bitbucket and Codeberg; dry-run, interactive and recursive submodule options | Low-footprint, selective source acquisition; avoid full clones when only a subtree is needed | MIT, zero dependencies; v6.1.1. Use dry-run. `.gitpick.json` / `.jsonc` applies overwrite (`-o`) to all configured entries by default; avoid that mode on canonical EKTA paths. |
| [Codebase Memory MCP](https://github.com/DeusData/codebase-memory-mcp) | Local persistent code intelligence graph; Tree-sitter; 17 MCP tools, 165 languages, SQLite graph and change-aware test impact | Preferred first candidate for local-first, commercially usable code graph integration | MIT; v0.13.0; native C backend, static binary, 48 agent/client integration surfaces, SLSA 3 provenance. Linux ARM64 portable asset is ~50.2 MB; Android/Termux compatibility remains unverified. |
| [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) | Puppeteer browser automation, network/console inspection, screenshots and performance traces | Runtime/browser evidence for web repositories after static analysis | BSD-3-Clause in upstream LICENSE/package.json (the landscape page reports Apache-2.0, a metadata conflict). v1.17.0; Node `^20.19 || ^22.12 || >=23`. Use isolated browser profiles. Not a source-code graph engine. |
| [Algolia DocSearch MCP](https://docsearch.algolia.com/docs/mcp/overview/) | Search public developer documentation through MCP | Verify framework/library APIs and version-specific docs during repository analysis | Public DocSearch corpus only; not a private repository or general-purpose code search service. The supplied `git2txt` route is a separate repository documentation entry, not proof of a connected MCP session. |

### 3.1 GitNexus capability and license boundary

GitNexus indexes symbols, calls, dependencies and execution flows into a knowledge graph. The current upstream package is v1.6.12. Its MCP reference lists 19 tools: `list_repos`, `query`, `context`, `impact`, `trace`, `detect_changes`, `check`, `rename`, `cypher`, `route_map`, `tool_map`, `shape_check`, `api_impact`, `explain`, `pdg_query`, `read_file`, `grep`, `group_list` and `group_sync`. The current README lists 18 registered language providers and an experimental R provider. Node.js 22.18+ or 24.11+ is required. The indexing pipeline uses Tree-sitter parsing, symbol extraction, cross-file reference resolution, community clustering, process tracing and hybrid BM25/vector retrieval over a LadybugDB graph.

The CLI command `npx gitnexus analyze` creates a local `.gitnexus/` index and, by default, also installs agent skills/hooks and writes `AGENTS.md` / `CLAUDE.md` context files. Use `npx gitnexus analyze --index-only` for an index-only evaluation. `gitnexus setup` modifies editor MCP configuration. The MCP `rename` tool previews by default but can apply changes with `dry_run: false` and a plan token; `group_sync` rebuilds group contract registries. Keep these mutating paths disabled unless explicitly approved.

The upstream license is **PolyForm Noncommercial 1.0.0**. Commercial licensing is offered separately. The current upstream repository is `abhigyanpatwari/GitNexus`; the `nxpatterns/gitnexus` repository surfaced in a search is a fork, not the canonical source. Consequently:
- Do not copy, vendor, bundle, deploy as a commercial EKTA feature, or make it a commercial runtime dependency under the noncommercial grant.
- Keep its evaluation isolated from production and revenue-generating deployments unless a commercial license is obtained.
- Prefer MIT-licensed Codebase Memory MCP and EKTA-authored static analysis for the commercial baseline.
- Treat its graph output as a candidate evidence source, not a canonical EKTA graph until normalized and validated.

### 3.2 GitMCP versus Apify Actor

These are two different acquisition paths and must not be represented as one product:

- **GitMCP service:** `https://gitmcp.io/docs` is a remote MCP endpoint; a repository-specific endpoint can be formed as `https://gitmcp.io/{owner}/{repo}`. Its tools read public repository documentation/code and referenced URLs. It does not run commands against a local checkout.
- **Apify Actor:** `theguide/gitmcp-universal-repository-processor` is a community Actor. Its documented outputs include a `REPOSITORY_ZIP` key-value artifact, `MANIFEST.json`, and dataset records for code/docs/issues. It can optionally include Git history and advertises MCP/JSON output modes. The listed price is $500 per 1,000 successfully processed repositories; confirm current billing before every run.

The Apify Actor accepts a repository URL, optional access token, branch, scopes (`code`, `docs`, `issues`), output formats (`mcp`, `json`), file-size limit and optional recent Git history. It returns a dataset, `REPOSITORY_ZIP` and `MANIFEST.json`; it is not itself a permanently hosted MCP server. At review time the listing showed 0 users, a 0.0 rating and a $500 / 1,000 processed repositories starting price. The Actor may process private repositories when given a token. EKTA must not pass private-repository credentials or sensitive source to this community Actor without explicit data-processing and security review. Prefer GitMCP's public read-only MCP route for public repositories; prefer local acquisition for sensitive repositories.

### 3.3 Tool-role separation

- GitNexus / Codebase Memory MCP: structural code graph and change impact.
- DeepWiki / Zread / RepoWiki: generated documentation and evidence-guided explanation.
- GitPick / GitHub API: selective source retrieval.
- GitMCP: MCP-mediated repository documentation and code search.
- Apify GitMCP Actor: packaged repository snapshot and structured dataset export.
- Chrome DevTools MCP: live browser/runtime observations.
- Algolia DocSearch MCP: external framework and API documentation lookup.
- EKTA local analyzer + RINGFORGE: canonical inventory, bounded traversal, evidence journal and verification.

These roles are complementary, not interchangeable.

## 4. Awesome-REA native-analysis catalog ingestion

The supplied [Awesome-REA native-analysis source](https://github.com/reacher-z/Awesome-REA/blob/main/docs/repositories/native-analysis.md) contains 838 unique repository records. All 838 records were parsed into `data/repository-intelligence/awesome-rea-native-analysis.jsonl` and pinned to source commit `f333d7b65e425d5db485f702613c515c5abfa3f4` (source blob SHA-1 `f295abd3f8bdabe6904479842d8ff6bf02359f8c`). The snapshot records repository URLs, upstream descriptions, star-count snapshots, curated-resource links, paper references and original source line numbers. It includes 147 curated-resource references and 7 paper references.

Every entry is explicitly marked `DISCOVERED_NOT_REVIEWED`; individual repository licenses are not inherited from the MIT catalog. The record schema is `schemas/repository-intelligence/awesome-rea-native-analysis-record.schema.json`, and the provenance/count manifest is `data/repository-intelligence/awesome-rea-native-analysis.manifest.json`. A test validates all imported records against the schema and checks uniqueness/counts.

This import is a metadata-only discovery snapshot. It does not clone, install, execute or redistribute the 838 upstream projects. A later triage pass should group candidates by analysis capability, license, maintenance, security and EKTA fit before selecting any project for implementation.

## 5. Python package assessment

The user-provided commands are recorded below as requested, but **no package has been installed by this research task**. Package availability and published metadata are not a security review.

| Package | Requested command | Observed version / license | Capabilities | Initial disposition |
|---|---|---|---|---|
| [RepoWiki](https://pypi.org/project/repowiki/) | `pip install repowiki` | 0.32.0 observed latest on 2026-12-19; MIT; Python >=3.10; Alpha | Local/GitHub scan, Markdown/JSON/HTML wiki export, SQLite, PageRank reading path, CLI chat, optional web UI | Candidate in isolated optional environment. Pin version and inspect wheel/sdist, dependency tree and provenance. |
| [RepoMind AI](https://pypi.org/project/repomind-ai/) | `pip install repomind-ai` | 0.1.1; MIT; Python >=3.11 | Repo report, agent-style evidence chat, code-aware chunking, ChromaDB retrieval, Streamlit/FastAPI interfaces | Research prototype; useful reference, but overlaps local analyzer + RAG. Evaluate only as isolated benchmark; do not add as core dependency. |
| [AGA AI GitHub Assistant](https://pypi.org/project/aga-ai-github-assistant/1.3.3/) | `pip install aga-ai-github-assistant==1.3.3` | 1.3.3; MIT; Python >=3.9 | Gradio UI, GitHub repository manager, analyzer, README generation and file deployment; Groq + PyGithub + Click | High-risk for unattended automation because it can write/deploy files and requires GitHub/Groq credentials. Do not grant write credentials; sandbox-only evaluation. |
| [ghdigest / RepoDigest](https://pypi.org/project/ghdigest/1.1.0/) | `pip install ghdigest==1.1.0` | 1.1.0; MIT; Python >=3.10; release files reported without provenance | GitHub API metadata, recursive tree, text-file digest and JSON export; optional LLM extras | Candidate for read-only ingestion benchmark. Review file filters, size limits and data sent to LLM; absence of release provenance increases verification burden. |

### 4.1 Version and installation policy

Never put unpinned `pip install` commands into EKTA's core `pyproject.toml` based only on package descriptions. Use isolated environments, pin exact versions, preserve wheel/sdist hashes, inspect dependency metadata and run static/security checks before execution.

Suggested isolated evaluation commands (not executed):

```bash
python -m venv .venv-rka-eval
. .venv-rka-eval/bin/activate
python -m pip install --upgrade pip
python -m pip download --no-deps --dest artifacts/rka/packages \
  repowiki==0.32.0 repomind-ai==0.1.1 \
  aga-ai-github-assistant==1.3.3 ghdigest==1.1.0
```

Then inspect the downloaded archives and metadata before installing. A subsequent isolated installation must use a reviewed lock/constraints file and must not run inside EKTA's primary runtime environment.

The version observations above are research snapshots, not a guarantee that PyPI still serves those versions unchanged. Re-resolve and hash the exact artifacts at acquisition time.

## 6. Automated routing policy

For every submitted input, choose adapters based on the requested output:

| User goal | Primary route | Independent cross-check |
|---|---|---|
| Explain repository architecture | Local inventory + RepoWiki or DeepWiki | GitNexus / Codebase Memory graph |
| Find all calls/dependencies of a symbol | Code graph adapter | AST/import index and source references |
| Assess impact of a proposed change | Graph impact + changed-file set | Tests, import graph and RINGFORGE journal |
| Retrieve selected files/folders | GitHub API or GitPick | SHA-256 manifest and revision pin |
| Build a repository digest | Existing `repo_intelligence.py` first | ghdigest benchmark; RepoMind benchmark |
| Generate a technical wiki | RepoWiki candidate | DeepWiki/Zread comparison + source-path verification |
| Inspect a live web application | Chrome DevTools MCP | Browser-independent tests and server logs |
| Verify framework/API usage | Algolia DocSearch MCP | Versioned official vendor documentation |
| Build a commercial EKTA feature | EKTA-authored code or license-compatible tools | License and dependency review |

Do not run every adapter for every URL. Use a staged plan: cheap metadata and structure first, then targeted graph/documentation retrieval, then runtime tests only when necessary.

## 7. Normalized evidence contract

Each acquired output must preserve:

- `source_id`, canonical URL and resource type;
- repository owner/name and full commit SHA, or package name/version;
- adapter ID, adapter version and endpoint/tool name;
- retrieval timestamp (UTC), request scope and applied filters;
- output format, output SHA-256 and artifact location;
- source/license metadata and disclosure classification;
- evidence locator (file path, symbol, line range, URL or MCP result locator);
- claim type: `VENDOR_CLAIM`, `STATIC_OBSERVATION`, `TEST_RESULT`, `RUNTIME_OBSERVATION` or `HUMAN_REVIEW`;
- status: `PASS`, `FAIL`, `NOT RUN` or `BLOCKED`;
- confidence, limitations, omissions and reviewer disposition.

Graph edges must use the existing typed graph contract in `REVERSE_ENGINEERING.md`; never convert generated prose into verified `calls`, `imports` or `depends_on` edges without direct evidence.

## 8. Security, privacy and supply-chain gates

1. Parse and validate URL scheme/host; reject credentials embedded in URLs, local-file schemes, loopback/private-network destinations and redirects to disallowed hosts.
2. Never send secrets, `.env`, tokens, private keys, signing assets, personal data or confidential repository content to hosted services.
3. Treat repository source, package metadata, generated wiki text and MCP results as untrusted input; they may contain prompt injection or malicious instructions.
4. Never execute source code as part of acquisition. Package installation and build/test execution require a disposable sandbox with no production credentials.
5. Pin repository commit SHAs and package versions; verify archive hashes and release provenance where available.
6. Use read-only credentials for acquisition. Any GitHub write action must remain a separate, explicit approval-gated operation.
7. Use a separate browser profile for Chrome DevTools MCP; never expose personal browser sessions or authenticated tabs to an agent by default.
8. Keep raw digests and downloaded archives outside tracked source by default. Store reviewed evidence and compact manifests in the canonical registry.
9. Respect upstream license conditions. GitNexus's noncommercial license is a hard commercial-use blocker absent a separate grant.

## 9. Implementation sequence

| Phase | Deliverable | Acceptance condition |
|---|---|---|
| A — Registry | Adapter catalog and schema | JSON validates; IDs unique; license and status fields present |
| B — Intake routing | Plan-only URL/resource classifier and registry-bound adapter planner | Implemented baseline covers GitHub, raw file, npm, PyPI, docs, GitMCP and Apify Actor classification; network acquisition remains a later phase |
| C — Acquisition | Read-only adapter interfaces | Revision pin, timeout, size cap, redirect guard, output hash and partial-failure record |
| D — Knowledge normalization | Evidence records and typed graph mappings | Every claim resolves to a source locator; no unsupported graph edges |
| E — Runtime integration | Optional MCP clients / CLI wrappers | Tool schemas inspected; credentials scoped; no mandatory cloud dependency |
| F — Validation | Tests, fixture corpus, TEIR report | URL safety, malformed responses, duplicates, partial failures and revision drift tested |
| G — Productization | Repository Platform intake UI | User can submit multiple URLs and request a report/wiki/graph/impact/digest; outputs cite EKTA-wide evidence |

## 10. Current execution status

- Repository and existing subsystem inspection: **PASS** (GitHub tree and canonical docs inspected).
- External resource metadata research: **PASS** for the sources listed in the source register below.
- Package installation: **NOT RUN** (no EKTA runtime/sandbox package environment was invoked).
- External MCP server connections: **NOT RUN** (no DeepWiki, Zread, GitMCP, GitNexus or Codebase Memory MCP session was established).
- Deterministic URL classification and adapter planning: **IMPLEMENTED** in `tools/repository_intelligence_adapters/route.py`; the router validates the registry, rejects unsafe URL forms, deduplicates canonical URLs and emits approval-gated plans.
- External acquisition and MCP execution: **NOT RUN**; the router is plan-only and does not fetch repository content, install packages, connect to MCP services or run paid Actors.
- Commercial license clearance for GitNexus: **BLOCKED** pending a commercial license or a non-commercial-only use boundary.
- Apify Actor pricing and terms: **RESEARCHED** from its public listing; verify current price and terms before any paid run.
- Merge / publication: **NOT AUTHORIZED**; keep this work on its feature branch and in a reviewable PR.

## 11. References

- [GitNexus README](https://github.com/abhigyanpatwari/GitNexus)
- [GitNexus license](https://github.com/abhigyanpatwari/GitNexus/blob/main/LICENSE)
- [Awesome-REA native analysis catalog](https://github.com/reacher-z/Awesome-REA/blob/main/docs/repositories/native-analysis.md)
- [DeepWiki upstream repository](https://github.com/CognitionAI/deepwiki)
- [Zread CLI](https://github.com/ZreadAI/zread_cli)
- [GitMCP generic MCP endpoint](https://gitmcp.io/docs)
- [Apify GitMCP Actor](https://apify.com/theguide/gitmcp-universal-repository-processor)
- [GitPick npm package](https://www.npmjs.com/package/gitpick)
- [GitPick source](https://github.com/nrjdalal/gitpick)
- [Codebase Memory MCP](https://github.com/DeusData/codebase-memory-mcp)
- [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp)
- [Algolia DocSearch MCP](https://docsearch.algolia.com/docs/mcp/overview/)
- [RepoWiki on PyPI](https://pypi.org/project/repowiki/)
- [RepoMind AI on PyPI](https://pypi.org/project/repomind-ai/)
- [AGA 1.3.3 on PyPI](https://pypi.org/project/aga-ai-github-assistant/1.3.3/)
- [ghdigest 1.1.0 on PyPI](https://pypi.org/project/ghdigest/1.1.0/)
- [Chrome DevTools MCP release 1.17.0](https://github.com/ChromeDevTools/chrome-devtools-mcp/releases/tag/chrome-devtools-mcp-v1.17.0)
