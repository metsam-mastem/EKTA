# 10 — Datasheet extraction and normalization

## 1. Objective

Convert technical documents into structured, source-linked claims without losing conditions, units, variant boundaries or uncertainty.

## 2. Document inventory

For each exact part/family collect, as applicable:
- Product page and ordering information.
- Datasheet and revision history.
- Reference manual / technical reference manual.
- Architecture or core technical reference manual.
- Errata and silicon revision notes.
- Package drawing and land-pattern guide.
- Hardware design guide and reference schematic.
- Application notes and evaluation-board documentation.
- PCN, PDN, end-of-life and last-time-buy notices.
- Safety, reliability, qualification and environmental documents.

## 3. Extraction protocol

1. Resolve exact part number and suffix.
2. Identify document type, revision, publication date and supersession status.
3. Identify document scope: family-wide, exact model, package, silicon stepping or evaluation board.
4. Extract claim and exact page/section/table/figure.
5. Preserve units and test conditions.
6. Normalize units only in a separate normalized field; never overwrite source value.
7. Record min/typ/max separately.
8. Preserve footnotes, exceptions and notes.
9. Record whether value is guaranteed, characterized, typical, design target or absolute maximum.
10. Review every critical electrical or safety claim against the original document.

## 4. Electrical data dictionary

| Attribute | Required context |
|---|---|
| Supply voltage | rail name, min/typ/max, operating state |
| Absolute maximum | stress condition and duration if specified; never use as normal operating range |
| Input thresholds | VIH/VIL, supply and temperature |
| Output levels | VOH/VOL, load current and supply |
| I/O current | per-pin and aggregate limits |
| Leakage | pin/state/temperature |
| Timing | load, voltage, temperature, test waveform |
| Clock | source, range, accuracy, duty cycle, startup and PLL conditions |
| Power | active/idle/sleep state, clock, peripherals, voltage, measurement method |
| Thermal | ambient/junction/case, package, PCB and airflow conditions |
| ESD/latch-up | test model and standard revision |

## 5. Memory and timing extraction

For memory devices capture organization (words × bits), density, address width, data width, interface, timing grade, voltage, refresh, latency, ECC, endurance, retention, write/erase behavior and temperature grade. Do not conflate capacity in bits with bytes or marketing density with usable address space.

## 6. Processor/MCU extraction

Capture core and ISA separately; flash/SRAM/ROM sizes; peripheral counts; pin multiplexing; bus clocks; interrupt and DMA; boot modes; debug/programming interfaces; security and lifecycle; supported external memory; package and ordering variants.

## 7. Evidence object

A claim should retain:
- Claim ID.
- Subject and attribute.
- Value and unit.
- Operating/test condition.
- Min/typ/max or categorical qualifier.
- Exact source URL and document ID.
- Revision, date, page/section/table.
- Extractor/reviewer and timestamp.
- Confidence and status.
- Conflict or limitation notes.

## 8. Conflicts and revisions

When two revisions disagree, retain both claims with effective source revisions. Do not silently overwrite an older value. Identify whether the difference is a correction, new silicon stepping, package/temperature variant or changed test condition.

## 9. Copyright and licensing

Do not mirror complete proprietary datasheets or extract large copyrighted tables. Store metadata, citations and limited factual values necessary for engineering use, subject to applicable law and source terms. Standards may be paywalled or licensed; do not redistribute their text or diagrams.

## 10. Review gate

Critical pinout, supply, absolute maximum, timing, thermal, programming and safety values require independent review against the original document before a record can be VERIFIED.
