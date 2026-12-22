# Source and Datasheet Verification Protocol

**ID:** EKTA-EID-SOP-0003 · **Revision:** 0.1.0 · **Status:** PROPOSED

## Source hierarchy
Prefer claim-appropriate sources:
1. manufacturer datasheet for exact MPN/package;
2. manufacturer product page, marking guide, package drawing, errata, PCN, application note, qualification/lifecycle notice;
3. standards-body publication for exact designation/edition;
4. authorized distributor linked to manufacturer data;
5. established component databases and datasheet aggregators;
6. peer-reviewed research, technical reports and recognized books;
7. forums, marketplaces, image search and informal posts.

This is a preference, not an assertion that every primary source is error-free. Record conflicts and revisions.

## Exact-document checks
Verify issuer; exact full MPN and suffix; package; document number/revision/date; lifecycle; temperature/qualification grade; errata, PCN, discontinuance and supersession. Distinguish preliminary, obsolete, archived and current documents.

## Claim extraction
For every parameter record name/symbol, value, unit, min/typ/max, rating category, test condition, temperature/setup, page/table/figure/note, revision and reviewer. Never present absolute maximum as recommended operating point; never omit conditions.

## Pinout/package
Record drawing viewing direction (bottom/top/front/terminal view), numbering, terminal names, tab/case connection, exposed pad and isolation. Verify exact package variant.

## Variant control
Related MPN, suffix, grade, package option or die revision is not interchangeable by default. If exact datasheet is unavailable, mark exact variant UNRESOLVED; related docs are context only; do not publish verified ratings or pinout.

## Preservation
Do not commit copyrighted datasheets unless redistribution is permitted. Store metadata, official URL, document number/revision, access date, page anchors, extracted claims and checksum where permitted.

## Conflicts
Preserve both claims and investigate suffix, package, revision, test condition, regional code, lifecycle change or source error. Never silently average or select a convenient value.

## Checklist
- [ ] exact MPN/suffix
- [ ] manufacturer
- [ ] package
- [ ] pinout viewing direction
- [ ] tab/case connection
- [ ] ratings correctly classified
- [ ] conditions captured
- [ ] revision/date
- [ ] errata/PCN/lifecycle
- [ ] page/table/figure anchors
- [ ] review completed or pending