# UAPGE Website Engineering Factory — Implementation Roadmap

**Profile:** `uapge.profile.website`  
**Roadmap version:** 0.1.0  
**Status:** Architecture baseline and integration declarations added; runtime expansion remains phased  
**Execution policy:** Local-first, deterministic by default, explicit approval for external writes and publication

## 1. Current baseline

| Capability | State | Evidence |
|---|---|---|
| Canonical UAPGE application brief | IMPLEMENTED | `schemas/uapge-app-brief.schema.json` |
| Static Web/PWA scaffold generator | PARTIAL | `runtime/ekta_runtime/uapge.py` |
| Web/PWA processing-engine declaration | REGISTERED / PARTIAL | `EKTA-ENG-UAPGE-WEB` |
| Website Factory domain profile | DOCUMENTED | `WEBSITE_ENGINEERING_FACTORY.md` |
| All active atlas IDs referenced by profile | PASS — structural coverage | 28/28 IDs and regression test |
| Atlas registry and typed relations | REGISTERED | 30 records; 28 active; 51 relations |
| UAPGE plugin manifest | REGISTERED / MANUAL_HANDOFF | `uapge.website.generator` |
| Website generation workflow | PLAN_ONLY | `orchestration/workflows/uapge-website-generation.json` |
| Automated atlas-context retrieval | NOT IMPLEMENTED | Policy documented; no runtime resolver |
| Contextual design-token resolution | NOT IMPLEMENTED | Canonical design authorities exist; UAPGE adapter absent |
| Multi-page website generation | NOT IMPLEMENTED | Current generator is a starter scaffold |
| Browser, accessibility and performance QA | NOT IMPLEMENTED | Acceptance matrix documented |
| Production deployment adapter | NOT IMPLEMENTED | Delivery ownership mapped; website route absent |

## 2. Implementation phases

### Phase 0 — Repository consolidation and evidence baseline

**Status:** DOCUMENTED / REGISTERED

- [x] Reuse UAPGE instead of creating a second website-generation engine.
- [x] Reuse the canonical UAPGE Application Brief schema.
- [x] Register the current Web/PWA scaffold as a PARTIAL processing engine.
- [x] Register the generator as a manual-handoff plugin.
- [x] Add a plan-only workflow and block automatic execution until an adapter is available.
- [x] Connect all 28 active atlas identities to the Website Factory profile.
- [x] Deprecate the two historical atlas/workbench misclassifications.
- [x] Preserve source files and candidate provenance.
- [x] Add SHEED PowerHub brief and regression tests.

### Phase 1 — Atlas Context Resolver

**Priority:** P0  
**Status:** PARTIAL — read-only resolver implemented; automated plugin execution and atlas-content retrieval remain open

Tasks:
- `WEB-001`: IMPLEMENTED — read `registry/atlases.json` and `registry/relations.json` through a read-only interface; exact-head test pending.
- `WEB-002`: Select active atlas records from UAPGE brief domain, audience, locale and feature tags.
- `WEB-003`: IMPLEMENTED — apply bounded typed-relation traversal; default maximum depth 1, maximum depth 2; exact-head test pending.
- `WEB-004`: PARTIAL — emit canonical entry-document and evidence references; reading/retrieving atlas content remains open.
- `WEB-005`: IMPLEMENTED — produce a registry-versioned context manifest with atlas IDs, paths, matched tags and relation evidence; source hashes and retrieval timestamps remain open; exact-head test pending.
- `WEB-006`: IMPLEMENTED — exclude DEPRECATED, BLOCKED, UNKNOWN and REQUESTED entries by default; exact-head test pending.
- `WEB-007`: TESTS ADDED — verify hardware domain selection, 28/28 profile coverage, provenance references and deterministic output; exact-head CI pending.

Acceptance:
- No duplicate atlas content store.
- Every retrieved fact has a source reference.
- Unknown or missing source is represented as unresolved, not invented.
- Resolver is read-only and cannot mutate atlas registries.

### Phase 2 — Design and Interface Resolution

**Priority:** P0  
**Status:** PROPOSED

Tasks:
- `WEB-010`: Define a versioned design-profile reference, not a second token registry.
- `WEB-011`: Consume Contextual Style Engine outputs through a stable adapter contract.
- `WEB-012`: Resolve components and references from Design Resource Atlas.
- `WEB-013`: Apply Typography Atlas requirements for Persian/English mixed direction, shaping, line wrapping and fallback fonts.
- `WEB-014`: Define semantic color, spacing, type, motion, density and breakpoint tokens.
- `WEB-015`: Add contrast, focus, reduced-motion and responsive constraints to design-profile validation.

