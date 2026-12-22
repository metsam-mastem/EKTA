# 7N60C Marking Research — EID-CASE-0001

**Research record:** EKTA-EID-RSR-0001 · **Revision:** 0.1.0 · **Access date:** 2026-12-02  
**Disposition:** candidate discovery only; physical identity remains AMBIGUOUS.

## 1. Search result landscape

The literal string `7N60C` is not a globally unique manufacturer part number. Search indexes return multiple unrelated or partially related product families, including:
- IXYS `7N60C`, indexed as a HiPerFAST IGBT;
- IXYS `IXGA7N60C` and `IXGP7N60C`;
- Fairchild `FQPF7N60C` and `G7N60C`;
- other manufacturer-specific MOSFETs and IGBTs.

Therefore the string alone cannot decide MOSFET versus IGBT, nor manufacturer, package, pinout or ratings.

## 2. Candidate A — IXYS IXGP7N60C

**Document:** IXYS 98564A (06/02), *IXGA 7N60C / IXGP 7N60C HiPerFAST IGBT Lightspeed Series*. A distributor-hosted copy is available at https://www.mouser.com/catalog/specsheets/98564.pdf.

The document identifies:
- IXGP 7N60C as the TO-220AB variant;
- IXGA 7N60C as the TO-263 variant;
- device class: high-frequency IGBT;
- 600 V collector-emitter rating;
- headline current rating 14 A at case temperature 25°C; 7 A at case temperature 90°C;
- pin functions for TO-220AB: pin 1 Gate, pin 2 Collector, pin 3 Emitter; tab is Collector.

These are document claims for those exact IXYS orderable variants. They are **not assigned to the physical sample** until its manufacturer marking and package are confirmed. The inspected document does not provide a decisive top-marking table mapping the abbreviated text `7N60C` to `IXGP7N60C`.

## 3. Candidate B — Fairchild FQPF7N60 family

**Manufacturer-hosted document:** https://www.onsemi.com/download/data-sheet/pdf/fqpf7n60-d.pdf  
**Document:** FQPF7N60 Rev.C1, dated 2013-10-30.

The manufacturer document describes an N-channel QFET MOSFET and lists:
- 600 V drain-source voltage;
- 4.3 A continuous drain current at case temperature 25°C;
- TO-220F package;
- package top mark `FQPF7N60`.

This does not match the observed/reported literal marking `7N60C` and does not verify the `FQPF7N60C` suffix hypothesis. It is retained as a nearby family discovery result, not a confirmed identity.

## 4. What this research establishes

- There is a genuine IXYS IGBT product family with the exact base string 7N60C.
- IXGP7N60C is the through-hole TO-220AB variant in the IXYS document; IXGA7N60C is the surface-mount TO-263 variant.
- A different Fairchild/onsemi FQPF7N60 MOSFET family exists, but its official top mark is FQPF7N60 and its package is TO-220F.
- Similar suffixes and shared numeric strings are not interchangeable.

## 5. What remains unproved

1. Whether the logo on the sample is IXYS, Fairchild, or another manufacturer.
2. Whether the other marking lines (including the visually ambiguous second line) are a manufacturer/date/lot code.
3. Whether the exact top mark 7N60C is officially assigned to IXGP7N60C by the manufacturer.
4. Whether the package is TO-220AB or another mechanically similar outline.
5. Whether the sample is genuine, functional, or suitable for reuse.

## 6. Required next evidence

- perpendicular macro of the complete front face, in focus and without annotation;
- macro of the rear face and both sides;
- caliper measurements of body, tab, hole and lead pitch;
- close-up of logo with enough pixels to compare against the manufacturer's own logo/marking guide;
- if recovered from a board, the board reference designator and nearby circuit topology.

## 7. Safety boundary

Do not wire or power the sample using either candidate's pinout. The IXYS IGBT pinout and tab assignment above apply only if the physical part is proven to be the exact IXGP7N60C package. The Fairchild MOSFET pinout applies only to its exact package variant. Do not test this sample on mains or a high-voltage bus while identity and pinout remain unresolved.

## Source register links

- IXYS 98564A hosted by Mouser: https://www.mouser.com/catalog/specsheets/98564.pdf
- onsemi/Fairchild FQPF7N60 Rev.C1: https://www.onsemi.com/download/data-sheet/pdf/fqpf7n60-d.pdf
- AllDatasheet exact-match discovery: https://www.alldatasheet.com/view.jsp?Searchword=7N60C
- AllDatasheet suffix/end-match discovery: https://www.alldatasheet.com/view.jsp?Searchword=7N60C&sField=3
