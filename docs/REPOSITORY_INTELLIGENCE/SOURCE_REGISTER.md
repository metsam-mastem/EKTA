# Repository Intelligence — Source Register

**Document ID:** EKTA-RI-SOURCES-0001  
**Review date:** 2026-12-19  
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

## Source code kits

See [Source Kits and Integration Options](SOURCE_KITS.md) for upstream repositories, installation modes, self-hosting dependencies and the decision not to vendor either complete application into EKTA.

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
- No third-party source repository is added as a submodule by this documentation change.
- No upstream source files are copied into EKTA by this documentation change.

## Research gaps

- Retrieve and validate the live GitIngest OpenAPI schema before implementing a network client.
- Inspect GitDiagram's current MCP tool schema before building a client adapter.
- Verify current privacy/retention terms before processing private or sensitive source.
- Pin exact upstream commit SHAs and inspect transitive dependencies before any self-hosting or vendoring decision.
