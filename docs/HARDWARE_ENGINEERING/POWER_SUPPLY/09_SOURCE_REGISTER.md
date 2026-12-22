# PESA 09 — Primary Source Register

**Review state:** Initial source discovery, not full technical extraction. **Access date:** 2026-12-10.

| Source ID | Publisher | Resource | Intended use | State |
|---|---|---|---|---|
| PESA-SRC-001 | Texas Instruments | [Power Supply Design Seminar library](https://www.ti.com/en-us/about-ti/events/power-supply-design-seminar/psds-library) | Fundamentals, topology, compensation, magnetics, layout, EMI and practical training | DISCOVERED |
| PESA-SRC-002 | Texas Instruments | [Power Supply Design Seminar series](https://edgeworker.ti.com/en-us/about-ti/events/power-supply-design-webinar-series) | Current sessions: buck, digital control, sensing and magnetics | DISCOVERED |
| PESA-SRC-003 | Infineon | [IRS2982S PFC Flyback application note](https://www.infineon.com/assets/row/public/documents/24/42/infineon-an-201610-pl16-01-applicationnotes-en.pdf) | PFC flyback, optocoupler feedback and loop stability | DISCOVERED |
| PESA-SRC-004 | STMicroelectronics | [Power supplies and converters documentation](https://www.st.com/en/evaluation-tools/power-supplies-and-converters/documentation.html) | Reference designs and converter application notes | DISCOVERED |
| PESA-SRC-005 | IEC | [IEC 62368-1:2023](https://webstore.iec.ch/en/publication/69308) | Safety for applicable AV/ICT equipment | DISCOVERED; scope check |
| PESA-SRC-006 | IEC | [IEC 62911:2025](https://webstore.iec.ch/en/publication/72287) | Routine production electrical safety tests within scope | DISCOVERED; not development verification |\n| PESA-SRC-007 | Texas Instruments | [Basic Calculation of a Buck Converter's Power Stage, SLVA477C](https://www.ti.com/lit/an/slva477c/slva477c.pdf) | Buck power-stage first-order sizing, inductor ripple and switch-current calculations | DISCOVERED; formula cross-check initiated |

## Source-use constraints
TI seminar materials may require account access; do not mirror/redistribute without permission. Vendor notes support stated use cases, not universal rules. IEC standards are copyrighted paid publications; retain metadata, lawful links and original analysis only. Applicability requires product/market review. Secondary blogs/forums may aid discovery but do not override manufacturer datasheets or normative standards. Each canonical claim must cite exact title, revision, page/section, access date and supported claim. Listing a source does not mean full review or independent verification.

## Research backlog
1. Extract seminar materials by topic and map to curriculum.
2. Add official application notes for each topology/controller family.
3. Add official magnetic core/material documentation.
4. Research IEC 61010, 60664, 61558, 61347 and relevant CISPR/IEC 61000 scopes.
5. Add market-specific conformity resources after product/market selection.
6. Build a source-to-claim ledger before promoting articles to RESEARCHED/VERIFIED.