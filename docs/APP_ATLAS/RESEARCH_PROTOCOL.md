# Research Protocol and Source Standards

**Document ID:** EAA-DOC-RESEARCH-001  
**Status:** active protocol  
**Applies to:** every application candidate and every claim in the EKTA Application Atlas.

## 1. Research objective

Identify each app shown in the four supplied Android app-drawer captures, then build a reliable, reusable technical dossier. The atlas must distinguish what is visible in the screenshot from what is established about a product by independent evidence.

## 2. Identity resolution: mandatory order

1. Preserve the exact visible label, including truncation, script, punctuation and duplicate occurrences.
2. Record screenshot ID and a pixel-coordinate crop or region reference.
3. Search the exact label with likely publisher and Android context.
4. Prefer the official store listing or developer website to identify the product.
5. Capture the Android package ID, publisher/developer, product URL and store URL.
6. Cross-check the icon and label against the listing. If multiple matches remain, keep the record ambiguous.
7. Only then attach technical documentation, Git repositories, SDKs or model resources.

**Identity key:** prefer the Android package ID. If unavailable, use a stable official product URL plus publisher. Never merge records on display name alone.

## 3. Evidence hierarchy

| Tier | Source | Permitted use |
|---|---|---|
| A | Official developer website, official docs, official store listing, official source repository | Identity and first-party capability claims |
| B | Maintainer-owned GitHub/GitLab, official release notes, official support pages | Architecture, versions, integration, issues |
| C | F-Droid metadata, reputable technical documentation, standards bodies | Independent corroboration and licensing metadata |
| D | Community forums, Reddit, user reviews, videos | Usage patterns and reported limitations; label as community evidence |
| E | Search snippets, app directories, SEO pages, OCR guesses | Discovery only; never sole support for factual claims |

## 4. Claim-level provenance

Every factual claim must be stored as an individual evidence item:
- claim text;
- claim type (identity, feature, pricing, offline, API, privacy, license, platform, maintenance);
- source URL and source title;
- source owner/publisher;
- publication/update date when visible;
- access date;
- short supporting excerpt or exact page section;
- confidence and review status.

A product page does not automatically prove offline capability, source-code availability, API access, or a particular license. Each is a separate claim requiring evidence.

## 5. Research fields per app

Required research checklist:
- canonical product name and aliases;
- Android package ID and developer/publisher;
- official website and official store listing;
- product purpose and target user;
- core features and advanced features;
- input/output formats and import/export;
- supported OS/platforms and minimum Android version when published;
- account, network and cloud dependencies;
- offline behavior, separated by feature;
- API, SDK, CLI, webhooks and automation options;
- pricing, in-app purchases, subscription and region restrictions;
- privacy policy, permissions and data handling;
- source availability, repository ownership and license;
- releases, changelog, issue tracker and maintenance signals;
- related GitHub repositories and Hugging Face models/datasets/Spaces;
- alternatives and functional overlaps;
- EKTA integration opportunities, dependencies and risks.

## 6. GitHub and Hugging Face matching rules

A repository is **official** only when an official app website, developer account, store listing or repository organization links it, or the repository itself provides strong first-party ownership evidence. Similar names and search-result matches are not enough.

Record repository role separately:
- app source;
- SDK/API client;
- backend/service;
- plugin/extension;
- example/demo;
- documentation;
- community integration;
- unrelated name collision.

For Hugging Face, distinguish model, dataset, Space, organization and inference endpoint. Do not list a model merely because its name resembles an app.

## 7. Confidence scale

- **High:** exact package ID and publisher confirmed, with matching icon/name or official cross-link.
- **Medium:** strong product match but package ID or publisher evidence is missing.
- **Low:** label-only, OCR-only, icon-only or multiple plausible matches.

## 8. Status lifecycle

`CAPTURED → OCR_CANDIDATE → VISUALLY_CONFIRMED → IDENTITY_MATCHED → RESEARCHED → TECHNICALLY_REVIEWED → VERIFIED`

Alternative terminal states: `AMBIGUOUS`, `NOT_FOUND`, `DISCONTINUED`, `DUPLICATE_CONFIRMED`, `OUT_OF_SCOPE`.

A status must never advance without its required evidence. `VERIFIED` means the cited facts were checked; it does not mean the app was installed or penetration-tested.

## 9. Safety, legal and ethical constraints

- Do not redistribute proprietary APKs, paid content, private API keys, credentials or copyrighted source code without authorization.
- Link to upstream repositories; do not mirror source unless the license permits it.
- Record license and attribution obligations before copying any code into EKTA.
- Treat app permissions, privacy policies and security claims as untrusted until reviewed.
- Never execute unknown APKs or scripts as part of identity resolution.
- Do not bypass payment, authentication, DRM or access controls.

## 10. Quality gates

A candidate cannot be marked complete until:
1. screenshot observation is linked to a source image and coordinate/crop;
2. identity is resolved or explicitly closed as ambiguous/not found;
3. all nontrivial claims have sources;
4. repository ownership and license are verified;
5. duplicate review is complete;
6. JSON Schema and link checks pass;
7. a reviewer can reproduce the identification from the evidence trail.
