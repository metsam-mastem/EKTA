# MIV / EKTA Research Atlas — GitHub + Nature
**Research snapshot:** 2026-12-19  
**Target:** Meysam Identity Vault (MIV), inside EKTA  
**Method:** selected public repository READMEs, architecture/specification/security/source files, license files, and accessible Nature/Springer Nature research pages. This is a focused technical reconnaissance, not a complete audit of every dependency or commit in the upstream projects.

## 1. Executive synthesis

MIV should remain a **local-first, evidence-backed professional identity system** with optional online discovery and federation—not become a clone of LinkedIn or a single monolithic social app.

The strongest reusable ideas found:

1. **Canonical identity + provenance + explicit conflict resolution** from Portfolio Engine.
2. **Audience-specific views + self-hosted SQLite + scoped sharing** from Facet.
3. **Portable, independently verifiable identity/feed records** from Open Social Network Core.
4. **Control proofs, signed claims, and carefully separated key purposes** from creds.id.
5. **Federation as an optional gateway**, not a prerequisite, from FediProfile / ActivityPub.
6. **Transparent, human-governed recommendations** informed by Nature/Springer Nature research: separate context from inferred situation, explain ranking, expose evidence, allow correction/appeal, and evaluate fairness rather than optimizing engagement alone.

No upstream repository should be copied wholesale into MIV. Reuse should be by adapter, schema mapping, protocol compatibility, or isolated module after dependency, license, security, and maintenance review.

## 2. GitHub repository reconnaissance

### 2.1 Portfolio Engine — canonical profile, evidence and conflict resolution
Repository: https://github.com/NITISH-R-G/Portfolio  
Files inspected: `README.md`, `docs/standard.md`, `docs/identity.md`, `LICENSE`  
License: MIT.

**Observed implementation/design**
- A versioned portable `portfolio.json` is the canonical artifact; the website is one renderer.
- The document preserves unknown extensions to avoid destructive round-trips.
- Claims preserve source, kind, observation time, and evidence.
- Distinguishes `reported`, `document/extracted`, `stated`, `verified`, and `inferred`; these labels are not interchangeable.
- Conflict policies distinguish union, newest, first, and preferred attributes.
- Source imports are layered so connector refreshes do not overwrite owner edits.
- Integrations fail independently and report their own health; unavailable APIs are not silently scraped.
- Search can use local browser embeddings, while similarity is explicitly not treated as evidence.

**MIV decision**
Adopt the *data-model principles*, not its implementation wholesale:
- Add a claim/evidence layer beside the existing MIV profile.
- Give every claim a stable ID, source URI/type, observedAt, claimKind, visibility, and optional evidence pointer.
- Keep owner-authored overrides separate from imported claims.
- Add a conflict queue; never silently select a conflicting employment date/title or qualification.
- Use explicit source-health states and independent connector failure handling.
- Preserve unknown fields under a versioned extension namespace.

**Caution**
A public API response proves only that a source returned a value; it does not prove that the value is true or current. Do not display `reported` as `verified`.

### 2.2 Facet — self-hosted profile and audience-specific presentations
Repository: https://github.com/jesposito/Facet  
Files inspected: `README.md`, `docs/SECURITY.md`, `LICENSE`  
License: MIT.

**Observed implementation/design**
- Self-hosted profile, work history, projects, writing and talks stored in SQLite and uploads.
- Audience-specific “facets” let one source of truth produce separate recruiter, conference, client or project views.
- Public, unlisted, expiring, password-protected and private views.
- GitHub project import, résumé import, feeds, export, scoped REST API and signed webhooks.
- Optional AI providers include remote and local Ollama; optional integrations are separately disclosed.
- Security documentation is unusually explicit about owner accounts, server authorization, secret storage, visitor logging and third-party data flows.

**MIV decision**
Adopt the audience-view model: one canonical profile, multiple purpose-specific presentations (public portfolio, recruiter résumé, collaboration dossier, private owner console). Treat every share as a grant with recipient/purpose/expiry/revocation/audit. Keep sensitive data server-side where possible. Use SQLite as the first small authenticated server store candidate, not PocketBase or Facet as a mandatory dependency.

**Caution**
Facet is a mature, broad application with a Go/PocketBase/Svelte stack. MIV is intentionally dependency-light. Study its security contracts and UX; do not import its entire stack without a separate cost/maintenance decision. Its own security guide states that profile content is stored unencrypted in the database and depends on server security.

### 2.3 Open Social Network Core — portable signed social records
Repository: https://github.com/Open-Social-Network/open-social-network-core  
Files inspected: `README.md`, `docs/protocol-v0.1.md`, `LICENSE`  
License: MIT.

