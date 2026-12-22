# Roadmap and Deliverables

## Stage 0 — Baseline and preservation
- [x] Inspect original HTML and preserve it as a legacy artifact in the local package.
- [x] Create V2 static portfolio package.
- [x] Record known content verification gaps.
- [ ] Import original V1 and V2 package artifacts into this EKTA project directory.

## Stage 1 — Product foundation
- [x] Philosophy, architecture, security and data model.
- [x] Create owner-console UI scaffold.
- [x] Initial claim JSON Schema.
- [x] Add dependency-free source smoke-check script.
- [x] Define conservative low-resource device tiers and Redmi Note 13 5G reference baseline.
- [x] Add open-source implementation atlas and source/license review policy.
- [x] Vendor JSON Resume schema 1.11.0 as an interoperability contract with MIT provenance.
- [x] Add native IndexedDB workflow journal and interrupted-job marking.
- [ ] Add broader domain schemas and validators.
- [ ] Add runtime validation with a pinned JSON Schema validator and migration tests.
- [ ] Execute the updated smoke checker in CI and add browser/device automation.
- [ ] Add browser automation and accessibility tests.
- [ ] Test IndexedDB persistence, quota failure, blocked upgrades and process-kill recovery in real browsers.

## Stage 2 — Content engine
- [ ] Canonical profile and project records.
- [ ] Evidence vault with provenance.
- [ ] CV/portfolio export templates (PDF, HTML, Markdown).
- [ ] Public publication generator with field allowlist.

## Stage 3 — Identity and permissions
- [ ] Register Google OAuth client and configure exact redirect URIs.
- [ ] Implement server-side OIDC verification and owner email allowlist.
- [ ] Session, CSRF, rate limits, audit log and recovery.
- [ ] Verified guest invitations with expiry and revocation.

## Stage 4 — GitHub integration
- [ ] Register GitHub App.
- [ ] Install on EKTA only.
- [ ] Read-only repository contents permission initially.
- [ ] Branch/commit/PR workflows; explicit approval for writes and merge.
- [ ] Sync conflict handling and rollback.

## Stage 5 — Agentic workflows
- [ ] Evidence auditor and project curator.
- [ ] Draft change proposals and automated validation.
- [ ] Approval queue and policy enforcement.
- [ ] Scheduled checks only after owner-configured scope and schedule.
- [ ] Audit/replay and kill switch.

## Stage 6 — Offline and Android
- [x] Add static-only owner-console service-worker cache (API paths bypass cache).
- [x] Add owner-console PWA manifest.
- [ ] Verify public-only offline cache on physical devices.
- [ ] Native wrapper build and OS-backed secure storage.
- [ ] Android share/export intents and local backup.
- [ ] Private offline vault only after threat model and encryption review.
- [ ] Signed APK/AAB build and installation test.

## Release gates
No stage is considered production-ready until tests are executed and evidence is attached. Authentication, Google sign-in, GitHub writes, Android build and deployment are currently NOT RUN/BLOCKED pending configuration.
