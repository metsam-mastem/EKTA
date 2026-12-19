# Design Brief

## Art direction: Hybrid
Combine Vazirmatn's recognizable clarity and compact efficiency with deliberate editorial rhythm, contemporary geometric discipline and controlled humanist details. Do not mechanically round every terminal or impose one geometric rule on all scripts.

## Persian design principles
1. Preserve fluent Persian word texture and familiar proportions.
2. Re-evaluate baseline, vertical zones, counters, joins and terminals as a system.
3. Improve differentiation of potentially confusable forms at small sizes.
4. Tune dots, bowls, shoulders and joins optically, not by uniform scaling.
5. Keep diacritics and stacked marks legible through robust anchor positioning.
6. Include Persian punctuation, kashida behavior and locale-aware digits.

## Dual Latin design
Latin Text: bespoke neutral-humanist companion, with differentiated I/l/1, O/0, punctuation and numerals.
Latin Display: more expressive companion for headings, retaining family DNA.
Audit upstream Latin provenance and license. Do not assume Roboto-derived outlines are suitable or freely reusable without review.

## Weight system
Target named instances: Thin 100, ExtraLight 200, Light 300, Regular 400, Medium 500, SemiBold 600, Bold 700, ExtraBold 800, Black 900. Use compatible masters and genuine outline design, not synthetic stroke expansion. Inspect counters, joins, overshoots, dots and spacing at masters and intermediate instances.

## Variable axes
- wght 100–900: primary required axis.
- wdth 90–110: proposed only if real compatible width masters are drawn.
- opsz: proposed only after text/display masters and proofing.
- GRAD: optional later axis for color adjustment without changing advances.
Expose only axes that pass interpolation tests.

## Metrics and rendering
Define units-per-em, ascender, descender, line gap, cap height, Latin x-height, Persian vertical zones, baseline and mark extents from measured specimens. Test grayscale rendering, low-DPI Android, high-DPI, browser zoom, dark/light UI, print and PDF embedding.
