# UAPGE Website Pipeline and Quality Assurance

**Profile:** `uapge.profile.website`  
**Version:** 0.1.0  
**Status:** DOCUMENTED — target pipeline; only the initial Web/PWA scaffold is implemented

## 1. End-to-end workflow

```mermaid
flowchart TD
  A[Discover request and constraints] --> B[Resolve source evidence and canonical knowledge]
  B --> C[Compile UAPGE Application Brief]
  C --> D[Validate schema and unresolved fields]
  D --> E[Resolve design and typography profile]
  E --> F[Select architecture and target route]
  F --> G[Check adapter, host and policy]
  G --> H[Generate Web/PWA scaffold]
  H --> I[Static and structural QA]
  I --> J[Browser, accessibility and performance QA]
  J --> K[Security and integration QA]
  K --> L[Package through AEDS / Delivery]
  L --> M[Approval and publication]
  M --> N[Handover and maintenance]
```

A failed or blocked gate stops promotion. A successful stage does not imply that later stages passed.

## 2. Stage contracts

| Stage | Input | Output | Canonical authority |
|---|---|---|---|
| Discover | User request, existing project context | Requirements candidate | UPDS / UAPGE |
| Evidence | Topic, sources, canonical records | Evidence bundle | Source/evidence contracts, RAG |
| Brief | Approved requirements | UAPGE Application Brief | `schemas/uapge-app-brief.schema.json` |
| Design | Brand/context, audience, content direction | Design profile reference | Contextual Style Engine, Design Resource Atlas |
| Architecture | Brief, target and constraints | Route plan | UAPGE, Software Intelligence |
| Policy | Requested capabilities and risk | Approved/denied plan | Plugin Orchestration |
| Generate | Valid brief and selected adapter | Web/PWA source scaffold | UAPGE |
| QA | Generated source and test plan | Test report and deviations | UAPGE + approved QA adapters |
| Package | Verified source/output | Artifact manifest and bundle | AEDS + Delivery Control Plane |
| Publish | Verified delivery + approval | Published release reference | Delivery Control Plane |
| Maintain | Release, telemetry and support policy | Change and incident records | Project lifecycle / delivery governance |

## 3. Website class and route matrix

| Website class | Typical architecture | Initial UAPGE support |
|---|---|---|
| Single-page landing page | Static HTML/CSS/JS | Scaffold only |
| Multi-page marketing site | Static site generator / framework | Not implemented as a multi-page route |
| Portfolio | Static site / CMS | Scaffold only |
| Documentation site | Static docs generator | Not implemented |
| Blog / editorial | Static generator or CMS | Not implemented |
| E-commerce | Store platform / full-stack service | Not implemented |
| Booking / reservation | Web app + backend integration | Not implemented |
| Dashboard / SaaS | Frontend + API + auth + database | Not implemented |
| Offline PWA | Web app + manifest + service worker | Initial scaffold implemented; offline runtime unverified |
| Mobile wrapper | Web app + Android/iOS adapter | Android route belongs to JAF; not active here |

A route is selectable only when a real adapter declares the required capabilities and compatibility. Naming a framework in a prompt does not establish support.

## 4. Quality assurance matrix

| QA domain | Minimum checks | Evidence |
|---|---|---|
| Requirements | All required pages, sections, functions and CTA mapped to brief | Requirements traceability |
| Content integrity | No invented prices, claims, reviews, credentials or contact details | Content review |
| HTML structure | Valid document, semantic landmarks, heading hierarchy, unique IDs | Validator output |
| Responsive layout | Small mobile, large mobile, tablet, desktop and wide desktop | Browser screenshots and viewport results |
| RTL/LTR | Direction, punctuation, mixed-script tokens, forms and navigation | Persian/English fixture results |
| Accessibility | Keyboard, focus, names/labels, contrast, target size, zoom, reduced motion | Automated + manual WCAG review |
| Performance | LCP, INP, CLS; image/font payload and render blocking | Lighthouse/field metrics |
| Security | CSP and headers where hosted, no secrets, safe links, dependency review, form abuse controls | Security report |
| Privacy | Data minimization, consent, retention, privacy notice and processor review | Privacy checklist |
| SEO | Title, description, canonical, robots, sitemap, structured data where appropriate | Crawl and metadata report |
| Functionality | Navigation, forms, validation, errors, persistence and offline behavior | Browser test results |
| PWA | Manifest, icons, installability, service-worker scope, cache update and offline fallback | Browser/runtime report |
| Delivery | Exact inventory, SHA-256, license manifest, reproducible package and handover | AEDS/Delivery evidence |

## 5. Reference targets

### Accessibility

Use WCAG 2.2 Level AA as the default engineering target unless the product or applicable regulation requires a different profile. WCAG defines testable success criteria across perceivable, operable, understandable and robust content; conformance applies to complete pages and their responsive variations. Do not claim conformance from an automated scanner alone.

Reference: [W3C WCAG 2.2 Recommendation](https://www.w3.org/TR/WCAG22/).

### Performance

Use the current Core Web Vitals field targets as the default performance objective:
- LCP ≤ 2.5 seconds;
- INP ≤ 200 milliseconds;
- CLS ≤ 0.1.

Measure at the 75th percentile, segmented by mobile and desktop where field data is available. Lab scores are diagnostic evidence, not a substitute for field measurements.

Reference: [web.dev — Core Web Vitals](https://web.dev/articles/vitals).

## 6. Test layers

| Layer | Planned tools / method | State |
|---|---|---|
| Brief schema | Existing JSON Schema validator | Implemented in UAPGE |
| Generator unit tests | pytest / unittest | Existing focused tests; exact-head run not performed in this work session |
| HTML validation | Nu HTML Checker or equivalent | Not integrated |
| Accessibility | axe-core + manual keyboard/screen-reader review | Not integrated |
| Browser E2E | Playwright or equivalent | Not integrated |
| Performance | Lighthouse + field telemetry | Not integrated |
| PWA/offline | Real browser install, cache update and offline reload | Not integrated |
| Security | Dependency, headers, CSP, secret and form-abuse review | Not integrated |
| Delivery integrity | Existing AEDS / Delivery Control Plane | Reuse; target website pipeline not verified end-to-end |

## 7. Failure and status semantics

- `PASS`: operation ran and acceptance evidence is attached.
- `FAIL`: operation ran and did not meet its acceptance criterion.
- `BLOCKED`: required prerequisite, permission, toolchain or approval is absent.
- `NOT RUN`: no execution evidence exists.

A missing browser, unavailable deployment adapter or absent provider credential is not a PASS and must not be hidden as a warning.

## 8. Release gate

No website is publishable until:
1. the source revision and build profile are pinned;
2. all required QA checks have explicit outcomes;
3. critical defects are resolved or formally accepted;
4. artifact inventory and checksums are generated;
5. licensing and privacy obligations are reviewed;
6. the destination and publication action are explicitly approved;
7. the handover includes source, limitations and recovery instructions.
