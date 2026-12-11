# Open-Source, Provenance and Intellectual-Property Policy

**Status:** Proposed subsystem policy; repository-wide license remains undecided.

## 1. No implied permission

EKTA is publicly visible, but its repository-wide license is currently undecided. Public visibility does not grant permission to copy, modify, redistribute or commercially use code, CAD, PCB layouts, datasets, model weights, images or documentation.

Each upstream project retains its own license and terms. No project is marked reusable until the exact license file and relevant assets are inspected.

## 2. Source record requirements

Record:
- canonical URL and repository owner/name;
- release, tag, commit SHA or paper edition;
- access date;
- author/maintainer and source type;
- exact files/assets considered;
- SPDX license identifier or `NOASSERTION` pending review;
- patent, attribution, share-alike, trademark and commercial-use notes where relevant;
- dependencies and their licenses;
- source integrity/hash where appropriate;
- claims supported and limits of evidence.

## 3. Reuse classes

- **REFERENCE_ONLY:** cite and describe; do not copy source assets.
- **REUSE_REVIEW_REQUIRED:** potentially reusable, but license or provenance review incomplete.
- **APPROVED_FOR_ADAPTATION:** exact license and compatibility reviewed; retain notices and required attribution.
- **INCOMPATIBLE:** do not incorporate into EKTA distribution.
- **UNKNOWN:** no reliable license evidence; treat as no permission.

## 4. Evidence hierarchy

Prefer primary sources in this order, depending on claim:
1. peer-reviewed paper, author preprint or official project documentation;
2. official repository at a pinned revision;
3. manufacturer datasheet, standard or official API specification;
4. independent replication or benchmark;
5. secondary commentary, used only for discovery.

A paper can support a scientific claim but not automatically prove a repository's current build status. A README claim is not independent validation.

## 5. Patent and novelty discipline

A technical idea in EKTA is not automatically novel, patentable or free to operate. Before commercialization or public disclosure of potentially protectable inventions, perform a documented prior-art and patent review with qualified counsel as appropriate. Record jurisdiction, search date, queries, relevant claims and unresolved risks. Do not promise patentability.

## 6. EKTA licensing decision

The root `LICENSE-STATUS.md` records that no repository-wide license has been selected. This subsystem does not change that status. An explicit repository-level ADR is required before EKTA can claim to be an open-source-licensed project. Until then, prefer original documentation, links, metadata and independently authored schemas; avoid importing third-party code or media.
