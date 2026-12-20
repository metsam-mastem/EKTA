# BOOKFORGE Integration Crosswalk

## Integration rule

BOOKFORGE owns book-specific editorial structure, composition, format generation, publication QA and release packaging. It consumes existing EKTA capabilities through stable references and versioned adapters. It does not duplicate their registries or execution authorities.

## Ownership and data exchange

| Existing subsystem | Existing owner | BOOKFORGE consumes | BOOKFORGE provides |
|---|---|---|---|
| CODE | Content lifecycle, campaign and distribution operations | Content metadata, approval state and channel-independent content references | Book publication metadata, release ID, artifact URIs and checksums |
| Typography Atlas | Type knowledge and script engineering | Script profiles, terminology, font behavior guidance and reference assets | Rendering defects, font coverage observations and book layout requirements |
| FontLab | Font source inventory, font engineering and font QA | Approved font files, family metadata, version and license evidence | Per-publication font usage and embedding report |
| JARYAN Creative Studio | Creative production and asset lineage | Approved cover art, illustrations and design assets | Placement, caption, crop and usage references |
| Media & Motion Foundry | Image/audio/video/motion production | Approved media derivatives and source provenance | Placement metadata and publication references |
| Knowledge Intelligence | Canonical concepts, evidence, sources and graph projections | Stable concept/source/evidence references and retrieval results | Book/chapter references and citation-use records |
| Plugin Orchestration | Tool inventory, policy and workflow planning | Approved adapter capability descriptors and permission decisions | Build-plan requests and execution evidence |
| EKTA Runtime | Shared local services, APIs and workspace | Project persistence and approved local execution interfaces | BOOKFORGE project/build/release records |

## Non-duplication constraints

- CODE remains the owner of channel-neutral content lifecycle and distribution workflows.
- BOOKFORGE owns book composition and publication-specific release records; CODE does not paginate or render books.
- FontLab remains the font build and QA authority; BOOKFORGE does not fork or reimplement font tooling.
- JARYAN Creative Studio and Media & Motion Foundry remain asset-production authorities.
- Knowledge Intelligence remains canonical for knowledge identity, source provenance and graph relations.
- Plugin Orchestration remains the permission and tool-execution policy authority.
- Book-specific schemas are permitted; parallel master taxonomy, generic asset registry, workflow engine or agent runtime are not.

## Approval boundaries

- Reading local project files and validating a manifest may be permitted by the local operator profile.
- Installing external toolchains, executing imported scripts, enabling network access, uploading manuscripts/assets, or publishing externally requires explicit scoped approval.
- A renderer adapter must not gain permission merely because it is present in a registry.
- A generated artifact does not grant copyright, font embedding, redistribution or publication rights.

## Integration maturity

All integrations above are specified as contracts or references only. No live CODE event integration, FontLab adapter, asset import adapter, Knowledge Intelligence resolver, Plugin Orchestration execution adapter or Runtime API is implemented by this BOOKFORGE deposit.
