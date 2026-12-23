# Audio Source Atlas and Acquisition Protocol

Assessment date: 2026-12-23  
Scope: openly licensed music, sound effects, original recordings and metadata acquisition for EKTA / ICI.  
Policy: source-level discovery is not a substitute for per-asset rights verification.

## 1. Executive result

The Upload-Post / Instagram audio interface is a catalog-reference interface, not a bulk music-download service. It can expose trending/search metadata, audio IDs and temporary preview references. An audio ID is not a file entitlement. Instagram licensed catalog music is licensed for platform-defined uses; Meta may mute audio when rights agreements change. Do not treat Instagram preview URLs as a license to archive or redistribute master recordings.

A separate legal acquisition route is available through open-license catalogs. The highest-confidence first acquisition candidate found in this research is the versioned CC0 Media Library release:
- 118 original Ogg Vorbis recordings;
- 256,956,282 audio bytes (about 245.1 MiB);
- 134 payload files, 257,120,538 bytes including catalogs and license notices;
- catalog declares CC0-1.0 per track and includes author, source, file path, byte count, duration, audio properties and SHA-256;
- release ZIP: https://github.com/jfpx/cc0-media-library/releases/download/music-v1/music-cc0.zip
- catalog: https://raw.githubusercontent.com/jfpx/cc0-media-library/music-v1/music/v1/catalog.json
- manifest: https://raw.githubusercontent.com/jfpx/cc0-media-library/music-v1/music/v1/manifest.json
- repository: https://github.com/jfpx/cc0-media-library

The catalog's rights notice is qualified: CC0 applies only to rights the affirmer holds and can waive; third-party rights may remain. Creator non-endorsement notes state that some included creators do not endorse NFT, AI/ML or direct resale of unmodified assets. Preserve those notices and do not use this collection for model training or direct resale. No listening-based loop certification is claimed.

## 2. Source inventory

| Source | Asset class | Discovery / download path | Credentials | Rights handling / constraints | EKTA priority |
|---|---|---|---|---|---|
| CC0 Media Library | Curated original music | Versioned ZIP + catalog + SHA-256 manifest | None indicated | Per-track CC0 declaration; retain license notices and creator caveats; verify hashes | P0 acquisition candidate |
| Openverse | Music and sound search index | Official API: https://api.openverse.org/v1/audio/ | Anonymous access; optional API key | Aggregator does not verify each work's license; verify original landing page; API terms prohibit scraping; rate/pagination limits | P0 discovery |
| Freesound | Sound effects, field recordings, snippets and some music | APIv2 search; original download endpoint | API key; OAuth2 for original-quality download | Per-sound CC license; CC0, CC BY and CC BY-NC are not interchangeable; API terms prohibit copying the full database | P0 effects / P1 music |
| Internet Archive Audio | Music, recordings, radio, field audio | Metadata API / original item files; credential-free for accessible files | Usually none for open items | Rights status varies by item; filter/inspect rights metadata; streaming-only and access-restricted items are not downloadable | P1 |
| Free Music Archive | Independent music | Track pages and downloads | Account requirements may vary | Free download does not mean unrestricted reuse; inspect each track's CC/public-domain terms | P1 |
| Wikimedia Commons | Music and sound recordings | Category/API + original file | None | Each file has its own license page; NC/ND restrictions can apply | P1 |
| MusOpen | Classical recordings and scores | Site download | Account; free tier limits apply | Recording rights vary; inspect individual work and territory | P2 |
| OpenGameArt | Game music, loops and effects | Asset pages and download links | Usually none | License is asset-specific; CC0 is not universal | P1 |
| Incompetech / Purple Planet / Scott Buckley / zero-project | Production music | Creator sites | Varies | Attribution and commercial-use conditions differ by creator/track | P2 |
| ccMixter / Jamendo | Independent and remix music | Track pages / catalog search | Varies | License and commercial-use conditions vary; verify per track | P2 |
| YouTube Audio Library | Creator music and sound effects | YouTube Studio | YouTube account | Use only within the library's stated terms; track attribution requirements vary | P2 |

## 3. Open-source acquisition tooling

### 3.1 Soundfetch

Repository: https://github.com/Losera/soundfetch  
License: MIT (repository license file).  
Observed project status: README identifies version 0.5.0 as a beta candidate under active review, not yet tagged or published to a package index. Linux / Python 3.10–3.13 are the stated CI support target.

Capabilities:
- CLI, Python API and MCP server;
- providers: Openverse, Internet Archive, Freesound and optional video provider;
- license-aware search filters;
- resumable downloads;
- append-only JSONL provenance manifest;
- dataset health reports, attribution output and optional WebDataset export.

Operational caveats:
- Openverse audio is downloaded from original third-party hosts; Openverse itself is an index, not the file host.
- Openverse does not verify that a work is correctly licensed or still available.
- Freesound original-quality downloads require OAuth2; API key alone is not sufficient for that endpoint.
- Soundfetch's optional video provider is not a reason to extract copyrighted music from social platforms.
- Evaluate the source code, tests, dependencies and security posture before integrating; pin an exact commit and isolate the tool.

