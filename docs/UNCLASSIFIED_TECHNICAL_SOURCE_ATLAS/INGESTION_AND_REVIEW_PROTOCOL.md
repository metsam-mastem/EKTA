# Source Ingestion, Rights and Evidence Protocol

**Version:** 0.1.0  
**Status:** PROPOSED / OPERATING SPECIFICATION

## 1. Intake eligibility

An item may enter staging only when:
- its canonical record page or issuing-custodian URI is identified;
- the individual item's access state is public and does not require bypassing access controls;
- no classification, distribution, export-control or other access restriction is indicated;
- its license, terms of use or applicable public-sector reuse status has been captured or explicitly marked unresolved;
- the file type and expected size are within configured ingestion limits.

A public search result is not sufficient proof that the linked file is lawfully reusable.

## 2. Access and rights states

Use these operational states in the ingestion workflow:
- `PUBLIC_UNCLASSIFIED`
- `OFFICIALLY_DECLASSIFIED`
- `PUBLIC_RESEARCH`
- `PUBLIC_METADATA_ONLY`
- `MIXED_COLLECTION_REQUIRES_ITEM_REVIEW`
- `ACCESS_RESTRICTED`
- `RIGHTS_REVIEW_REQUIRED`
- `INELIGIBLE`

Do not conflate access classification with copyright/license status. A declassified work can remain copyrighted; a public-domain work can still have other handling constraints.

## 3. Evidence capture

Capture the exact statement being supported, source record identifier, title, issuing organization, publication date, version/report number, URL, access date, page/section/figure/table locator, source type, rights status and limitations.

For technical findings, also capture:
- experimental or computational method;
- test environment and equipment;
- sample size, uncertainty and calibration context where relevant;
- assumptions, boundary conditions and known failure modes;
- whether the result is theoretical, simulated, measured, reproduced or independently validated.

## 4. Download and extraction controls

- Use official APIs or documented bulk access routes where available.
- Respect robots policies, API terms, rate limits and attribution requirements.
- Download to a quarantine/staging area; do not execute files or embedded macros.
- Verify MIME type, file signature, size, archive expansion ratio and path safety.
- Compute SHA-256 over the original bytes and retain immutable source identity.
- Preserve the original file separately from OCR, normalized text, translated text and derived embeddings.
- Record OCR confidence and page-level extraction gaps.
- Do not upload bulk copyrighted collections or restricted government records to public Git.
- Do not remove watermarks, access controls, redactions or distribution notices.

## 5. Technical safety boundary

Historical and public technical documents may contain unsafe or obsolete procedures. Do not operationalize instructions involving weapons, explosives, toxic agents, radiological hazards, unauthorized intrusion, or other harmful activity. For dual-use security material, keep work within defensive, authorized and controlled contexts. For medical, legal, nuclear, aviation and other safety-critical material, require current domain review and applicable modern standards before recommending practice.

## 6. Promotion criteria

A staged source may be promoted only after:
1. identity and provenance are complete;
2. access and rights decisions are documented;
3. extraction integrity and source hash are verified;
4. source metadata validates against the canonical EKTA source schema;
5. substantive claims have claim-level evidence and limitations;
6. duplicate and alias checks complete;
7. specialist review is recorded where risk or domain warrants it;
8. all links, IDs and graph relations resolve;
9. relevant tests pass and evidence is tied to the exact repository revision.

## 7. Status discipline

A source discovery entry is not a downloaded document. A downloaded document is not a verified claim. A citation is not independent validation. A passing schema test is not scientific validation. Report each maturity dimension separately.
