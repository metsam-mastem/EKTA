# EID Image and Evidence Acquisition Standard

**ID:** EKTA-EID-SOP-0002 · **Revision:** 0.1.0 · **Status:** PROPOSED

## Required views
For discrete components: A front/marking face perpendicular to surface; B rear face showing tab, insulation, moulding and markings; C side profile showing thickness and lead exit; D three-quarter overall geometry; E terminal view showing count/order/pitch; F scale view with ruler/caliper; G board context before removal, reference designator and nearby circuit; H board underside/trace view when topology matters.

For ICs/modules add all package sides, pin-1 orientation, connector labels, board silkscreen, module revision and accessible labels.

## Capture conditions
Use native high resolution; avoid messenger recompression; clean lens; stabilize camera; focus on marking plane; use diffuse neutral lighting; avoid glare/shadow; take a full-subject frame plus macro frames; keep scale reference separate; do not rely on digital zoom; preserve originals; never scrape/sand/solvent-clean markings merely to improve readability.

## Derivative policy
Each crop, rotation, perspective correction, sharpening, denoising, contrast adjustment, threshold image or OCR rendering must record source evidence ID, transformation and parameters, tool/version, operator/date, output hash and artifact risk. Enhancement is not new physical evidence.

## Transcription
Preserve line order, orientation, case, punctuation and spaces. Record ambiguous glyph alternatives. Do not silently normalize O/0, B/8 or I/1.

## Quality grades
| Grade | Criteria | Permitted use |
|---|---|---|
| Q0 | subject not reliably visible | no identity inference |
| Q1 | body visible, marking unreadable | broad physical class only |
| Q2 | partial marking readable | candidate generation |
| Q3 | marking mostly readable and geometry visible | candidate comparison |
| Q4 | sharp marking, critical views, scale/context | documentary resolution; source verification still required |

Image grade is not identity confidence.

## Privacy
Do not publish faces, personal identifiers, device serials, addresses or unrelated private data. Public case records require permission for private equipment/customer information.