**Observed protocol**
- Identity and feed can be ordinary JSON files on static hosting.
- Durable identity is a keypair; a handle is a human-readable pointer, not the trust anchor.
- Posts and public actions are signed; canonical JSON rules are specified.
- Follows can be exported as portable records.
- Aggregators can verify signatures and merge feeds chronologically.
- Ranking, moderation, indexing and discovery are intentionally independent layers.
- Static hosting and optional write adapters are possible; an implementation can be read-only where writes are unavailable.

**MIV decision**
Design an optional export adapter for public profile, signed public activity and portable follows. Do not replace MIV's local private relationship database with public follow files. Keep blocks, private connections, recipient-specific grants, moderation state and private posts outside public protocol exports. Add a protocol compatibility test suite before enabling federation.

**Caution**
Signed data proves control of a signing key at signing time; it does not prove legal identity, professional competence, honesty or truth of the content. Public follows/actions can leak social graph information. Key rotation and recovery are hard requirements before production use.

### 2.4 creds.id / creds-app — proof of account control and key lifecycle
Repository: https://github.com/p2p-solidarity/creds-app  
Files inspected: `README.md`, `packages/shared/src/derive.ts`, `packages/shared/src/deviceproof/index.ts`, `LICENSE`  
License: Apache-2.0.

**Observed implementation/design**
- The app distinguishes a portable root identity from device storage and transport/signing keys.
- BIP-39 validation, HKDF-SHA256 with purpose-specific labels, and curve-specific key derivation are explicit.
- A separate HKDF label derives a portable backup key; identity and backup key material are not reused as the same purpose.
- The README distinguishes “control of an account/domain/key” from a claim about a person's real-world identity.
- Proof layers include platform signatures, issuer attestations, device attestation and a viewer's own fetch.
- It emphasizes recovery and key lifecycle rather than treating keys as a one-time setup detail.

**MIV decision**
Use this as a design reference for a future *optional verification wallet*, not as a requirement for the first MIV release:
- Add verification states such as self-asserted, source-reported, account-control-proven, issuer-attested and independently verified.
- Make the exact proof and issuer visible from each badge.
- Design key rotation, revocation and recovery before exposing signing features.
- Keep private signing keys off the server and never ask users to paste recovery phrases into MIV.
- Consider WebAuthn/passkeys for account authentication; do not confuse a passkey login with a signed professional credential.

**Caution**
The cryptographic code is security-sensitive. Any reuse requires pinned dependency review, test vectors, independent cryptographic review and threat modelling. A device attestation is not a proof of one unique human.

### 2.5 FediProfile — optional ActivityPub bridge
Repository: https://github.com/tryvocalcat/fediprofile  
File inspected: `README.md`.

**Observed**
- A profile is an ActivityPub actor discoverable from Mastodon/Pleroma/Misskey.
- It can publish selected GitHub Atom and RSS/Atom activity as Notes.
- It supports public tags and indexed tag discovery, profile management and self-hosting.
- It relies on Mastodon sign-in and a .NET application/SQLite deployment.

**MIV decision**
Keep ActivityPub as a later opt-in bridge. Start with one-way publication of explicitly public profile updates and project activity; do not sync private MIV connections or confidential work. Add allowlists, rate limits, deletion propagation policy, moderation and an explicit preview/consent step.

**Caution**
A public feed bridge can amplify stale, low-quality or sensitive activity. Federation is a distribution mechanism, not identity verification.

### 2.6 ProFed — federated professional network reference
Repository mirror: https://github.com/ProFed-social/ProFed  
Canonical project link in README: https://codeberg.org/ProFed/ProFed  
Files inspected: `README.md`, `docs/architecture_outwards.md` (public documentation surfaced in search).

**Observed**
- Professional profiles are modelled as ActivityPub Person actors with CV extensions.
- Job postings and opportunity exchange are intended as federated ActivityPub objects.
- The GitHub README explicitly describes functional components as not yet implemented and identifies the GitHub repo as a mirror.
- README declares AGPL-3.0-or-later for implementation and MIT for protocol/architecture documentation.

**MIV decision**
Use the profile/CV-over-ActivityPub concept as a future interoperability mapping only. Do not adopt ProFed code as a dependency at this stage: its README reports an early/in-progress implementation and the AGPL code license has materially different distribution obligations from the MIT/Apache projects above.

## 3. Cross-repository architecture map

| Concern | Best reference | MIV action |
|---|---|---|
| Canonical professional profile | Portfolio Engine | Versioned profile + claims + provenance |
| Conflicting facts | Portfolio Engine | Explicit owner conflict resolution |
| Audience-specific views | Facet | Purpose-scoped profile projections |
| Local/self-hosted storage | Facet | SQLite + FTS5 server adapter; local IndexedDB remains offline mode |
| Portable social graph | Open Social Network Core | Export adapter for public follows only |
| Signed posts/actions | Open Social Network Core | Optional public proof layer after key lifecycle design |
| Account-control proof | creds.id | Evidence-backed verification badges |
| Key derivation/recovery | creds.id | Study, do not copy without review |
| Federation | FediProfile / ProFed | Optional gateway, later milestone |
| Recommendation governance | Nature / Springer Nature research | Explainable, fair, user-controllable discovery |

