# Repository Readiness Standard

**Document ID:** EKTA-RI-RRS-0001  
**Purpose:** make repository metadata, documentation and source layout predictable for GitHub, GitIngest, GitDiagram and code-intelligence systems.

## 1. Required presentation surface

| Element | Requirement | EKTA status at audit |
|---|---|---|
| Repository name and description | Specific, stable and domain-accurate | Repository name known; description metadata not read in this pass |
| Root README | Purpose, value, navigation, current status, setup and support | EXISTS; extensive navigation and Mermaid already present |
| License | Clear code/content/third-party distinction | EXISTS: LICENSE, LICENSE-CONTENT, LICENSES.md, LICENSE-STATUS.md |
| Contribution guidance | Scope, review and test requirements | EXISTS: CONTRIBUTING.md |
| Security policy | Reporting and security boundaries | EXISTS: SECURITY.md |
| Agent instructions | Automated contributor constraints | EXISTS: AGENTS.md |
| Architecture docs | System context, boundaries and major flows | EXISTS across architecture/docs |
| Schemas and registries | Machine-readable contracts with owners | EXISTS across schemas/registry/taxonomy |
| Tests and CI | Reproducible checks and visible evidence | EXISTS; subsystem workflows present |
| Topics/tags | Relevant discovery keywords, no keyword stuffing; lowercase, hyphenated, maximum 20 topics | Current values not verified; settings write unavailable in this workflow |
| Citation metadata | CITATION.cff when academic citation is a project requirement | Not required by this integration; assess separately |
| Code of Conduct | Contribution community policy | Not audited in this pass |

## 2. README engineering

The root README should answer, near the top:
1. What EKTA is.
2. What problem it addresses.
3. Where to start.
4. How the repository is organized.
5. What is implemented versus proposed.
6. How to validate changes.
7. Which license applies to code, authored content and third-party material.

Use a concise primary overview with deep links to subsystem indexes. Avoid a giant flat link list, broken relative links, unlabelled badges, unsupported maturity claims and generated diagrams without source.

EKTA already has extensive root navigation and a Mermaid lifecycle. This change adds a repository-intelligence navigation entry rather than replacing or rewriting the README.

## 3. File and path conventions

- Preserve stable, descriptive names and existing canonical paths.
- Use Markdown for human-readable architecture and operating instructions.
- Use Mermaid `.mmd` or fenced blocks for diagrams-as-code. GitHub renders Mermaid in Markdown and also renders committed `.mmd` files directly; keep the source versioned.
- Use JSON Schema for machine-validated JSON contracts.
- Use YAML only where a registry/configuration contract already uses YAML.
- Keep generated output in ignored `build/` or CI artifacts.
- Keep source inputs and generated outputs separate.
- Avoid committing raw full-repository digests, model context dumps or binary snapshots unless an explicit reproducibility need exists.

## 4. Source-selection quality

For ingestion:
- Include canonical README, AGENTS, CONTRIBUTING, governance, architecture, schemas, registries, runtime entry points and tests.
- Exclude caches, build output, virtual environments, credentials, private data, large generated corpora and irrelevant binaries.
- Treat submodules as separate repositories with independent license and revision provenance.
- Record omitted files and budget truncation; never silently equate a partial digest with full coverage.

For visualization:
- Provide a concise root README and clear subsystem indexes.
- Use explicit module boundaries and dependency declarations.
- Keep path names stable and descriptive.
- Document dynamic/plugin/configuration wiring that static import graphs cannot infer.
- Maintain one canonical architecture diagram per bounded subsystem where useful.

## 5. GitHub repository metadata

The repository settings surface should be reviewed separately for:
- Description and homepage URL.
- Topics relevant to engineering knowledge, systems engineering, software architecture, hardware engineering and research.
- Default branch and visibility.
- Discussions, issues, wiki and project settings.
- Branch protection/rulesets and required status checks.
- Security features and dependency alerts.
- License detection and community health files.

The current GitHub connector can inspect repository metadata but does not expose a repository-settings write operation in this workflow. No description, topic, visibility, protection or other repository setting is changed by this documentation patch. Candidate topics for an owner-reviewed update: `engineering-knowledge`, `engineering-atlas`, `systems-engineering`, `software-architecture`, `hardware-engineering`, `knowledge-graph`, `engineering-research`, `ai-engineering`. Confirm existing topics and avoid duplicates before applying them.

## 6. Acceptance checklist

- [ ] Root README has a clear project purpose and subsystem navigation.
- [ ] Relative links resolve on the selected branch.
- [ ] Mermaid source renders in GitHub Markdown.
- [ ] License boundaries are clear.
- [ ] No secrets or private source data are included in hosted ingestion.
- [ ] Local manifest records revision, filters, hashes and omissions.
- [ ] GitIngest output is treated as a text extract, not proof.
- [ ] GitDiagram paths and edges are checked against source.
- [ ] Tests/CI are run on the exact branch head.
- [ ] Main branch remains unchanged until owner-approved merge.
