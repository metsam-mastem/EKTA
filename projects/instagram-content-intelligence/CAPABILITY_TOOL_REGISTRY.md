# Capability, Skill and Tool Registry

**System:** EKTA-DAEES  
**Version:** 0.1.0  
**Status:** REGISTRY SPECIFICATION

## 1. Registry model

Keep four registries distinct:

1. CAPABILITY: an outcome the actor can reliably perform.
2. SKILL: procedural knowledge or competency needed to perform a capability.
3. TOOL: an executable program, service or device interface.
4. PLUGIN / ADAPTER: a governed integration that exposes one or more tool operations.

A tool does not prove that an actor is skilled. A skill does not grant tool permissions. A plugin does not grant access rights to external data.

## 2. Initial capability catalogue

| Capability ID | Capability | Human evidence | AI evidence | Relevant tools |
|---|---|---|---|---|
| REQ.ANALYZE | Requirements analysis | reviewed brief and traceability matrix | validated task envelope | issue tracker, schema validator |
| WEB.RESEARCH | Web research | source log and synthesis | citations and source metadata | browser, search, Firecrawl |
| WEB.BROWSER_AUTOMATION | Browser workflow execution | reproducible run and screenshots | Playwright trace and assertions | Playwright, browser MCP |
| MEDIA.INTAKE | Media URL/file intake | validated archive and manifest | schema-valid intake result | ICI CLI, Share Target |
| MEDIA.ACQUIRE | Authorized media acquisition | rights record and output archive | acquisition result plus provenance | official APIs, yt-dlp/gallery-dl where permitted |
| MEDIA.VALIDATE | File validation | checksum and inspection report | deterministic validation output | libmagic, ffprobe, SHA-256 |
| API.INTEGRATE | API integration | contract tests and deployment notes | schema tests and API evidence | HTTP client, MCP |
| SECURITY.REVIEW | Security review | threat model and findings | policy checks and test evidence | static analysis, scanners |
| QA.VERIFY | Quality verification | signed checklist | test report and criterion mapping | pytest, Playwright |
| DELIVERY.HANDOFF | Delivery and handover | handover package and acceptance | structured artifact index | Git, storage, documentation |

Catalogue entries are candidate definitions until their evidence and implementation status are recorded.

## 3. Skill pack format

A skill pack should contain:
- SKILL.md: trigger, scope, prerequisites, procedure, boundaries and outputs;
- references/: versioned manuals, standards and source notes;
- examples/: sanitized example inputs and outputs;
- templates/: reusable work-package and report templates;
- tests/: evaluations for required behavior;
- manifest.json: ID, version, license, compatibility, dependencies and integrity hashes.

Skill packs must be self-contained enough to load selectively. Avoid injecting the entire knowledge base into every model context.

## 4. Plugin / adapter manifest

Required fields:
- plugin_id, name, version and publisher;
- source_url and license;
- supported_actor_types;
- runtime and operating-system requirements;
- operations and JSON input/output schemas;
- permission scopes and side effects;
- network hosts and data classes accessed;
- secrets required and approved secret storage method;
- isolation profile and resource limits;
- install/update instructions;
- compatibility matrix;
- test evidence and last_verified_at;
- fallback, uninstall and deprecation procedures.

## 5. Initial tool candidates

| Tool | Role | Integration type | Governance note |
|---|---|---|---|
| Playwright | browser automation | library / MCP | isolate browser context; no secret extraction |
| browser-use | agent browser interaction | library | inspect permissions and browser isolation |
| Stagehand | browser automation | library | verify current APIs and license |
| Skyvern | workflow automation | service / self-hosted | assess data flow and credential handling |
| Firecrawl | web crawling and extraction | API / self-hosted | not a license to retrieve protected media |
| Crawl4AI | web extraction | library | treat extracted content as untrusted |
| yt-dlp | media extractor | optional CLI adapter | provider-specific rights and terms review |
| gallery-dl | gallery extractor | optional CLI adapter | license obligations and provider review |
| Instaloader | Instagram extractor | optional CLI adapter | no private-content or access-control bypass |
| MCP | tool interoperability protocol | protocol | every server/tool still requires scope review |

Tool candidates are not installed, enabled or approved by being listed here.

## 6. Skill quality levels

- DRAFT: content exists, not reviewed.
- REVIEWED: procedure and boundaries checked.
- TESTED: examples and evaluations pass.
- VERIFIED: tested in a named environment with evidence.
- DEPRECATED: no longer recommended; migration path documented.

## 7. Sample work / reference implementation requirements

Every sample must include:
- sample_id and intended learning outcome;
- difficulty and prerequisites;
- input fixture and expected output;
- execution instructions;
- tool and version list;
- rights and privacy classification;
- tests and expected results;
- known limitations;
- provenance and license.

Do not include client-private data, credentials or copyrighted media without a valid license.

## 8. Registry governance

- Pin versions for reproducible workflows.
- Record license and upstream source before redistribution.
- Review security advisories and maintenance status.
- Separate optional dependencies from core installation.
- Use allowlists for network access.
- Disable plugins by default until approved.
- Keep secrets out of Git and generated artifacts.
- Record who approved each capability or tool activation.
