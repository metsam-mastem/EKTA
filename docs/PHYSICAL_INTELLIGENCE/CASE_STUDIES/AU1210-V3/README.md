# Case Study — AU1210 V3 LED Board

**Case ID:** EKTA-PI-CASE-AU1210-V3-0001  
**Status:** AMBIGUOUS / RESEARCH LEAD  
**Object:** White rectangular LED PCB, observed silkscreen `AU1210 V3`  
**Canonical electronics owner:** EID  
**Source material:** user-supplied photographs in the originating conversation; originals are not mirrored into this repository by this change.

## Direct observations from photographs

- Silkscreen text appears to read `AU1210 V3`.
- One board shows 40 visible SMD LED packages arranged as five rows of eight.
- A green axial component is marked `2.7K`; this is consistent with a 2.7 kΩ resistor marking, subject to physical part verification.
- A board legend near the electrolytic footprint reads `6.8`; the photographs do not conclusively establish whether this is a capacitance legend or the fitted component value.
- A green film component, an electrolytic capacitor, a small axial resistor, a black round package consistent in appearance with a bridge rectifier, and a two-position screw terminal are visible.
- Back-side copper routing appears serpentine; the complete connectivity has not been traced and continuity has not been measured.
- Multiple photographed samples appear similar, but board revision equivalence is not proven.

## Hypotheses — not established facts

- The assembly may be an LED lighting board with a non-isolated capacitive-dropper supply.
- The LED chain may be series-connected.
- The black round component may be a bridge rectifier.
- The board may be intended for mains input.

None of these hypotheses is confirmed by the photographs alone. Do not energize the board or treat any output as SELV/isolated. A two-terminal connector does not establish input voltage or polarity.

## Unknowns

Manufacturer, product name, exact PCB revision, LED part number/current, film-capacitor capacitance and safety class, electrolytic voltage rating/polarity, rectifier part number, resistor circuit role, exact netlist, rated input, rated output, power, insulation/creepage, thermal design and applicable product safety certification.

## Search plan

- Exact code: `"AU1210 V3"`, `"AU1210"`, `"AU 1210 V3"`, `"AU1210" LED`.
- OCR alternatives: `AU12I0`, `AU I210`, `AU121O`, `AU1210V3`.
- Visual fingerprints: 40-LED 5×8 board; same screw-terminal and capacitor layout; matching serpentine copper pattern.
- Source lanes: manufacturer/catalog pages, image search, marketplaces as discovery leads, repair forums, datasheet repositories and open hardware.
- Compare board dimensions, hole location, component footprints, copper topology and silkscreen placement before claiming a match.

## Current decision

No reliable manufacturer/product identity has been established. Search-result absence is not evidence that the code is unique or that no public documentation exists. Keep status AMBIGUOUS until at least two independent discriminating observations and an authoritative product/manufacturer source converge.

## Safety boundary

Assume potentially mains-referenced hazardous voltage until galvanic isolation and topology are established by qualified inspection. No powered probing, live measurements or direct connection to a human-accessible low-voltage device is authorized by this case record.


## Source media inventory

The intake media inventory is maintained at [ASSETS/asset-manifest.json](../../ASSETS/asset-manifest.json). It records five user-supplied photographs and one generated poster with original filenames, dimensions, byte sizes and SHA-256 hashes. The binary files are still marked `pending_upload`; the poster is explicitly a derivative, not an engineering source. No video file was present among the inspected mounted assets.

Do not promote the board identity, topology, input voltage, isolation status or component values based on the generated poster. Use the original photographs and independently verified primary documentation.
