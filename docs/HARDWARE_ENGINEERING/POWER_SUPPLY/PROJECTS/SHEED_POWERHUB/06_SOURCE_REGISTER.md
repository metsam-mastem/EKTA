# 06 — Source Register

**Access date:** 2026-12-15  
**Review state:** Initial source-page and datasheet review; not a complete standards applicability assessment.

| Source ID | Publisher | Source | Use in this project | State |
|---|---|---|---|---|
| PH-SRC-001 | MEAN WELL | [XDR-480E series official specification](https://www.meanwell.com/Upload/PDF/XDR-480E/XDR-480E-SPEC.PDF) | Candidate 24 V / 20 A / 480 W DIN-rail AC/DC supply; input range, efficiency, protection and parallel-function claims | DATASHEET REVIEWED; product not selected |
| PH-SRC-002 | AFNOR | [NF C 15-100 series publication and applicability notes](https://www.afnor.org/actualites/efficacite-energetique/installations-electriques-nf-c15-100/) | France low-voltage installation standards revision and transition information | SOURCE REVIEWED; exact applicability requires professional determination |
| PH-SRC-003 | AFNOR Editions | [NF C15-100-1, August 2024](https://www.boutique.afnor.org/fr-fr/norme/nf-c151001/installations-electriques-a-basse-tension-partie-1-exigences-generales/fa197907/423384) | Official normative publication metadata | METADATA REVIEWED; full standard not reproduced |
| PH-SRC-004 | Schneider Electric France | [NF C 15-100 overview](https://www.se.com/fr/fr/work/support/local/reglementation/norme-nfc15-100/) | Secondary manufacturer overview of scope and transition | DISCOVERED; not normative source |
| PH-SRC-005 | MEAN WELL | [XDR-480E user manual / manufacturer resources](https://www.meanwell.com/) | Required before exact installation, derating, terminal and parallel-mode design | TO REVIEW |
| PH-SRC-006 | IEC | [IEC 62368-1](https://webstore.iec.ch/en/publication/69308) | Possible product safety standard for applicable AV/ICT equipment; applicability not presumed | DISCOVERED; scope review required |
| PH-SRC-007 | IEC | [IEC 61010 series](https://www.iec.ch/) | Possible safety requirements for measurement/control/laboratory equipment | DISCOVERED; exact part and edition TBD |
| PH-SRC-008 | IEC | [IEC 61558 series](https://www.iec.ch/) | Possible transformer/power-supply standard family | DISCOVERED; applicability TBD |
| PH-SRC-009 | IEC | [IEC 61000 series](https://www.iec.ch/) | EMC emissions/immunity research index | DISCOVERED; product-specific parts TBD |

The `PH-SRC-*` values are PESA-local discovery references only; they are not canonical EKTA source identities or a competing global source registry. When a source is accepted for reuse, create or link its canonical record through EKTA SOURCE and record the corresponding `EKTA-SRC-*` ID. Until then, these entries remain project-scoped research leads.

## Source interpretation rules

- Manufacturer datasheets describe only the named product family/model and specified conditions.
- A source listing does not establish that the standard applies to this project or that the product complies.
- AFNOR's transition notes must be read with the exact installation scope, work date and current regulatory references. The responsible electrician determines applicable requirements.
- Standards are copyrighted. Store lawful bibliographic metadata, links and original analysis; do not upload unauthorized copies or reproduce normative text.
- Retail prices are volatile and are not used as engineering evidence.
- Forum posts and secondary blogs may support discovery but cannot replace manufacturer documentation or normative sources.

## Research backlog

1. Obtain and review the exact XDR-480E-24 installation/user manual and derating curves.
2. Research applicable French electrical installation provisions for the actual premises and scope of modification.
3. Identify product-specific standards for the rack assembly, PDU, UPS, AC/DC supply, lighting and audio/ICT equipment.
4. Review DC distribution protection, connector standards and battery safety if a battery subsystem is introduced.
5. Confirm current supplier prices and availability only after the design reaches procurement readiness.