## 4. Nature and Springer Nature research

### 4.1 Algorithmic systems, human agency and platform research
Article: “Algorithmic systems, human agency and the future of platform research”  
Journal: *Nature Computational Science*, 2026, 6, 923–938. Published 21 September 2026.  
Link: https://www.nature.com/articles/s43588-026-01038-1

The search-visible abstract frames algorithmic curation as necessary at platform scale while raising concerns that ranking/recommendation can amplify problematic content or reinforce existing beliefs. The Nature page could not be opened by the research browser in this pass; therefore this atlas records only the bibliographic metadata and abstract-level framing, not detailed claims from the full article.

**MIV implication:** ranking is a governance feature, not a neutral utility. Keep a chronological feed available, expose why a result is shown, let users change ranking mode, and provide controls to mute, block, correct and contest recommendations.

### 4.2 Fairness in recommender systems: research landscape and future directions
Article: Deldjoo et al., *User Modeling and User-Adapted Interaction*, 34, 59–108 (2024); published online 24 April 2023.  
Link: https://link.springer.com/article/10.1007/s11257-023-09364-z

The open-access review surveys more than 160 scholarly publications. Its abstract and introduction emphasize that recommender fairness has multiple dimensions and that technical work often uses abstract metrics without sufficiently discussing the normative meaning of “fair” in a particular application.

**MIV implication:** do not reduce professional opportunity or profile visibility to a single opaque “quality score”. Define the affected stakeholders and fairness goal for each ranking feature. Measure exposure and false-negative effects across relevant groups only where lawful, necessary and privacy-preserving; do not infer protected attributes to personalize professional discovery.

### 4.3 Trust-aware federated user representation learning
Article: Rawat & Rajavat, “Trust-Aware Federated User Representation Learning for Privacy-Preserving and Carbon-Optimized Personalized Recommendation in Large-Scale Social Platforms”, *Human-Centric Intelligent Systems* 6, 219–243 (2026), published 23 March 2026.  
Link: https://link.springer.com/article/10.1007/s44230-026-00145-6

The open-access article proposes TA-FURL, combining probabilistic trust inference, federated optimization, contrastive learning and carbon-aware client selection. Its abstract reports experiments on MovieLens-1M, Epinions and CiaoDVD, including improvements against the tested federated baselines. These are the paper's reported results, not an independent replication or a guarantee for MIV.

**MIV implication:** federated learning is not a first-release requirement. MIV should first minimize collected data, keep private profile/interaction data local, and provide transparent user controls. Consider federated learning only if a real cross-user learning need emerges, with a clear threat model, secure aggregation, opt-in, communication/energy budget and reproducible evaluation.

### 4.4 Situation-aware recommender systems
Article: Aliberti, D’Aniello & Gaeta, “Situation-aware recommender systems: a systematic review and framework for trustworthy recommendations”, *Artificial Intelligence Review* 59, article 101 (2026), published 29 January 2026.  
Link: https://link.springer.com/article/10.1007/s10462-026-11503-y

The review distinguishes **context** (observable cues such as time, location, device or social setting) from **situation** (a synthesized state involving goals, constraints and environmental conditions). It uses Endsley's three-level situation-awareness model—perception, comprehension and projection—and argues for transparency, reliability, fairness, privacy, robustness, controllability and human oversight.

**MIV implication:** never infer a user's career goal from one click or one search. Separate:
- observed context (explicitly provided or consented),
- inferred situation (model hypothesis with confidence and expiry),
- user-confirmed goal (authoritative for personalization).
Show and allow correction of inferred context. Do not silently use location, activity or sensitive data to rank people or opportunities.

## 5. Derived MIV architecture decisions

### 5.1 Three truth layers
1. **Identity facts:** the user's canonical, versioned profile.
2. **Evidence claims:** who/what source reported, extracted, stated or verified each fact, and when.
3. **Presentation projections:** public, recruiter, client, collaboration and private views derived from the first two layers under explicit access grants.

A presentation must never silently become the canonical source of truth.

### 5.2 Trust is multidimensional
Do not store one global reputation number. Keep separate evidence dimensions:
- account-control proof,
- issuer-attested credential,
- work/project evidence,
- peer endorsement with context,
- owner self-assertion,
- source freshness,
- dispute/revocation state.

Each badge must say exactly what was checked, by whom, when, and what it does not prove.

