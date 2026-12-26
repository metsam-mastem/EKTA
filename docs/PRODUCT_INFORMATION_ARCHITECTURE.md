# EKTA Product Information Architecture

**Document ID:** EKTA-IA-001  
**Status:** PROPOSED — navigation and content architecture  
**Version:** 1.0.0

## 1. Purpose

Define one understandable mental model and navigation system for EKTA. This is the logical information architecture; it does not authorize mass directory moves or parallel registries.

## 2. Global navigation

The primary navigation should expose no more than these top-level destinations:

1. **Home** — what EKTA is, current status, quick entry points and active work.
2. **Explore** — domains, territories, stacks, maps and atlas directory.
3. **Knowledge** — concepts, methods, techniques, architectures, standards and tools.
4. **Research** — sources, claims, evidence and literature workspaces.
5. **Decide** — comparisons, constraints, trade-offs, RFCs and ADRs.
6. **Build** — projects, playbooks, workflows, experiments and execution evidence.
7. **Workbench** — local workspace, imports, indexes, device capabilities and connected tools.
8. **System** — architecture, governance, releases, health, help and settings.

Do not expose every folder or subsystem as a top-level navigation item. Deep links and contextual navigation should take users to specialist areas.

## 3. Home page composition

The home page is a guided launch surface, not a document dump.

1. **Identity strip:** EKTA name, one-line definition and maturity statement.
2. **Primary task entry:** search / ask / open a project / explore a domain.
3. **Four workflow entry cards:** Discover, Understand, Decide, Build.
4. **Domain atlas:** compact view of major territories with counts only when sourced.
5. **Current work:** active projects, recent decisions and pending reviews from authoritative registries.
6. **System status:** local/online mode, runtime availability, indexed revision and freshness where measured.
7. **Learning and help:** onboarding, examples, glossary and recovery instructions.

Avoid fabricated progress percentages, placeholder counts, empty “AI active” indicators or claims of full offline operation.

## 4. Domain landing page template

Every domain or atlas landing page should answer:
- What is this domain?
- Why does it exist in EKTA?
- What is included and excluded?
- Which parent territory and adjacent domains apply?
- What are its core concepts and subdomains?
- Which systems, standards, tools, methods and implementations are relevant?
- What are the dependencies and cross-domain connections?
- What is the current maturity and evidence coverage?
- How can a human or agent contribute safely?
- What are the next useful actions?

## 5. Concept/profile page template

A concept profile is not a project charter. It is a structured technical identity card with:
- canonical name, stable ID, aliases and version;
- concise definition and scope boundaries;
- purpose, role and operating context;
- domain, territory, layer and knowledge type;
- architecture, components, interfaces and lifecycle;
- inputs, outputs, events and failure modes;
- typed relations and dependencies;
- implementations, tools, standards and source references;
- trade-offs, constraints and alternatives;
- verification methods and evidence;
- maturity, uncertainty, maintainer and revision history.

Not every field applies to every record type. Schemas govern required fields.

## 6. Project profile page template

A project profile is different from a concept profile. It should include:
- project identity, purpose, problem and intended outcomes;
- owner, status, scope and non-goals;
- users and primary scenarios;
- architecture and subsystem boundaries;
- inputs, outputs, dependencies and interfaces;
- repository paths, runtime entry points and deployment modes;
- roadmap, milestones, blockers and risks;
- tests, acceptance criteria and evidence;
- contribution and operation instructions;
- related projects, concepts and decisions.

## 7. Document type separation

| Document | Answers | Must not become |
|---|---|---|
| Project Charter | Why, authority, scope and governance | User manual or detailed architecture |
| Project Profile | What it is, who it serves, current identity | Full technical specification |
| Product Constitution | Product boundaries and principles | A duplicate charter |
| Project Overview | Explanatory narrative and lifecycle | Canonical policy |
| Architecture | How the system is structured and connected | Marketing copy |
| User Guide | How a human performs tasks | Project vision |
| Agent Contract | How an agent reads, proposes and acts | Unrestricted system prompt |
| ADR | Why a consequential option was selected | Untracked chat decision |
| Runbook / Playbook | Preconditions, steps, outputs and rollback | Vague description |

## 8. Content hierarchy and ownership

- Root README is the public repository front door and routes users to canonical documents.
- Project Profile is the short identity record.
- Project Charter remains governance authority.
- Product Constitution defines product boundaries.
- Project Overview explains the product and lifecycle.
- Unified Architecture owns cross-system integration rules.
- Repository Map explains physical paths.
- User documentation explains human operation.
- AGENTS.md and agent-specific contracts define agent conduct.
- Domain/subsystem README files own specialist details.

If two documents conflict, follow repository governance and the owning canonical artifact; record the conflict and resolve it rather than silently duplicating content.

## 9. Navigation rules

- Every page has a clear parent, purpose, audience and next action.
- Use one canonical page per subject; other pages link to it.
- Show status and freshness only from evidence.
- Keep stable IDs in URLs where available.
- Provide breadcrumbs and related links.
- Distinguish human-facing navigation from machine-facing registries.
- Keep Persian and English terms aligned; preserve canonical identifiers.
- Make the core reading path usable without JavaScript where possible.

## 10. Recommended information scent

A first-time visitor should be able to answer within one minute:
1. What is EKTA?
2. What can I do here?
3. Where should I start?
4. Which parts are real today versus planned?
5. How do I use or contribute safely?

## 11. Acceptance criteria

- The root README links to the project profile and primary architecture.
- The project profile is concise and distinct from charter and overview.
- The four workspaces are explained consistently.
- Human and agent access paths are separately documented.
- Project/domain/concept/document profiles are not conflated.
- No unsupported completeness or runtime claims appear in the front door.