### 3.2 Direct API references

- Openverse API: https://api.openverse.org/v1/ — audio search/detail endpoints support license, source, creator, tags, extension and duration filters.
- Freesound APIv2 overview: https://freesound.org/docs/api/overview.html — search, metadata and content descriptors; original downloads require OAuth2.
- Freesound API resources: https://freesound.org/docs/api/resources_apiv2.html
- Freesound API terms: https://freesound.org/help/tos_api/
- Freesound license FAQ: https://freesound.org/help/faq/
- Wikimedia free music guide: https://commons.wikimedia.org/wiki/Commons:Free_media_resources/Music/en
- Wikimedia free sound guide: https://commons.wikimedia.org/wiki/Commons:Free_media_resources/Sound

## 4. Rights-aware selection rules

1. CC0-1.0 and public domain are preferred for unrestricted project reuse, but still preserve provenance and check third-party/personality/trademark rights.
2. CC-BY requires attribution; generate the exact attribution from the asset's license and creator metadata.
3. CC-BY-SA adds ShareAlike obligations; verify compatibility with the intended output and distribution.
4. CC-BY-NC is not approved for commercial or monetized content.
5. CC-BY-ND is not approved for edits, remixes or transformations.
6. Unknown, missing, conflicting or dead license metadata means RIGHTS_UNKNOWN and blocks download into the approved asset pack.
7. A platform's licensed music catalog is not portable by default to other platforms, ads, commercial campaigns or offline redistribution.
8. No bulk scraping of Openverse, Freesound, social platform libraries or access-controlled repositories.

## 5. Acquisition state model

- DISCOVERED: result metadata located.
- LANDING_PAGE_VERIFIED: original source page inspected.
- LICENSE_VERIFIED: per-asset license and permitted use recorded.
- DOWNLOAD_AUTHORIZED: direct download is permitted by source terms and asset license.
- DOWNLOADED: bytes stored in staging.
- HASH_VERIFIED: SHA-256 matches source manifest or captured checksum.
- METADATA_NORMALIZED: tags, creator, duration, codec and sample properties normalized.
- APPROVED_FOR_USE: use case is compatible with license and platform.
- BLOCKED_RIGHTS_UNKNOWN: insufficient license evidence.
- BLOCKED_SOURCE_TERMS: source terms disallow the requested acquisition.
- DOWNLOAD_FAILED: network or source failure; retry is bounded and logged.

## 6. EKTA / ICI integration architecture

- ESPC: provider credentials, API transport, account capability and social-platform references.
- ICI: URL intake, media acquisition, archive, hash, provenance and authorized media processing.
- Audio Asset Registry: normalized metadata, license evidence, attribution, checksums and permitted-use scope. Extend existing ICI asset/provenance authorities; do not create a duplicate media archive.
- Soundfetch: optional isolated acquisition worker behind an adapter; never grant it unrestricted access to social account credentials.
- Approval: exact asset, intended use, destination platform, monetization status and transformation scope must be evaluated before publishing.
- Storage: large audio binaries belong in artifact/object storage or release assets, not Git source history. Git stores manifests, schemas, tests and source references.

## 7. First acquisition batch definition

Candidate: cc0-media-library/music-v1.

Expected payload from the upstream manifest:
- 118 Ogg audio files;
- 134 total payload files including catalog, license notices and supporting metadata;
- 257,120,538 payload bytes;
- per-file SHA-256 values in the manifest.

Required verification after download:
1. ZIP integrity test;
2. manifest file-count and byte-count reconciliation;
3. SHA-256 verification for every listed payload file;
4. compare the embedded catalog and manifest versions;
5. preserve license text and creator notices;
6. create EKTA acquisition ledger with source URL, release tag, capture timestamp, archive hash and per-file hashes.

Current execution state in this ChatGPT session: source/catalog/manifest inspected through public web records; binary ZIP download and checksum verification NOT RUN because the data-analysis file execution capability is temporarily unavailable. Do not report the archive as downloaded until a binary file exists and hashes pass.

## 8. Source evidence

- CC0 Media Library repository and release metadata: https://github.com/jfpx/cc0-media-library
- Catalog: https://raw.githubusercontent.com/jfpx/cc0-media-library/music-v1/music/v1/catalog.json
- Manifest: https://raw.githubusercontent.com/jfpx/cc0-media-library/music-v1/music/v1/manifest.json
- Soundfetch: https://github.com/Losera/soundfetch
- Openverse API: https://api.openverse.org/v1/
- Openverse about and licensing disclaimer: https://openverse.org/about
- Freesound API: https://freesound.org/docs/api/overview.html
- Freesound API terms: https://freesound.org/help/tos_api/
- Meta Instagram audio guidance: https://www.facebook.com/help/instagram/329208821595430/
