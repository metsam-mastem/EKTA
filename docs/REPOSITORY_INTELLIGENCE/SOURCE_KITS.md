# Repository Intelligence — Source Kits and Integration Options

**Document ID:** EKTA-RI-KIT-0001  
**Purpose:** preserve reproducible source references and implementation guidance for the upstream GitIngest and GitDiagram projects.

## 1. GitIngest source kit

- Upstream: [https://github.com/coderamp-labs/gitingest](https://github.com/coderamp-labs/gitingest)
- Package: `gitingest` on PyPI
- License: MIT (observed in upstream `LICENSE`)
- Runtime: Python 3.8+ per upstream README
- Main capabilities: CLI, Python API, async API, optional FastAPI server, Docker/Docker Compose self-hosting.

### Minimal local installation

```bash
python -m pip install gitingest
gitingest https://github.com/metsam-mastem/EKTA
```

For isolated CLI installation, upstream also documents pipx:

```bash
pipx install gitingest
gitingest https://github.com/metsam-mastem/EKTA
```

For self-hosting, upstream documents the optional server extra and Docker:

```bash
python -m pip install "gitingest[server]"
```

Then follow the current upstream Dockerfile/Compose instructions. Do not copy example development credentials from upstream Compose files into production. Replace default passwords, bind administrative ports to loopback/private networks, configure allowed hosts and review storage/metrics exposure.

### EKTA integration decision

Use the existing EKTA local generator as the default. Add the upstream package only when an explicit need exists for feature parity, a hosted API client or local server. Before adding it to `pyproject.toml`, evaluate dependency overlap, Python compatibility, package size, license, vulnerability status and exact pinned release.

## 2. GitDiagram source kit

- Upstream: [https://github.com/ahmedkhaleel2004/gitdiagram](https://github.com/ahmedkhaleel2004/gitdiagram)
- License: MIT (observed in upstream `LICENSE`)
- Stack described upstream: Next.js, React, TypeScript, Tailwind CSS and Mermaid.
- Infrastructure described in the current upstream README/architecture: Bun runtime, Cloudflare Workers via OpenNext, Cloudflare R2 artifact storage, a SQLite-backed Cloudflare Durable Object for quota/coordination, a Redis-compatible HTTP endpoint, and OpenAI, OpenRouter or Meta provider configuration. Cloudflare Containers support MP4 rendering for the optional video feature.
- Optional explainer-video features introduce additional providers and media tooling; they are not required for architecture diagrams.

### Local source acquisition (reference only)

```bash
git clone https://github.com/ahmedkhaleel2004/gitdiagram.git
cd gitdiagram
bun install
cp .env.example .env
```

Complete environment configuration only in a local, private environment. Follow the current upstream architecture, setup and deployment documentation. Never commit `.env`, provider keys, storage credentials or deployment tokens.

### Infrastructure and cost implications

Self-hosting is not a lightweight, offline-only package. The documented implementation depends on Cloudflare storage, Workers/Durable Objects, a Redis-compatible coordination endpoint and an AI provider. Optional video generation adds media-rendering infrastructure and additional model/voice providers. A local clone alone is not a working deployment. Evaluate service dependencies, costs, data flow, secret management and failure recovery before adoption.

### EKTA integration decision

Do not self-host the full application as a prerequisite for EKTA. Use the hosted service and public MCP/Markdown interfaces for public-repository exploration. Use EKTA's local Mermaid and static-import outputs for offline or sensitive analysis. A future adapter must remain optional and read-only by default.

## 3. Browser extension kit

GitIngest also references the browser extension repository [lcandy2/gitingest-extension](https://github.com/lcandy2/gitingest-extension). It is optional and not required for repository readiness, CLI usage or automated EKTA analysis. Evaluate browser permissions, extension store provenance, source revision and license before installing.

## 4. Why these projects are not submodules

The complete upstream applications are not added as submodules in this integration because:
- they are independent products with their own release and security lifecycles;
- GitDiagram's documented deployment requires external infrastructure and provider credentials;
- a submodule would enlarge the checkout without improving EKTA's default workflow;
- source references and adapters are sufficient for the current requirement;
- submodule inclusion does not transfer rights or remove upstream obligations.

## 5. Conditions for future source vendoring

A future request to vendor or pin either upstream project must include:
1. Explicit approval for the repository mutation.
2. Exact upstream commit SHA and release/tag.
3. Full license text and copyright notices.
4. Transitive dependency and vulnerability review.
5. Secret and generated-artifact scan.
6. Build/test instructions and reproducible verification evidence.
7. Update, rollback and removal policy.
8. Clear separation between upstream code and EKTA-authored adapters.

## 6. Source retrieval commands

These commands retrieve upstream repositories to a separate workspace; they do not add them to EKTA:

```bash
git clone https://github.com/coderamp-labs/gitingest.git
git clone https://github.com/ahmedkhaleel2004/gitdiagram.git
```

For an auditable acquisition, record `git rev-parse HEAD`, `git status --short`, the license file hash and the retrieval timestamp. Never infer a version from a mutable `main` or `master` branch name.

## 7. References

- [GitIngest README](https://github.com/coderamp-labs/gitingest)
- [GitIngest MIT license](https://github.com/coderamp-labs/gitingest/blob/main/LICENSE)
- [GitDiagram README](https://github.com/ahmedkhaleel2004/gitdiagram)
- [GitDiagram architecture](https://github.com/ahmedkhaleel2004/gitdiagram/blob/main/docs/architecture.md)
- [GitDiagram MIT license](https://github.com/ahmedkhaleel2004/gitdiagram/blob/main/LICENSE)
