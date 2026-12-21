# EKTA What-Why-How Studio

**Version:** 0.1.0  
**Status:** IMPLEMENTATION CANDIDATE  
**App:** `apps/what-why-how-studio/index.html`  
**Data contract:** `schemas/what-why-how-case.schema.json`

## Purpose

What-Why-How Studio is a local-first guided workspace for turning an idea, proposal, system or engineering problem into a structured working case.

It operationalizes the questions already established in the EKTA Master Handoff:

1. **WHAT — چیستی:** What is the subject, what is it not, who is involved, and what crosses its boundary?
2. **WHY — چرایی:** Which real need justifies it, what value is expected, what alternatives exist, and what costs or assumptions remain?
3. **HOW — چگونگی:** Which architecture, components, flows, dependencies and failure modes realize the intended outcome?
4. **PROOF — اثبات:** Which claims, acceptance criteria, tests, evidence and limitations establish whether it works?
5. **DELIVERY — تحویل:** Which versioned artifacts, ownership, handover instructions and maintenance commitments are actually delivered?

PROOF and DELIVERY extend the three-question thinking loop into engineering assurance and product handover. They do not replace the existing EKTA evidence or delivery systems.

## Architecture and ownership

- The application is a standalone static browser interface with no external runtime dependencies.
- Working cases are drafts, not canonical encyclopedia concepts or approved decisions.
- Browser storage is device-local convenience storage, not a backup or encrypted vault.
- JSON import/export is the portable interchange path.
- The app does not write to GitHub, canonical registries, the encyclopedia, Delivery Control Plane or any remote service.
- Future integration must use the existing Workspace, canonical concept/claim/evidence schemas, graph, orchestration and Delivery contracts. It must not create parallel registries or lifecycle authorities.

## Run

Open `apps/what-why-how-studio/index.html` in a modern browser. No server is required for the local standalone page. A static local server may be used for development.

## User workflow

1. Create a case and state the subject and problem.
2. Complete WHAT, then WHY, then HOW.
3. Translate each important assertion into PROOF: acceptance criteria, tests and evidence.
4. Define DELIVERY artifacts and handover.
5. Run the built-in structural review. A complete form is not a verified engineering result.
6. Export JSON and retain it with the relevant project or workstream using the approved EKTA process.

## Data and status semantics

The JSON schema defines the working-case interchange contract. The status lifecycle is:

`DRAFT → IN_REVIEW → ACCEPTED`

A case may instead be `REJECTED` or `ARCHIVED`. The app does not automatically promote a case. In particular, `ACCEPTED` is a user-entered working status, not a Git merge, formal governance approval, test pass or production release.

Missing fields are visible incompleteness, not zero scores. A field being populated does not prove its contents. `NOT_RUN`, `BLOCKED`, `UNKNOWN` and limitations must remain explicit in future evidence integrations.

## Security and privacy

- Imported JSON is untrusted data and is parsed as data only.
- No imported code, HTML, scripts or executable content is evaluated.
- No analytics, cookies, external APIs, remote writes or account credentials are used.
- Local browser storage may be cleared by the user or browser; export important cases.
- Do not store secrets, credentials or sensitive personal information in a case.

## Acceptance and known limits

| Check | v0.1.0 status |
|---|---|
| Five-stage guided form | Implemented |
| Persian RTL responsive interface | Implemented |
| Browser-local draft persistence | Implemented |
| JSON import/export | Implemented |
| Structural completeness review | Implemented |
| Canonical EKTA record publication | Not implemented |
| Multi-user sync / remote persistence | Not implemented |
| Runtime API, graph or agent integration | Not implemented |
| Automated claim verification | Not implemented |
| Full accessibility audit and browser matrix | Not run |

## Next integration sequence

1. Register the application as a discoverable EKTA workspace capability.
2. Add a read-only adapter for canonical concepts, claims and evidence.
3. Add explicit links from case fields to existing canonical IDs and source revisions.
4. Integrate approved decision and workstream handoff without bypassing governance.
5. Use Delivery Control Plane for artifact manifests, integrity and acceptance evidence.
6. Add tests for data migration, import size limits, offline use and browser compatibility.

Do not implement a second canonical knowledge graph, evidence registry, delivery manifest or execution runtime.
