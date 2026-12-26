# VIBE Prompt Library

Prompts are versioned workflow inputs. They do not replace research, vector engineering, legal review or deterministic QA. Replace bracketed fields before execution. Preserve approved names, spelling, scripts, claims and exact copy.

## P-01 — Brand discovery

**Role:** brand research analyst.  
**Prompt:**

> Analyze the following entity and market: [ENTITY], [INDUSTRY], [GEOGRAPHY], [AUDIENCE], [PRODUCT/SERVICE], [BUSINESS MODEL]. Produce a structured discovery report covering category conventions, audience jobs/pains/gains, competitors, positioning gaps, trust signals, cultural and linguistic constraints, and visual implications. Separate sourced facts, hypotheses and recommendations. Cite every external factual claim with source URL and access date. Do not invent market size, customer evidence, certifications or legal status. End with unresolved questions and a confidence assessment.

**Output contract:** research summary, competitor matrix, source register, hypothesis list, visual implications and gaps.

## P-02 — Brand strategy

> Build a brand strategy for [ENTITY] using the approved discovery record [SOURCE]. Define category, audience segments, positioning statement, value proposition, promise, differentiators, proof requirements, personality attributes, voice principles and strategic exclusions. Each differentiator must be linked to evidence or marked as a hypothesis. Avoid generic adjectives without observable behavior. Return machine-readable JSON plus a concise rationale.

## P-03 — Naming exploration

> Generate [N] naming candidates for [ENTITY] across distinct semantic territories. Required languages/scripts: [LANGUAGES]. Pronunciation constraints: [CONSTRAINTS]. Exclusions: [EXCLUSIONS]. For each candidate provide spelling, pronunciation guide, language notes, meaning/association, strategic fit, possible ambiguity and search terms for screening. Do not claim domain or trademark availability. Flag culturally sensitive or potentially offensive interpretations for human review.

## P-04 — Logo concept families

> Develop [3–6] genuinely distinct logo concept families for [ENTITY], based on the approved strategy [STRATEGY]. Explore different visual mechanisms rather than superficial variations: typographic, geometric, symbolic, monogrammatic, abstract or emblematic where appropriate. For each family specify concept thesis, semantic rationale, construction logic, silhouette, negative-space behavior, monochrome behavior, small-size risks and likely applications. Preserve the exact brand name [EXACT_NAME] and script [SCRIPT]. Do not imitate an existing trademark or present a raster sketch as a finished vector master.

## P-05 — Logo refinement specification

> Convert the selected direction [DIRECTION] into a precise vector construction specification. Define artboard, coordinate system, grid, primitives, path strategy, stroke/fill rules, optical corrections, alignment, clear-space unit, minimum sizes and responsive reduction rules. Identify all decisions that require designer confirmation. Return a geometry specification suitable for deterministic SVG authoring; do not invent unsupported dimensions.

## P-06 — Visual identity system

> Derive a coherent visual identity system from the approved strategy and logo specification. Define semantic color roles and HEX/RGB/CMYK/spot-color requirements where known; typography roles and fallback stacks; multilingual glyph requirements; spacing/grid; corner and stroke rules; iconography; image art direction; illustration; texture; motion principles; and accessibility constraints. Distinguish design decisions from unverified print conversions. Return tokens and human-readable rationale.

## P-07 — Brand book composition

> Compose a brand book using only the approved identity record [IDENTITY_VERSION], approved assets [ASSET_MANIFEST] and confirmed rules [RULES]. Include strategy, logo system, spacing, minimum size, incorrect usage, color, typography, multilingual typesetting, graphic elements, imagery, applications, accessibility, file handoff and governance. Never invent logo variants, measurements, legal statements or brand claims. Mark missing information as unresolved rather than filling gaps.

## P-08 — Brand QA review

> Audit [ASSET_PACKAGE] against [IDENTITY_VERSION] and [REQUIREMENTS]. Check logo integrity, exact spelling, variant correctness, color/token consistency, font licensing metadata, glyph coverage, contrast, minimum-size legibility, SVG validity, raster dimensions, print/export risks, file naming, checksums, provenance and brand-book consistency. Return PASS/FAIL/NOT RUN/BLOCKED per test, evidence path, defect severity, reproduction steps and corrective action. Do not infer a pass from visual appearance alone.

## P-09 — Commercial brand application

> Apply the approved identity [IDENTITY_VERSION] to [APPLICATIONS]. Preserve exact logos, names, claims, prices, legal copy and dimensions. For each application provide layout specification, token references, safe areas, responsive behavior, export sizes and QA criteria. Separate editable source from final exports. Do not create fictitious testimonials, certifications or product features.

## P-10 — Bilingual Persian/English production

> Produce the supplied brand content in Persian (RTL) and English (LTR). Preserve exact approved terms and spelling. Isolate Latin identifiers, URLs, numbers, code and file names to prevent bidirectional punctuation errors. Specify font fallback and glyph coverage for both scripts. Review line breaks, alignment, punctuation, numerals and mixed-script lockups. Do not transliterate or translate brand names without explicit approval.

## Prompt execution metadata

Every run should record: `prompt_id`, `prompt_version`, `model_or_tool`, `identity_revision`, `input_refs`, `output_refs`, `run_id`, `timestamp`, `operator`, `review_state` and `limitations`.
