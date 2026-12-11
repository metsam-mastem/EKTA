# EKTA Integration Record — Universal LocalOS

**Project ID:** ULOS  
**Version:** 0.1.0  
**Integration status:** PROPOSED / FEATURE-BRANCH STAGING  
**Base:** `main` at `3cb231defecd012bcc6139142e7f9e9e92fc9deb`

## Repository placement
- Product implementation: `projects/universal-localos/`
- Project navigation: `projects/README.md`
- Cross-project boundary and decision: `docs/UNIVERSAL_LOCALOS/`

## Reuse and ownership
Universal LocalOS owns its MVP UI, domain module, workspace format, local persistence implementation, PWA shell and local test suite. EKTA-wide schemas, taxonomy, evidence, project governance, security and CI remain authoritative where applicable. This intake does not create a duplicate global plugin registry, agent runtime, workflow engine, identity service or SaaS control plane.

## Relationship to JARYAN OS
JARYAN OS is an existing broader user-space computing environment. Universal LocalOS is a bounded personal-workbench product. The projects remain independent. A future adapter may expose selected LocalOS capabilities to JARYAN OS only after an explicit ADR, versioned contract, threat model and acceptance tests are approved.

## Current evidence
- Source package extracted and inspected.
- `node --test tests/core.test.mjs`: 6 passed, 0 failed.
- Repository-wide CI: pending PR execution.
- Browser smoke test: NOT RUN.
- Android/Redmi target validation: NOT RUN.
- Offline service-worker validation: NOT RUN on a real browser.
- Security review: NOT RUN; known localStorage confidentiality limitation documented.

## Non-destructive integration rules
No existing canonical files are removed, moved or rewritten except the additive project index row. No changes are made to `main`. The feature branch is submitted for review; merge remains a separate approval decision.
