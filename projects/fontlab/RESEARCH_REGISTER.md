# FontLab Research Register

**Status:** RESEARCHED — initial source set; additional literature review required  
**Access date:** 2026-12-19

| ID | Source | Contribution | Use in FontLab |
|---|---|---|---|
| FL-RES-001 | Choi & Hyun, “Typeface network and the principle of font pairing”, Scientific Reports 14, 30820 (2024) | Data-driven typeface morphology, medium-specific usage and font-pairing networks | Future font recommendation and pairing research |
| FL-RES-002 | Microsoft OpenType specification | Tables, layout features, variable fonts and color fonts | Format and feature reference |
| FL-RES-003 | Unicode Standard | Character encoding and script properties | Unicode identity and coverage |
| FL-RES-004 | W3C WOFF2 | Web font packaging | Web export |
| FL-RES-005 | HarfBuzz documentation | Text shaping and OpenType execution | Shaping adapter |
| FL-RES-006 | FreeType documentation | Font loading and rasterization | Rendering adapter |
| FL-RES-007 | FontTools documentation | Font inspection and manipulation | Intake and build support |
| FL-RES-008 | SIL Graphite documentation | Complex-script rendering technology | Alternative shaping study |

## Nature Portfolio paper

Jiin Choi and Kyung Hoon Hyun, “Typeface network and the principle of font pairing,” *Scientific Reports* 14, Article 30820 (28 December 2024). DOI: 10.1038/s41598-024-81601-w.

Official article: https://www.nature.com/articles/s41598-024-81601-w

The paper studies font-use cases across 19 media, extracts morphological dimensions using non-negative matrix factorization, compares font usage patterns and builds networks of authentic font pairings. It is relevant as a research direction, not as a ready-made production algorithm. The dataset, feature extraction, domain coverage, sampling bias and generalizability must be reviewed before reproducing its conclusions.

## Nature Portfolio reading research

Michele Scaltritti et al., “Investigating Effects of Typographic Variables on Webpage Reading Through Eye Movements,” *Scientific Reports* 9, Article 12711 (3 September 2019).  
Official article: https://www.nature.com/articles/s41598-019-49051-x

The study analyzes visual-typographic factors in real webpages and eye-movement measures across reader groups. It motivates testing font size, line spacing, layout and other variables together in realistic reading conditions. It does not establish a universal best font; the paper reports context-dependent effects and cautions against reducing readability to one variable.

## Research policy

- Prefer primary papers, standards and official project documentation.
- Store DOI, authors, venue, date, URL, access date and relevant claims.
- Distinguish peer-reviewed findings from vendor documentation and project claims.
- Do not copy full papers or datasets without rights review.
- Link claims to exact sources and retain contradictory evidence.
