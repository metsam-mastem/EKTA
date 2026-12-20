# ESIA — Discovery and Evidence Protocol

## 1. Source priority

1. Official project website and official documentation.
2. Canonical source repository and release/tag metadata.
3. Official package registry entry and signed distribution metadata.
4. Official license file and security advisory channel.
5. Maintainer announcements and project governance.
6. Independent technical reviews and reproducible benchmarks.
7. Community discussions and curated directories as discovery leads only.

Community popularity, stars, votes and directory placement are not verification evidence for feature claims, security or production suitability.

## 2. Intake procedure

1. Capture discovery query, date, scope and target environment.
2. Resolve canonical identity and aliases.
3. Check whether an equivalent EKTA software record already exists.
4. Capture official URL, repository URL, product type and supported use case.
5. Inspect current release, activity and support policy.
6. Inspect exact license and redistribution conditions.
7. Record supported platforms, deployment modes, interfaces and dependencies.
8. Separate verified capabilities from claims awaiting review.
9. Compare with alternatives in the same use-case boundary.
10. Assign lifecycle, evidence and recommendation states.
11. Add a review date and update trigger.
12. Run schema and link/identity checks before promotion.

## 3. Evidence record minimum

Each material claim should carry:
- claim text and claim type;
- source URL and source publisher;
- exact page, file, release or commit identifier where available;
- observed date and source publication/update date;
- verification method;
- confidence rationale;
- reviewer and next review trigger.

A repository URL alone supports project identity only; it does not prove a specific feature, license compatibility, release freshness or successful installation.

## 4. Freshness policy

Fast-moving software: review at least every 90 days or on a relevant release/security event. Stable foundational tools: review at least every 180 days. License, security and end-of-life changes trigger immediate review. These are review intervals, not guarantees that upstream information is current.

## 5. Status semantics

- `DISCOVERED`: found as a candidate.
- `IDENTIFIED`: canonical identity and primary source resolved.
- `METADATA_REVIEWED`: key metadata checked against primary sources.
- `CAPABILITY_REVIEWED`: capability claims checked.
- `TESTED`: stated test performed in a stated environment with reproducible evidence.
- `FIELD_VALIDATED`: use case verified under real operational constraints.
- `REJECTED`: not suitable for the stated scope; reason retained.
- `STALE`: review interval or upstream-change trigger exceeded.

Never promote an item to TESTED or FIELD_VALIDATED based solely on documentation or search results.

## 6. Software concept protocol

Before labeling a concept PROPOSED, search for direct and adjacent alternatives. Record:
- user problem and workflow;
- existing products and capability overlap;
- unmet requirement / integration gap;
- proposed differentiator;
- minimum viable capability;
- architecture and interfaces;
- security, privacy, licensing and data constraints;
- implementation effort and dependencies;
- testable acceptance criteria;
- cost, pricing and distribution hypotheses.

The concept remains PROPOSED until a working prototype and tests exist. The product remains commercially UNVALIDATED until customer evidence exists.