Acceptance:
- Design profile is reproducible and versioned.
- Tokens have provenance and license metadata where applicable.
- No arbitrary CSS or JavaScript is executed during token resolution.

### Phase 3 — Multi-page Static Website Generator

**Priority:** P0  
**Status:** PROPOSED; existing UAPGE generator remains the base

Tasks:
- `WEB-020`: Extend the current scaffold with route/page manifests.
- `WEB-021`: Add reusable semantic page sections and component templates.
- `WEB-022`: Add content collections, navigation and internal-link validation.
- `WEB-023`: Add SEO metadata, sitemap, robots and canonical URL templates.
- `WEB-024`: Add RTL/LTR route and component fixtures.
- `WEB-025`: Add local form handling adapters with explicit no-network defaults.
- `WEB-026`: Add static-site export profiles for HTML, PWA and ZIP package.
- `WEB-027`: Preserve no-overwrite, safe-path and no-generated-code-execution guarantees.

MVP acceptance:
- A 4–6 page marketing site can be generated from one valid brief.
- No backend or paid service is required for the base profile.
- Output is deterministic for the same brief, template version and assets.
- Generated content never invents prices, testimonials, certifications or business facts.

### Phase 4 — Quality and Verification Pipeline

**Priority:** P0  
**Status:** PROPOSED

Tasks:
- `WEB-030`: Integrate HTML validation.
- `WEB-031`: Integrate Playwright browser smoke tests.
- `WEB-032`: Integrate axe-core plus manual keyboard/accessibility checks.
- `WEB-033`: Add viewport matrix and screenshot evidence.
- `WEB-034`: Add Lighthouse performance checks and Core Web Vitals reporting.
- `WEB-035`: Add PWA install, service-worker update and offline-reload tests.
- `WEB-036`: Add dependency, license, secret, CSP and form-abuse checks.
- `WEB-037`: Store immutable QA results linked to source revision and artifact hash.

Acceptance:
- PASS requires exact-head evidence.
- Automated accessibility scans do not alone establish WCAG conformance.
- Browser, mobile, RTL and offline tests run against the generated artifact, not only the source template.

### Phase 5 — Artifact Packaging and Delivery

**Priority:** P1  
**Status:** PROPOSED

Tasks:
- `WEB-040`: Reuse Artifact Atlas output profiles and Delivery Control Plane manifests.
- `WEB-041`: Generate file inventory, SHA-256 manifest, license inventory and build metadata.
- `WEB-042`: Produce ZIP and static-host handoff packages.
- `WEB-043`: Add reproducible build metadata and versioned templates.
- `WEB-044`: Add backup/restore and rollback instructions.
- `WEB-045`: Require explicit approval for external upload, domain change and publication.

Acceptance:
- No second artifact registry or delivery lifecycle.
- Every release maps to an exact source revision and test report.
- Publish action is never implied by build success.

### Phase 6 — Provider and Platform Adapters

**Priority:** P1/P2  
**Status:** PROPOSED

Candidate adapter classes:
- Static hosting and Git-based deployment.
- CMS/content editing.
- Booking and lead-capture integrations.
- E-commerce provider integration.
- Full-stack app framework.
- External AI website builder handoff, including Website Maker/Emergent.

Each adapter requires a capability declaration, source/license review, authentication boundary, data-retention review, cost model, failure mode and conformance tests before status can become AVAILABLE.

Website Maker remains a hosted handoff only until a separate reviewed adapter exists. Do not treat its returned URL as a generated source repository or a deployed website.

## 3. Commercial MVP sequence

The lowest-risk first product is a local-first static website service:
1. Landing page, portfolio and 4–6 page business site.
2. Persian/English support, responsive design and SEO metadata.
3. Contact/interest form with no backend by default; optional approved form provider later.
4. ZIP/source handover and static-host deployment guide.
5. Optional paid add-ons: content updates, domain/hosting setup, analytics, booking and CMS.

Do not start the MVP with payments, user accounts, complex databases or a custom hosting platform. Those increase security, support and operating cost before product-market evidence exists.

## 4. Promotion criteria

A task moves from PROPOSED to IMPLEMENTED only when source, tests and reproducible output exist. It moves to VALIDATED only after exact-head CI and runtime acceptance evidence are attached. A provider adapter is AVAILABLE only after its execution, permission, failure and data-retention contracts are reviewed.

## 5. Explicit non-goals for the first release

- Reimplementing UAPGE.
- Copying all atlas content into a website-specific database.
- Creating a parallel plugin or processing-engine registry.
- Automatic external publishing.
- Running arbitrary generated scripts.
- Building a custom CMS, payment platform or hosting provider before the static MVP is proven.
