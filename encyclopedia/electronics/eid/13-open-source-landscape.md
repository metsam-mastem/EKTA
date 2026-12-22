# Open-Source Landscape for EID

**ID:** EKTA-EID-RESEARCH-0001 · **Revision:** 0.1.0 · **Status:** RESEARCHED — preliminary technical review · **Access date:** 2026-12-02

## Purpose
Identify reusable open-source ideas and adjacent tools without confusing them with EID's identity-verification responsibility. These projects are reference implementations, not approved dependencies.

## 1. Part-DB — inventory and part lifecycle

- Repository: https://github.com/Part-DB/Part-DB-server
- Documentation: https://docs.part-db.de/
- License reported by upstream: AGPL-3.0-or-later.
- Capabilities documented upstream: electronic-parts inventory, manufacturer/category/footprint metadata, datasheet and image attachments, parametric search, BOM/project management, audit/event history, API, supplier integrations and KiCad HTTP library integration.
- Architectural lesson: EID should distinguish a verified component identity record from a user's physical inventory stock item. A part identity may have multiple physical samples, storage locations, condition records and provenance.
- Potential future integration: optional export/import or API adapter for verified identity and datasheet metadata.
- Constraint: AGPL obligations and deployment/security requirements must be reviewed before embedding, modifying or distributing. Do not treat provider-enriched fields as primary identity proof.

## 2. TRACE Boardviewer — repair context and document workspace

- Repository: https://github.com/trace-boardviewer/trace-boardviewer
- Website/docs: https://trace-boardviewer.github.io/
- License reported by upstream README: MIT.
- Upstream describes offline board/PCB viewing, schematic and PDF attachment, cross-probing, local repair notes and optional scanned-PDF OCR. Its README states Windows x64 is the supported target and macOS/Linux builds are experimental at the reviewed release.
- Architectural lesson: board context, reference designators, nets, schematics and attached PDFs should be captured as linked evidence, not mixed into the component's canonical identity.
- Potential future integration: case evidence links, board-context attachment conventions, repair-note export.
- Constraint: it is not an authoritative component identification engine; platform/file-format validation is release-specific.

## 3. Canifol — technician workflow and SMD marking discovery

- Repository: https://github.com/invisiblelevel/canifol
- License badge in upstream README: MIT.
- Upstream README reviewed for release 1.7.0 describes Windows, Android and Linux builds; calculators, datasheet search, pinouts, SMD code search, BoardView, sketch pad and a beta bench simulator.
- The README reports a large SMD marking database and offline features. These are upstream claims and require independent testing before operational reliance.
- Architectural lesson: a mobile-first technician interface can combine reference lookup, calculations, pinout browsing and repair context.
- Potential future integration: optional marking-code discovery adapter, with every result revalidated against manufacturer primary sources.
- Constraints: datasheet search uses external provider APIs; upstream README notes API credentials are embedded at compile time in release builds. Review secret handling, provider terms, network behavior, database provenance, licensing of bundled datasets and update cadence before adopting. Offline capability does not mean all discovery data is locally complete.

## 4. KiCad Library Conventions — package and footprint naming

- Official conventions: https://klc.kicad.org/
- HTTP library developer docs: https://dev-docs.kicad.org/en/apis-and-binding/http-libraries/
- Architectural lesson: package/footprint naming should communicate function, package family, pin count, dimensions and relevant modifiers. KiCad organizes libraries primarily by function rather than manufacturer; this supports cross-manufacturer comparison.
- Potential EID use: package normalization and later export to ECAD. The manufacturer datasheet/package drawing remains authoritative where conventions conflict.

## 5. What EID should build itself

None of the above projects, by itself, replaces the required EID evidence and identity adjudication layer. EID's differentiating core should be:
- immutable observed-marking records with per-character alternatives;
- candidate identities with positive and negative evidence;
- exact MPN/suffix/package/datasheet applicability checks;
- source and claim provenance with page/table/figure anchors;
- independent identity, authenticity, condition and suitability decisions;
- a reproducible case workflow with explicit abstention;
- adapter boundaries so inventory, boardview, OCR and supplier tools can be replaced.

## 6. Adoption decision

No external project is a mandatory runtime dependency in EID 0.1.0. Keep the Git-native knowledge model authoritative. Evaluate each integration through a separate ADR covering license, security, maintenance, data provenance, platform compatibility, API stability, offline behavior and exit strategy.
