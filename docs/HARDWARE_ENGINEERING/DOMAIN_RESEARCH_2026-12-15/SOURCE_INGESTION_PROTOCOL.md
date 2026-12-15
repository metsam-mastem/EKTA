# Source Ingestion Protocol

**Applies to:** WLE, ECA, international documentation, project repositories, forums, journals, standards and educational resources.

## 1. Ingestion unit

The default unit is a **source record**, not a copied page. Each record captures bibliographic metadata, topic mapping, evidence, license and review state. A page may support multiple concepts; a concept may be supported by multiple independent sources.

## 2. Required source metadata

| Field | Requirement |
|---|---|
| source_id | Stable ID from the existing HES source namespace, or a proposed ID explicitly marked provisional |
| title | Exact page/document title |
| canonical_url | Canonical URL, no tracking parameters |
| publisher | Organization, manufacturer, author or community |
| source_type | Official documentation, datasheet, standard, peer-reviewed paper, course, tutorial, forum, vendor, repository |
| language | ISO language tag where known |
| published_or_updated | Date/version if available; otherwise UNKNOWN |
| accessed_at | ISO 8601 date |
| topic_tags | Existing EKTA concepts; avoid uncontrolled duplicate terms |
| review_state | DISCOVERED, PAGE_REVIEWED, TECHNICALLY_REVIEWED, REPRODUCED, REJECTED |
| license | Exact license or UNKNOWN; do not infer from public accessibility |
| supported_claims | Concise claims supported by this source |
| limitations | Scope, version, bias, missing evidence and unresolved questions |
| related_records | Existing EKTA IDs and paths |

## 3. Evidence classification

- **Primary technical evidence:** manufacturer datasheets, errata, official API/board documentation, standards, original research and source design files.
- **Secondary evidence:** textbooks, peer-reviewed reviews, university course notes and recognized technical references.
- **Discovery evidence:** community forum answers, blog tutorials, videos, vendor listings and social channels.
- **Reproduction evidence:** EKTA-controlled calculations, builds, simulations, bench measurements and field tests with preserved inputs and logs.

Do not turn discovery evidence into a design requirement without independent corroboration.

## 4. Page review procedure

1. Resolve the canonical page and exact title.
2. Capture author/publisher and revision/date.
3. Identify the specific claim(s) relevant to EKTA.
4. Locate the underlying primary source: datasheet, standard, source code, design file or official API.
5. Check version, operating conditions, units and exclusions.
6. Review license and redistribution rights separately from technical reliability.
7. Record conflicts and uncertainty.
8. Add a concise original summary with citations and a stable source ID.
9. Link the record to the correct atlas, EID component record, tool adapter or project record.
10. Set review state honestly.

## 5. Forum and social-media curation

Forum posts are valuable for discovering failure modes, repair symptoms, component substitutions and practical constraints. They are user-generated and may be incorrect, incomplete or context-specific.

For each useful thread:
- capture exact thread and post URL;
- record board revision, component part number and firmware/tool versions if stated;
- distinguish original poster observations from replies and moderator corrections;
- record whether the proposed fix was reproduced;
- never scrape private, login-restricted or personal information;
- do not copy full posts or attachments without rights.

## 6. Technical claim record

Each claim should include:
- claim statement;
- source and exact location (page, section, table, datasheet page, commit or issue);
- applicability conditions;
- confidence/evidence class;
- counter-evidence;
- reviewer and date;
- verification method and result, if reproduced.

## 7. License and rights rules

Publicly reachable does not mean public domain. Separate licenses for hardware design, firmware/software, documentation, images, fonts, datasets and trademarks. Check upstream repository LICENSE files and asset-level notices. Do not redistribute proprietary CAD binaries, course videos, paid documents or copyrighted standards. When unclear, retain only metadata, short factual summaries and links.

For original EKTA hardware projects, choose and record compatible licenses deliberately. OSHWA references CERN-OHL-P-2.0, CERN-OHL-W-2.0, CERN-OHL-S-2.0, Solderpad and TAPR as hardware-license options; software and documentation still need their own licensing decisions.

## 8. Quality gates

A source record is not technically reviewed until:
- claim is traceable to exact source location;
- version and applicability are known or explicitly unknown;
- independent corroboration is checked for safety-critical claims;
- license status is recorded;
- limitations are explicit.

A project is not reproducible until original editable design files, dependencies, BOM, build steps, test inputs and expected results are available under compatible licenses.
