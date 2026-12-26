# Repository Intelligence — Source Register

**Document ID:** EKTA-RI-SOURCES-0001  
**Review date:** 2026-12-23  
**Policy:** summaries and references are stored here; third-party documentation and source code are not mirrored wholesale.

| ID | Resource | Type | License / terms | EKTA use | Verification |
|---|---|---|---|---|---|
| RI-SRC-001 | [GitIngest](https://gitingest.com/) | Hosted web service | Service terms and privacy policy apply | Hosted codebase digest | Official website and docs searched |
| RI-SRC-002 | [GitIngest API docs](https://gitingest.com/docs) | API documentation | Provider documentation | Endpoint discovery and OpenAPI schema | Search result; live schema not fetched by GitHub connector |
| RI-SRC-013 | [GitIngest AI-agent integration guide](https://gitingest.com/llms.txt) | Agent integration guide | Provider documentation | CLI/Python automation, filtering, output and security guidance | Inspected 2026-12-19 |
| RI-SRC-003 | [coderamp-labs/gitingest](https://github.com/coderamp-labs/gitingest) | Source repository | MIT observed | CLI, Python package and self-hosting reference | GitHub repository metadata read |
| RI-SRC-004 | [GitDiagram](https://gitdiagram.com/) | Hosted web service | Service terms apply | Interactive architecture diagram | Official site and guides searched |
| RI-SRC-005 | [GitDiagram visualization guide](https://gitdiagram.com/visualize-codebase) | Product guide | Provider documentation | Diagram generation, sampling and limitations | Search result updated 2026-11-09 |
| RI-SRC-006 | [GitDiagram README guide](https://gitdiagram.com/guides/readme-architecture-diagram) | Product guide | Provider documentation | Mermaid export and README integration | Search result updated 2026-11-09 |
| RI-SRC-007 | [ahmedkhaleel2004/gitdiagram](https://github.com/ahmedkhaleel2004/gitdiagram) | Source repository | MIT observed | Self-host architecture, MCP and implementation reference | GitHub README and architecture search results |
| RI-SRC-008 | [GitDiagram Privacy Policy](https://gitdiagram.com/privacy) | Privacy / data handling | Provider privacy statement | Private/public processing, AI-provider data flow and retention review | Last updated 2026-12-11 |
| RI-SRC-009 | [GitHub README documentation](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes) | Platform documentation | GitHub documentation terms | README quality and community signals | Search result |
| RI-SRC-010 | [GitHub Mermaid documentation](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams) | Platform documentation | GitHub documentation terms | Native Mermaid rendering | Referenced by GitDiagram guide; re-check current docs before major changes |
| RI-SRC-011 | [GitHub repository topics](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/classifying-your-repository-with-topics) | Platform documentation | GitHub documentation terms | Search/discovery metadata | Inspected 2026-12-19; lowercase, hyphenated, maximum 20 topics |
| RI-SRC-012 | [GitHub Mermaid file rendering](https://docs.github.com/en/repositories/working-with-files/using-files/working-with-non-code-files) | Platform documentation | GitHub documentation terms | Native rendering of committed `.mmd` files | Inspected 2026-12-19 |
| RI-SRC-014 | [GitNexus](https://github.com/abhigyanpatwari/GitNexus) | Local code intelligence / MCP | PolyForm Noncommercial 1.0.0 | Reference for symbol/call/dependency graph and impact analysis | README and license statement inspected 2026-12-23; commercial use blocked pending separate license |
| RI-SRC-015 | [Awesome-REA native analysis catalog](https://github.com/reacher-z/Awesome-REA/blob/main/docs/repositories/native-analysis.md) | Curated/discovered repository catalog | Catalog MIT; individual projects retain their own licenses | Discovery of native reverse-engineering tools | Source file inspected; 838 repositories, generated/unreviewed list dated 2026-10-20 |
| RI-SRC-016 | [DeepWiki MCP](https://github.com/CognitionAI/deepwiki) | Remote MCP / generated wiki | Service terms | Public repository wiki questions and contents | MCP registry entry inspected 2026-12-23 |
| RI-SRC-017 | [Zread CLI](https://github.com/ZreadAI/zread_cli) | CLI / generated wiki | Source and service license not yet verified | Alternative repository documentation | README inspected; license review pending |
| RI-SRC-018 | [GitPick](https://www.npmjs.com/package/gitpick) | Selective repository acquisition | MIT | File/folder/branch/revision retrieval | npm package listing inspected; 6.1.1 observed |
| RI-SRC-019 | [Codebase Memory MCP](https://github.com/DeusData/codebase-memory-mcp) | Local code intelligence / MCP | MIT | Persistent graph and change-aware analysis candidate | Upstream README and license metadata inspected |
| RI-SRC-020 | [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) | Browser/runtime MCP | BSD-3-Clause | Browser, network, console and performance evidence | Upstream LICENSE and package.json inspected; landscape Apache-2.0 metadata conflict resolved in favor of upstream 2026-12-23 |
| RI-SRC-021 | [Algolia DocSearch MCP](https://docsearch.algolia.com/docs/mcp/overview/) | Public documentation search / MCP | Service terms | Versioned public developer documentation retrieval | Official MCP documentation inspected 2026-12-23 |
| RI-SRC-022 | [RepoWiki](https://pypi.org/project/repowiki/) | Python package | MIT | Local wiki generation candidate | PyPI 0.32.0 metadata/provenance inspected 2026-12-23 |
| RI-SRC-023 | [RepoMind AI](https://pypi.org/project/repomind-ai/) | Python package | MIT | Evidence-oriented repo analysis/RAG benchmark | PyPI 0.1.1 metadata inspected 2026-12-23 |
| RI-SRC-024 | [AGA AI GitHub Assistant 1.3.3](https://pypi.org/project/aga-ai-github-assistant/1.3.3/) | Python package | MIT | Repository management and analysis reference | PyPI metadata inspected; write/deploy features require sandbox-only review |
| RI-SRC-025 | [ghdigest 1.1.0](https://pypi.org/project/ghdigest/1.1.0/) | Python package | MIT | GitHub tree/content digest benchmark | PyPI metadata inspected; release artifacts reported without provenance |
| RI-SRC-026 | [GitMCP](https://gitmcp.io/docs) | Remote MCP service | Service terms | Public repository documentation and code search | Provider site and endpoint details inspected 2026-12-23 |
| RI-SRC-027 | [Apify GitMCP Universal Repository Processor](https://apify.com/theguide/gitmcp-universal-repository-processor) | Community Apify Actor | Actor-specific terms | ZIP/manifest/dataset knowledge-pack export | Actor listing inspected 2026-12-23; pricing shown as $500/1,000 processed repositories; current terms must be rechecked |
| RI-SRC-028 | [Awesome-REA native-analysis snapshot](../../data/repository-intelligence/awesome-rea-native-analysis.manifest.json) | Structured candidate catalog (838 repositories) | Catalog MIT; individual repository licenses remain separate | Searchable discovery index for native analysis and reverse-engineering tools | Source commit pinned; 838 unique records parsed and manifest/schema/tests added 2026-12-23 |
| RI-SRC-029 | [GitNexus — AI Native Landscape](https://landscape.jimmysong.io/projects/gitnexus/) | Third-party project summary | Publisher terms | Cross-check of code graph capabilities and ecosystem context | Landscape says 16 tools / 14 languages; current upstream says 19 tools / 18 providers plus experimental R; upstream takes precedence |
| RI-SRC-030 | [Chrome DevTools MCP — AI Native Landscape](https://landscape.jimmysong.io/projects/chrome-devtools-mcp/) | Third-party project summary | Publisher terms | Cross-check of browser automation capabilities | Landscape says Apache-2.0; upstream LICENSE and package.json say BSD-3-Clause; upstream takes precedence |
| RI-SRC-031 | [AI Native Landscape — all projects](https://landscape.jimmysong.io/projects/) | Ecosystem catalog | Publisher terms | Discover adjacent agent, MCP, memory and developer tools | 765 project entries observed on 2026-12-23; count is dynamic |
| RI-SRC-032 | [Codebase Memory MCP — AI Native Landscape](https://landscape.jimmysong.io/projects/codebase-memory-mcp/) | Third-party project summary | Publisher terms | Cross-check of local code graph capabilities | Landscape says 158 languages; upstream README says 165 and release v0.13.0; upstream takes precedence |
| RI-SRC-033 | [AWS MCP — AI Native Landscape](https://landscape.jimmysong.io/projects/mcp/) | Third-party project summary | Publisher terms | AWS MCP server and MCP integration context | URL resolves to AWS MCP project, not the generic MCP specification |
| RI-SRC-034 | [addyosmani/git2txt](https://github.com/addyosmani/git2txt) | Node CLI / repository digest tool | MIT | Public GitHub text concatenation benchmark | npm v1.0.6; Node >=18; upstream commit 2024-11-22; 100 KB default threshold |
| RI-SRC-035 | [Algolia DocSearch MCP — git2txt repository route](https://docsearch.algolia.com/mcp/docs/repo/addyosmani/git2txt) | Documentation search/result route | Service terms | MCP-mediated public repository documentation lookup | URL not accessible as a public web page during review; underlying GitHub repository inspected independently |

## Source code kits

See [Source Kits and Integration Options](SOURCE_KITS.md) for upstream repositories, installation modes, self-hosting dependencies and the decision not to vendor either complete application into EKTA. See [External Repository Intelligence Adapters](EXTERNAL_ADAPTERS.md) for the expanded adapter and package assessment and its machine-readable registry. The 838-entry [Awesome-REA candidate snapshot](../../data/repository-intelligence/awesome-rea-native-analysis.manifest.json) is a discovery index, not an endorsement.

| Kit ID | Repository | Intended use | Integration mode | Current decision |
|---|---|---|---|---|
| KIT-GI-001 | `coderamp-labs/gitingest` | Local CLI/Python library or self-hosted ingest engine | Optional package/adapter; not a submodule | Reference only; evaluate version and dependency footprint before install |
| KIT-GD-001 | `ahmedkhaleel2004/gitdiagram` | Architecture visualization and remote MCP reference | External hosted service or separately deployed application | Reference only; do not vendor entire app into EKTA |
| KIT-GI-EXT-001 | `lcandy2/gitingest-extension` | Browser extension for GitIngest | Separate optional browser extension | Not required for EKTA integration |

## License and provenance requirements

- GitIngest and GitDiagram upstream repositories report MIT licenses; preserve upstream copyright and license text if any source code is copied.
- MIT licensing of source code does not grant rights to copy hosted service data, logos, trademarks, user data or third-party documentation beyond applicable terms.
- Record exact commit SHA, release/tag, license file hash and retrieval date before vendoring or pinning a source kit.
- A Git submodule is a source pointer, not a license grant or an endorsement.
- No third-party source repository is added as a submodule in this work.
- No upstream source files are copied into EKTA by this documentation and registry change.

## Research gaps

- Retrieve and validate the live GitIngest OpenAPI schema before implementing a network client.
- Inspect GitDiagram's current MCP tool schema before building a client adapter.
- Verify current privacy/retention terms before processing private or sensitive source.
- Pin exact upstream commit SHAs and inspect transitive dependencies before any self-hosting or vendoring decision.
- Verify the Apify Actor's current price, actor implementation, schema and data-processing terms before any paid run.
- Inspect all four Python package archives and dependency trees in an isolated environment before installation.