### 5.3 Discovery and recommendations
- Deterministic exact ID/handle matching first.
- Explainable lexical/skill/project matching next.
- Optional semantic similarity as a discovery aid, never as evidence.
- Chronological mode always available.
- No engagement-maximizing ranking as default.
- Display “why this result” and “why not others” where practical.
- Add block/mute/report, correction and appeal mechanisms before global discovery.
- Treat opportunity matching as a separate product feature with its own fairness evaluation.

### 5.4 Local-first deployment
- Offline MIV remains usable without a server.
- Optional self-hosted API: SQLite + FTS5 initially, with migrations and server-side authorization.
- Public profile publication is a separate opt-in projection.
- Federation is a gateway adapter, not the canonical storage layer.
- Remote AI is disabled unless explicitly enabled; local AI is an optional adapter, not a prerequisite.
- Do not introduce federated learning or vector databases before a measured need exists.

## 6. Implementation backlog derived from this research

| ID | Priority | Task | Acceptance criteria |
|---|---|---|---|
| MIV-R01 | P0 | Claims/evidence schema | Claim kinds, provenance, observedAt, visibility, evidence refs, stable IDs |
| MIV-R02 | P0 | Conflict resolver | Union/newest/preferred policies; owner resolution; imports never overwrite overrides |
| MIV-R03 | P0 | Audience projection engine | Public/recruiter/client/private views with recipient, purpose, expiry, revoke and audit |
| MIV-R04 | P1 | Verification badge model | Exact proof type, issuer, checkedAt, expiry/revocation and limitations |
| MIV-R05 | P1 | Explainable discovery | Why matched, deterministic ranking, chronological mode, block/mute/report |
| MIV-R06 | P1 | Resume interchange | Map to JSON Resume without losing MIV evidence/extensions |
| MIV-R07 | P2 | Signed public export | Canonical serialization, key rotation/recovery, interoperability vectors |
| MIV-R08 | P2 | ActivityPub gateway | Explicit opt-in, public-only allowlist, moderation and deletion policy |
| MIV-R09 | P2 | Recommendation fairness evaluation | Documented goal, metrics, subgroup/privacy rationale, appeal and audit |
| MIV-R10 | Deferred | Federated learning | Only after demonstrated value, opt-in and threat/energy evaluation |

## 7. License and reuse notes

- Portfolio Engine: MIT.
- Facet: MIT.
- Open Social Network Core: MIT.
- creds-app: Apache-2.0.
- ProFed implementation: AGPL-3.0-or-later according to its README; protocol/architecture docs are stated as MIT.
- FediProfile: license was not independently inspected in this pass; do not copy code until its current LICENSE and dependency licenses are checked.

These are repository-level observations, not a complete transitive dependency or file-by-file license audit. Retain copyright/license notices and check submodules, vendored code, generated assets and bundled dependencies before copying anything.

## 8. Research limitations and next validation

- Repository review was selective; this is not a full security audit, issue/commit history audit or deployment test.
- No upstream code was copied into MIV in this research pass.
- The Nature Computational Science article page was inaccessible to the browser; only its search-visible bibliographic metadata and abstract framing were used.
- Springer Nature articles were accessible; findings above are abstract/introduction-level synthesis, not a systematic review by MIV.
- Verify current maintenance, tags/releases, dependency advisories and exact per-file licenses before adoption.
- Run prototype comparisons for portfolio import, profile projection, signed export and search ranking before committing to a library or protocol.

## 9. Source register

### GitHub
- Portfolio Engine — https://github.com/NITISH-R-G/Portfolio
- Portfolio Standard — https://github.com/NITISH-R-G/Portfolio/blob/main/docs/standard.md
- Canonical identity/conflict resolution — https://github.com/NITISH-R-G/Portfolio/blob/main/docs/identity.md
- Facet — https://github.com/jesposito/Facet
- Facet security — https://github.com/jesposito/Facet/blob/main/docs/SECURITY.md
- Open Social Network Core — https://github.com/Open-Social-Network/open-social-network-core
- Protocol v0.1 — https://github.com/Open-Social-Network/open-social-network-core/blob/main/docs/protocol-v0.1.md
- creds-app — https://github.com/p2p-solidarity/creds-app
- FediProfile — https://github.com/tryvocalcat/fediprofile
- ProFed GitHub mirror — https://github.com/ProFed-social/ProFed
- ProFed canonical project — https://codeberg.org/ProFed/ProFed

### Nature / Springer Nature
- Nature Computational Science (2026) — https://www.nature.com/articles/s43588-026-01038-1
- Fairness in recommender systems (2024) — https://link.springer.com/article/10.1007/s11257-023-09364-z
- Trust-aware federated recommendation (2026) — https://link.springer.com/article/10.1007/s44230-026-00145-6
- Situation-aware recommender systems (2026) — https://link.springer.com/article/10.1007/s10462-026-11503-y
