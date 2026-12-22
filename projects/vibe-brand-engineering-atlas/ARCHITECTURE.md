# VIBE Architecture

## 1. Architectural objective

Provide one canonical brand identity record from which strategy references, design tokens, logo variants, brand-book content, templates and deployment packages can be derived. Avoid independent copies of colors, typography or logo metadata across downstream artifacts.

## 2. Logical components

| Component | Responsibility | Owns |
|---|---|---|
| Intake & Brief | Capture business context, objectives, audience and constraints | Brief snapshot |
| Strategy Model | Positioning, promise, proof, personality and differentiation | Strategy record |
| Naming Workbench | Naming territories, linguistic screening and decisions | Name candidates and decision log |
| Identity Registry | Canonical identity and stable identifiers | Brand identity record |
| Logo Workbench | Logo concepts, geometry, lockups and responsive variants | Logo source references and specifications |
| Design Token Engine | Color, typography, spacing, shape, elevation and motion tokens | Token sets |
| Asset Pipeline | Deterministic generation, conversion and packaging | Asset files and manifest |
| Brand Book Composer | Structured guideline content and publication | Brand-book source and exports |
| QA Engine | Technical, visual, accessibility and provenance checks | Test evidence |
| Governance & Release | Review, approval, versioning and publication | Release record |
| Integration Adapters | Connect design, generation, storage and delivery tools | Adapter contracts |

## 3. Data flow

`Brief → Strategy → Naming → Identity Registry → Logo + Tokens → Applications → Brand Book → QA → Approval → Release`

All derived assets must record the identity version and source token revision used to generate them. A change to a canonical token invalidates or marks affected outputs as stale; it must not silently rewrite released artifacts.

## 4. Canonical data objects

- `BrandBrief`: purpose, market, audience, use cases, constraints, language and success criteria.
- `BrandStrategy`: category, positioning, promise, differentiators, evidence and voice.
- `NameCandidate`: spelling, pronunciation, language notes, semantic rationale and screening state.
- `BrandIdentity`: canonical name, identifiers, strategy reference, logo references, tokens, voice and governance metadata.
- `LogoVariant`: variant type, background mode, geometry, clear space, minimum size and source file.
- `DesignTokenSet`: color, typography, spacing, shape, elevation and motion tokens.
- `BrandAsset`: file path, MIME type, dimensions, checksum, source, license and generation parameters.
- `BrandBookSection`: section ID, content, asset references and approval state.
- `ValidationRun`: test suite, tool version, inputs, result and evidence.
- `BrandRelease`: immutable version, approved manifest, release notes and approval record.

The proposed JSON Schema is in `schemas/brand-identity.schema.json`. It is a v0.1 contract, not yet a production-wide EKTA canonical schema.

## 5. Interfaces

Adapters should expose capability-oriented operations, not vendor-specific behavior:

- `identity.read / identity.validate / identity.version`
- `logo.concept / logo.inspect / logo.export`
- `tokens.generate / tokens.validate / tokens.export`
- `assets.render / assets.convert / assets.package`
- `brandbook.compose / brandbook.render / brandbook.validate`
- `qa.run / qa.report`
- `release.prepare / release.approve / release.publish`

An adapter must declare supported formats, execution mode, network requirements, data retention, license, version, failure behavior and test evidence.

## 6. Storage and execution

- Git is the canonical record for schemas, documentation, prompt templates, manifests and reproducible configuration.
- Binary assets should use the existing EKTA asset/storage authority rather than creating a parallel storage service.
- Local-first processing is preferred for drafts and private client data. Cloud services require explicit data-flow and retention review.
- Build outputs are derived artifacts; source files and manifests remain traceable.
- Never commit API keys, client secrets, private fonts, unlicensed stock assets or confidential client materials.

## 7. Integration boundaries

- Typography/font catalogues: consume through a typography adapter; do not duplicate font-engine functionality.
- Creative Production: use for visual exploration and review boards; approved marks and exact text must be exported through deterministic tools.
- BOOKFORGE/document systems: consume approved Brand Book source; VIBE owns brand rules, not generic pagination.
- Asset Intelligence Registry: register generated and imported assets with provenance and checksums.
- Delivery Control Plane: publish approved packages through its existing delivery contract.
- Evidence and Knowledge Graph: record source-to-claim and asset-to-version relationships.

## 8. Failure and recovery

Every stage must be restartable from its last immutable input. Failed generation attempts remain in the run log. Re-running a stage creates a new run ID and output revision; it does not overwrite an approved release. Missing fonts, unsupported glyphs, invalid SVG, failed rasterization, inaccessible source URLs and license uncertainty must produce explicit failure or blocked states.
