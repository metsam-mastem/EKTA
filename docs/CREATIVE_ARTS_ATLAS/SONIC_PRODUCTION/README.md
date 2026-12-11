# CAEA Sonic Production Lab

**Document ID:** EKTA-DOM-CAEA-SONIC-0001  
**Revision:** 0.1.0  
**Status:** PROPOSED — workflow and product architecture  
**Parent:** Creative Arts & Engineering Atlas (CAEA), UKA-06  
**Scope:** AI-assisted music generation, sound identity, sonic assets, production workflow, rights, quality control and commercialization.

## 1. Purpose

The Sonic Production Lab defines a repeatable, evidence-aware workflow for creating original music and sound assets with AI music tools, including the ElevenLabs Music Maker integration. It turns a creative brief into a controlled production package rather than treating each generation as an isolated prompt.

The lab is a documentation and workflow proposal. It does not claim that EKTA currently executes the external plugin, stores generated audio, validates copyright, or delivers a commercial production service.

## 2. Entry points

- [System architecture](ARCHITECTURE.md)
- [Production workflow](PRODUCTION_WORKFLOW.md)
- [Prompt library](PROMPT_LIBRARY.md)
- [Product and commercialization model](PRODUCT_MODEL.md)
- [Source register](SOURCE_REGISTER.md)

## 3. Core production lifecycle

`BRIEF → CREATIVE DIRECTION → PROMPT / COMPOSITION PLAN → GENERATION → REVIEW → REVISION → RIGHTS CHECK → EXPORT → CATALOGUE`

Each stage records inputs, outputs, responsible actor, tool/model version, status and evidence. A generated file is not approved merely because generation succeeded.

## 4. Supported asset classes

| Asset class | Typical application | Acceptance focus |
|---|---|---|
| Brand sonic identity | Brand intro, sonic logo bed, product identity | Distinctiveness, repeatability, brand fit |
| Background score | Film, documentary, product video | Timing, emotional fit, dialogue clearance |
| Song / vocal track | Original lyrics, creator releases | Lyrics, vocal intelligibility, rights |
| Game / interactive score | Game loops, adaptive scenes | Loop points, transitions, state coverage |
| UI / device audio | Notifications, status cues, sound feedback | Recognition, loudness, fatigue, accessibility |
| Ambient / focus audio | Work sessions, installations | Long-duration comfort, consistency |
| Sound-art composition | Experimental and installation work | Artistic intent, spatial and technical requirements |

## 5. Governance and maturity

- Creative proposals remain `PROPOSED` until reviewed.
- Generated audio is an artifact, not proof of originality, legal clearance or technical quality.
- Record the exact model identifier, prompt, composition plan where available, generation date, output format and asset hash.
- Confirm the applicable subscription and usage terms for each intended commercial use.
- Do not use reference audio without authority to upload it. Audio Reference guides sound characteristics; it is not a guaranteed remix or genre-transfer mechanism.
- Do not imitate a living artist or request a copyrighted song reproduction.
- Keep source audio, generated output, edited master and delivery derivatives distinguishable.

## 6. Initial implementation boundary

**Included in this proposal:** documentation, production checklist, prompt patterns, asset metadata recommendations and a small commercial validation path.

**Not included:** plugin execution broker, API credential storage, automated rights determination, audio mastering, DAW integration, public asset hosting, royalty administration or sales claims.

## 7. Acceptance criteria for a future implementation

1. Every generation has a unique asset record and immutable prompt/model provenance.
2. Rights and intended-use review is mandatory before external publication.
3. Revisions preserve parent/derivative relationships and checksums.
4. Review criteria distinguish creative quality, technical quality and rights status.
5. The workflow can operate manually without assuming that a plugin call or paid API is available.


## 4. Asset and adapter contracts

- [Asset registry](ASSET_REGISTRY.md)
- [Asset record schema](../../../schemas/sonic-asset-record.schema.json)
- [Provider adapter schema](../../../schemas/sonic-provider-adapter.schema.json)
- [Asset record fixture](ASSET_RECORD_EXAMPLE.json)
- [Provider manifest fixture](PROVIDER_MANIFEST_EXAMPLE.json)
- [Acceptance tests](ACCEPTANCE_TESTS.md)
- [Runtime implementation plan](IMPLEMENTATION_PLAN.md)
