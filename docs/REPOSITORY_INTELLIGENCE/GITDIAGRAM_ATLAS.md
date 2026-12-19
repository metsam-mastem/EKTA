# GitDiagram Atlas

**Document ID:** EKTA-RI-GD-0001  
**Canonical service:** [https://gitdiagram.com/](https://gitdiagram.com/)  
**Architecture guide:** [Visualize a codebase](https://gitdiagram.com/visualize-codebase)  
**Open-source implementation:** [ahmedkhaleel2004/gitdiagram](https://github.com/ahmedkhaleel2004/gitdiagram)  
**License observed in upstream repository:** MIT  
**Status:** RESEARCHED — integration guidance; live diagram generation for EKTA NOT RUN.

## 1. Purpose and output model

GitDiagram converts a GitHub repository into an interactive, AI-generated architecture overview. Its output is designed to show principal components, groupings, labeled relationships and links back to repository paths.

The current service guide describes a bounded analysis using the repository tree, README and a sample of up to 12 source files, with a graph of up to 34 components. Each generated file path is checked against the repository before the diagram is compiled.

This is an architecture overview, not an exhaustive dependency graph, runtime trace, threat model, deployment topology or proof of correctness.

## 2. Web workflow

1. Open `https://gitdiagram.com/{owner}/{repo}`.
2. Alternatively replace `github.com` with `gitdiagram.com` in a GitHub repository URL.
3. For an existing stored diagram, inspect its generation revision/date where available.
4. For a new diagram, wait for generation and inspect the written overview, groups, components and connections.
5. Open every important component link and confirm that the target file or directory exists and supports the claim.
6. Use Regenerate after meaningful architectural changes.
7. Export Mermaid for a maintainable text representation, PNG for a fixed image, or the README image/badge option when appropriate.

A stored diagram may represent an older repository state. Record the diagram generation date and source revision when available.

## 3. GitHub README integration

GitHub renders Mermaid code blocks in Markdown. The recommended durable form is to keep a reviewed Mermaid source block in the repository rather than relying only on a remote image.

```markdown
## Architecture

```mermaid
flowchart TD
  A["DISCOVERY"] --> B["ENCYCLOPEDIA"]
  B --> C["DECISION LAB"]
  C --> D["EXECUTION LAB"]
```
```

The example above is an illustrative EKTA lifecycle, not an automatically generated or validated architecture diagram.

Preferred maintenance policy:
- Export a first draft from GitDiagram.
- Review labels, groups, paths and edges against the code.
- Trim it to the most important architectural flow.
- Commit the Mermaid source in the relevant documentation folder.
- Update the diagram in the same pull request that materially changes the architecture.
- Do not commit generated PNGs unless a fixed visual snapshot is required.
- A remote README image is convenient but introduces service availability, caching and privacy dependencies.

## 4. AI agent and MCP access

GitDiagram documents:
- Markdown architecture endpoint: `https://gitdiagram.com/{owner}/{repo}.md`
- Remote MCP endpoint: `https://gitdiagram.com/mcp`

The public MCP service exposes repository architecture information for public repositories. Its tool contract can evolve; inspect the current MCP instructions/schema before writing an automated client.

Private repositories require explicit GitHub read access through the service's supported GitHub authorization or a user-supplied token. The provider states private diagrams are stored separately and are not served through public browse/Markdown/MCP surfaces. This is a provider statement, not an independent security audit.

## 5. Privacy and security

GitDiagram's guide states that the repository tree, README and selected source excerpts are sent to the AI provider to generate the diagram. Therefore:
- Public source can still contain secrets; scan before submission.
- Do not use the service for restricted source without approval.
- Review GitHub app permissions and remove authorization when no longer needed.
- Never paste tokens into a public URL, issue, README or prompt.
- Do not assume a private diagram means the underlying code was never processed by an external model provider.

## 6. Source implementation architecture

The current upstream architecture documents a Next.js/React/TypeScript application with Mermaid rendering, bounded GitHub ingestion, an AI-provider abstraction, graph validation/compilation and persisted artifacts. The current upstream architecture describes Cloudflare Workers via OpenNext, Cloudflare R2, a SQLite-backed Durable Object for quota/coordination, a Redis-compatible HTTP endpoint and AI providers including OpenAI, OpenRouter and Meta. Optional video rendering uses Cloudflare Containers. Treat these deployment details as revision-sensitive and consult upstream `docs/architecture.md`, `README.md` and setup documentation before reproducing them.

EKTA should not self-host the complete GitDiagram service as a prerequisite. Its external-service role is replaceable. The existing local Mermaid and static-import outputs remain available when network access or external processing is undesirable.

## 7. EKTA-specific usage

Recommended sequence:
1. Run `python tools/repo_intelligence.py --profile quick`.
2. Review `build/repo-intelligence/manifest.json`.
3. Run `python tools/repo_intelligence.py --profile architecture`.
4. Inspect `diagrams/repository-structure.mmd` and `diagrams/python-imports.mmd`.
5. Open [EKTA on GitDiagram](https://gitdiagram.com/metsam-mastem/EKTA).
6. Compare the hosted diagram with local structure, module imports, schemas, registries and runtime contracts.
7. Record omissions and false relationships in a review note.
8. Add only validated Mermaid or architecture statements to canonical EKTA docs.

GitDiagram currently diagrams the whole repository; its guide notes that a folder/package URL does not produce a package-only diagram. For a large EKTA monorepository, treat the hosted result as a top-level map. For one domain or package, use the local EKTA generator with a focused profile/path, a language-specific dependency tool, or a code agent working against that bounded checkout. Do not infer that a single whole-repository diagram fully represents 2,000+ tracked paths.

## 8. Interpretation and failure modes

| Risk | Required response |
|---|---|
| Missing important module | Inspect the repository tree and local source map |
| Incorrect edge | Verify import, API, event or data contract |
| Non-existent path | Reject the node; report as invalid |
| Stale diagram | Regenerate and record revision/date |
| Oversimplified grouping | Replace with a manually maintained Mermaid/C4 view |
| Hidden dynamic dependency | Inspect plugin/config/runtime registration |
| Private source disclosure | Stop; reassess authorization and trust boundary |

## Sources

- [GitDiagram official site](https://gitdiagram.com/)
- [GitDiagram codebase visualization guide](https://gitdiagram.com/visualize-codebase)
- [README architecture diagram guide](https://gitdiagram.com/guides/readme-architecture-diagram)
- [Private repository guide](https://gitdiagram.com/guides/private-repository-diagram)
- [Privacy policy](https://gitdiagram.com/privacy)
- [Support and MCP access](https://gitdiagram.com/support)
- [GitDiagram upstream README](https://github.com/ahmedkhaleel2004/gitdiagram)
- [Upstream architecture](https://github.com/ahmedkhaleel2004/gitdiagram/blob/main/docs/architecture.md)
- [Upstream MIT license](https://github.com/ahmedkhaleel2004/gitdiagram/blob/main/LICENSE)
