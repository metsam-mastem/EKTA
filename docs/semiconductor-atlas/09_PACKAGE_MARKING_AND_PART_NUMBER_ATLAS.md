# 09 — Package, marking and part-number atlas

## 1. Identity hierarchy

Do not collapse these identifiers:
- Manufacturer/legal entity.
- Brand or product family.
- Marketing name.
- Full orderable part number.
- Ordering suffix and grade.
- Package code and pin count.
- Top marking / abbreviated marking.
- Die revision / stepping.
- Assembly and test site.
- Lot/date code.
- Board reference designator.
- Board assembly and revision.

One package can host many unrelated dies; one die may ship in multiple packages; identical top marks may be reused across time or markets.

## 2. Part-number anatomy

Part-number syntax is manufacturer-specific and may encode family, peripheral/memory size, temperature range, package, speed grade, voltage, qualification, tape/reel or revision. Never generalize one manufacturer's suffix grammar to another.

Preserve:
- Exact printed code.
- Exact order code from the datasheet.
- Each suffix character and its documented meaning.
- Marking code and decoding source.
- Unknown or ambiguous characters.
- Date/lot codes as separate fields.

## 3. Package family crosswalk

| Package family | Common forms / variants | Inspection dimensions |
|---|---|---|
| Through-hole | DIP, PDIP, ceramic DIP, SIP, TO | lead count, pitch, body width, row spacing |
| Small outline | SOIC, SOP, SSOP, TSSOP, MSOP | body width, pitch, lead count, thickness |
| Quad flat | QFP, LQFP, TQFP, PQFP | lead count, pitch, body dimensions, lead form |
| No-lead | QFN, DFN, SON, WSON | exposed pad, body, pitch, pin-1 marking |
| Array | BGA, FBGA, PBGA, CBGA, LGA, PGA | ball/grid count, pitch, substrate, orientation |
| Chip-scale | CSP, WLCSP | die/package dimensions, bump map, underfill |
| Power | TO-220, TO-247, DPAK, D2PAK, PowerSO | tab/isolation, thermal pad, lead geometry |
| RF/optical | SOT variants, RF modules, optical packages | grounding, RF pad, optical alignment |
| Multi-die | SiP, MCM, chiplet packages | die topology and package documentation |

These names are broad families, not sufficient mechanical drawings. Use the exact manufacturer package drawing and JEDEC designation where applicable.

## 4. Pin-1 and orientation

Record the manufacturer's defined orientation and the view used in the drawing (top, bottom, solder side). Pin numbering may be counter-clockwise or array-based according to package convention; never infer it from a photograph without confirming the datasheet drawing. Photograph orientation and PCB silkscreen orientation must be stored separately.

## 5. Marking investigation

Workflow:
1. Capture unmodified image at high resolution, multiple lighting angles.
2. Transcribe each line and retain line breaks.
3. Record logo separately from text.
4. Enumerate ambiguous glyphs; do not normalize away uncertainty.
5. Measure package and count leads/pads.
6. Search manufacturer marking guides and official product documentation.
7. Check whether marking is a full order code, shortened top-mark, family code, lot/date code or assembly identifier.
8. Compare package drawing, pinout, power, interface and circuit context.
9. Keep all viable candidates and contradiction notes.
10. Obtain manufacturer confirmation or board schematic where necessary.

## 6. Common false positives

- Mistaking lot/date code for a part number.
- Reading a logo as a character.
- Confusing O/0, I/1, S/5, B/8, Z/2.
- Assuming package pin count uniquely identifies a chip.
- Assuming identical top marking means identical die or revision.
- Using a generic datasheet for a device suffix with different voltage or package.
- Assuming a chip's date code is its release date.
- Assuming a second-source device is electrically or timing compatible.

## 7. Mechanical and thermal data

Record package outline, land pattern, recommended footprint, pin pitch, coplanarity, MSL, peak reflow profile, thermal resistance metrics and conditions, exposed-pad requirements and mounting constraints. Do not compare theta-JA across different test boards/environments as if it were an intrinsic constant.

## 8. Standards and drawings

Use exact package drawing, manufacturer application note and relevant JEDEC package standard. Record edition and access rights. Do not reproduce restricted standard diagrams or tables; store citations and original source references.
