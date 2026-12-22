# EID-CASE-0001 — Physical sample with reported marking “7N60C”

**Case ID:** EID-CASE-0001 · **Revision:** 0.1.0 · **Status:** OPEN / AMBIGUOUS · **Created:** 2026-12-02

## Question
Identify exact manufacturer, full MPN, device class, package variant, datasheet, pinout and safe test method for the three-lead power semiconductor shown in user-provided photographs.

## Evidence inventory
| ID | Description | Repository status |
|---|---|---|
| EID-EVD-0001 | Initial portrait photo; front face and three leads visible | conversation attachment; binary not committed |
| EID-EVD-0002 | Second angled photo with white diamond annotation | conversation attachment; binary not committed |
| EID-EVD-0003 | User explicitly reports visible marking “7N60C” | user statement recorded |

The image binaries have not been committed. Conversation availability is not a repository evidence archive. Obtain permission and preserve originals before uploading.

## Observations vs interpretation
Reported/visually inspectable: sample appears to be a three-lead power semiconductor; mounting tab/feature with circular hole visible; user reports 7N60C; additional marking lines/symbols are present but exact transcription is not independently established.

Unresolved: exact logo; whether secondary line reads SSS or another string; whether another line reads E818/FE818 or something else; exact package and tab insulation; device class; manufacturer.

## Historical hypotheses — NOT VERIFIED
| Hypothesis | Origin | Disposition |
|---|---|---|
| IXGP7N60C / IXYS IGBT | earlier assistant matched similar base string | NOT CONFIRMED; do not transfer ratings/pinout |
| SSS7N60C / Fairchild MOSFET | earlier assistant interpretation of secondary marking/logo | NOT CONFIRMED; exact official top-mark mapping not established |
| generic 7N60 MOSFET family | family-name inference | insufficient for exact identity |

These hypotheses are retained to explain prior reasoning errors. Neither is the case conclusion.

## Current decision
**Identity status: AMBIGUOUS.** The string 7N60C is a useful search key but does not alone establish manufacturer, full MPN, suffix meaning, device class, package or datasheet. Similar strings can occur in unrelated families.

No electrical ratings, pinout, tab connection or replacement recommendation are verified for this sample.

## Discriminating evidence required
1. Sharp perpendicular macro of full front marking.
2. Rear and side views to establish tab insulation/body construction.
3. Scale photo/caliper measurements: body width/height/thickness, lead pitch, hole diameter/location.
4. Board context and reference designator, if known.
5. Manufacturer-specific marking guide or exact datasheet marking table.
6. Exact package drawing and pinout for surviving candidate.

## Safety
Do not energize or infer terminal connections from a candidate datasheet. Do not use the IXYS IGBT or Fairchild MOSFET pinout/rating as working assumptions. Testing requires a bounded device-class and pinout hypothesis.

## Next action
Acquire additional views and dimensions; rerun marking segmentation, logo comparison, exact manufacturer search and candidate matrix. Keep case OPEN until exact MPN and package are supported by primary evidence.
## Added datasheet research (2026-12-02)

The literal marking has now been researched against multiple candidate families. The IXYS 98564A document covers IXGA 7N60C (TO-263) and IXGP 7N60C (TO-220AB), both IGBT variants. It gives the TO-220AB pin functions as 1=Gate, 2=Collector, 3=Emitter, with the tab connected to Collector. This is a candidate document only: the inspected datasheet does not establish that the abbreviated top marking on this sample maps to IXGP7N60C.

A separate manufacturer-hosted Fairchild/onsemi FQPF7N60 Rev.C1 datasheet describes an N-channel MOSFET in TO-220F and lists the top mark as FQPF7N60, not 7N60C. It does not confirm the sample as FQPF7N60C.

**Case disposition remains AMBIGUOUS.** No pinout, ratings or datasheet is assigned to the physical sample. See [7N60C marking research](../14-marking-research-7n60c.md) and the structured case record [EID-CASE-0001.json](EID-CASE-0001.json).
