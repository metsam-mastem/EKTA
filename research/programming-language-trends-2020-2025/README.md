# Programming Language Trends (2020–2025)

**EKTA research and data-visualization workstream**

| Field | Value |
|---|---|
| Workstream ID | `EKTA-RES-PROGLANG-TRENDS-2020-2025` |
| Status | `DATA-EXTRACTION-VERIFIED / RENDER-SOURCE-COMMITTED / RUNTIME-QA-NOT-RUN` |
| Target period | 2020 Q1–2025 Q4 |
| Intended runtime | 30 seconds, 1920×1080, 30 fps, 900 frames |
| Primary source | GitHub Innovation Graph |
| Dataset license | CC0-1.0 (upstream dataset) |
| EKTA implementation status | Source-derived datasets and animation implementation committed; runtime tests, MP4 render and media QA remain not run |

## 1. Purpose

Produce a reproducible, source-grounded animation of programming-language activity on GitHub from 2020 through 2025. The initial deliverable is a Top-10 bar-chart race with a clearly stated metric, reproducible aggregation, source provenance, and explicit data-quality checks.

This workstream is an analytical visualization of public GitHub activity. It is **not** a measurement of total language usage across the software industry, all code hosting platforms, private repositories, or all developers.

## 2. Authoritative data source

- Dataset repository: https://github.com/github/innovationgraph
- Dataset file: https://github.com/github/innovationgraph/blob/main/data/languages.csv
- Dataset datasheet: https://github.com/github/innovationgraph/blob/main/docs/datasheet.md
- Dataset license: CC0-1.0
- Dataset cadence: quarterly, beginning January 2020
- Dataset update recorded in the datasheet inspected for this specification: 2026-05-08, version 1.0.10

The upstream repository describes eight CSV datasets of public GitHub activity aggregated by economy. Its README identifies `data/languages.csv` as the programming-language dataset. The datasheet defines the language metric and its schema.

### 2.1 Source schema

Expected columns in `languages.csv`:

| Column | Type | Meaning |
|---|---|---|
| `num_pushers` | integer | Number of unique developers in the economy who made at least one Git push to a repository with the language during the quarter |
| `language` | string | Language label |
| `language_type` | string | Upstream language classification |
| `iso2_code` | string | Economy identifier |
| `year` | integer | Calendar year |
| `quarter` | integer | Quarter number, 1–4 |

## 3. Metric contract

**Primary metric:** reported economy-level unique pushers per programming language per quarter.

A developer is counted for a language when they made at least one Git push to a repository detected as using that language during the quarter. A single developer may therefore be counted in more than one language in the same quarter. The metric is not a mutually exclusive market-share denominator.

### 3.1 Global aggregation rule

The upstream file is economy-level, not a pre-aggregated global table. The intended global series is constructed by summing `num_pushers` across the economies reported for each language-quarter.

This sum must be labeled **reported-economy pusher count** or **reported global lower-bound estimate**, not an exact census of all GitHub developers. The datasheet states that economy-language metrics are suppressed when fewer than 100 unique developers perform the relevant activity in that period. Consequently, the sum omits suppressed economy-language cells and can understate the full global count.

Do not add any upstream global/aggregate row to the economy rows if such a row is encountered. Identify and exclude non-economy aggregates before summation. Record the exclusion rule and the distinct economy count for every quarter.

### 3.2 Annual snapshot for the six-year animation

The annual comparison will use **Q4 snapshots** (quarter = 4) for 2020, 2021, 2022, 2023, 2024 and 2025. This keeps the same seasonal observation point for all six years and avoids mixing annual totals with quarterly counts.

Before producing the animation, verify that each Q4 snapshot exists and is complete in the retrieved source version. If 2025 Q4 is absent, do not fabricate or silently substitute a different quarter: either block the six-year annual comparison or explicitly revise the comparison design and document the change.

### 3.3 Ranking and Top-10 selection

1. Filter to the six selected Q4 snapshots.
2. Normalize language labels only through a documented, versioned mapping; retain the raw upstream label.
3. Aggregate reported `num_pushers` by `year` and canonical language.
4. Select the ten languages with the highest reported count in each year for the race.
5. Preserve languages that enter or leave the Top 10; do not freeze a single 2025-only Top 10 across all years.
6. Resolve ties deterministically (count descending, then canonical language ascending).
7. Record both rank and count. Do not invent a normalized popularity score or percentage share.

## 4. Data-quality and provenance controls

The data pipeline must fail closed when any required check fails.

| Check ID | Validation | Acceptance condition |
|---|---|---|
| DQ-001 | Required columns | All six schema columns exist |
| DQ-002 | Types | Counts, year and quarter parse as integers |
| DQ-003 | Value domain | `num_pushers` >= 0; year in 2020–2025; quarter in 1–4 |
| DQ-004 | Duplicate grain | No duplicate `(iso2_code, language, year, quarter)` rows after documented normalization |
| DQ-005 | Snapshot coverage | Q4 exists for all six years |
| DQ-006 | Economy suppression | Missing/suppressed cells are documented; no zero imputation |
| DQ-007 | Aggregate handling | Non-economy aggregate rows are excluded from economy summation |
| DQ-008 | Language identity | Raw labels and canonical mapping are both retained |
| DQ-009 | Ranking | Recomputed ranks agree with sorted metric values |
| DQ-010 | Reproducibility | Same source revision and configuration produce identical output |
| DQ-011 | Source integrity | Source URL, retrieval timestamp, upstream commit SHA and file checksum are recorded |
| DQ-012 | Frame integrity | Final render contains exactly 900 frames at 30 fps |

A missing row is **not** equivalent to a measured zero. Suppressed or unavailable observations must remain missing and be handled explicitly.

## 5. Visualization specification

| Parameter | Specification |
|---|---|
| Title | Programming Language Trends |
| Canvas | 1920×1080 |
| Frame rate | 30 fps |
| Duration | Exactly 30 seconds |
| Frame count | Exactly 900 |
| Container | MP4 |
| Video codec | H.264 |
| Visual theme | GitHub-dark inspired, `#0D1117` to `#161B22` |
| Primary text | High-contrast white |
| Race | Top 10 languages |
| Labels | Language, reported pusher count, rank and year |
| Intro | 2 seconds |
| Main animation | 26 seconds |
| Outro | 2 seconds |

### 5.1 Timeline

- Frames 0–59: title, metric definition, source attribution.
- Frames 60–839: six annual Q4 snapshots, 130 frames per year (4.333… seconds); interpolate positions and displayed counts smoothly between snapshots.
- Frames 840–899: final ranking, 2025 Q4 label, metric caveat and source attribution.

Use continuous interpolation for bar positions and numeric labels. Avoid abrupt rank swaps, label collisions and discontinuous scale changes. The year transition must be readable and must not imply quarterly observations where only annual Q4 snapshots are shown.

### 5.2 Color and branding

Use restrained language-associated colors where a stable and defensible mapping exists. The color map is a visual aid, not an official GitHub language identity system. Store it in a versioned configuration file and provide a neutral fallback for unmapped languages. Maintain contrast and do not rely on color alone to identify a language.

## 6. Required deliverables

### Data and analysis
- Raw source snapshot or immutable upstream revision reference.
- Source metadata: retrieval date, commit SHA, checksum, license and datasheet version.
- Cleaned Q4 dataset for 2020–2025.
- Language normalization/color mapping.
- Annual Top-10 table and rank history.
- Data-quality report including suppressed/missing economy coverage.

### Production
- Editable source project and deterministic render instructions.
- 1920×1080, 30 fps, exactly 30-second MP4.
- Machine-readable CSV used by the animation.
- Render metadata and validation report (duration, frame count, dimensions, codec, frame rate).
- Source attribution visible in the video and included in project documentation.

## 7. Reproducibility and implementation boundary

The analysis must be reproducible from the upstream CSV and a pinned source revision. Do not manually type chart values into the animation source. The chart must consume the validated machine-readable output.

Suggested logical pipeline:

`Acquire → Pin Source → Validate Schema → Normalize Labels → Filter Q4 → Aggregate Economies → Rank → Export CSV → Animate → Render → Verify`

The implementation should separate:
- acquisition and source pinning;
- data validation and transformation;
- chart configuration;
- animation/rendering;
- artifact verification.

No API key or paid data source is required by the documented public dataset workflow.

## 8. Known limitations

1. The source covers public activity on GitHub only.
2. The source is aggregated by economy and quarter, not by individual developer or repository.
3. Economy-language cells below the 100-unique-developer threshold are not reported.
4. IP-based location assignment can be affected by VPNs and location estimation.
5. A developer can count toward multiple languages in one quarter.
6. GitHub repository-language detection determines language attribution; the dataset is not a direct survey of developer preference.
7. Q4 snapshots represent a quarter, not a full-year cumulative total.
8. The sum of reported economies is a lower-bound estimate where cells are suppressed; it must not be presented as a complete global census.

## 9. Current execution status

| Work item | Status | Evidence |
|---|---|---|
| Scope 2020–2025 | `VERIFIED` | User-approved scope in project conversation |
| Official source repository identified | `VERIFIED` | github/innovationgraph README |
| Dataset schema and metric definition inspected | `VERIFIED` | Upstream `docs/datasheet.md` |
| Source CSV content retrieved for analysis | `VERIFIED` | 190,246 rows parsed at pinned upstream revision |
| Q4 coverage and 2025 Q4 availability | `VERIFIED` | All six Q4 snapshots present; coverage CSV committed |
| Data aggregation and Top-10 ranking | `VERIFIED` | 1,744 full-series rows and 60 Top-10 rows committed |
| Animation source | `COMMITTED / NOT RUN` | Renderer committed; runtime execution not performed |
| MP4 render and QA | `NOT_RUN` | Renderer execution and FFprobe verification pending |

**No chart values, rankings, CSV, animation source, or MP4 are claimed as produced in this commit.** The next execution gate is to run the unit tests and rendering pipeline in a Python + FFmpeg runtime, then retain the verification report with the MP4.

## 10. References

1. GitHub Innovation Graph repository: https://github.com/github/innovationgraph
2. Languages CSV: https://github.com/github/innovationgraph/blob/main/data/languages.csv
3. Official datasheet: https://github.com/github/innovationgraph/blob/main/docs/datasheet.md
4. Innovation Graph portal: https://innovationgraph.github.com/
5. Dataset license: https://creativecommons.org/publicdomain/zero/1.0/

## 11. Change control

Changes to metric definition, aggregation, annual snapshot selection, language normalization or source dataset version require a recorded rationale and updated validation evidence. Never compare a revised methodology with the prior series without marking the discontinuity.


## 12. Verified extraction results (2026-12-11)

The complete upstream `data/languages.csv` was retrieved in line ranges and parsed through its final row. The upstream file at the pinned revision contains 190,246 data rows and reaches 2026 Q2. The source commit and CSV blob are pinned below.

- Upstream commit: `8d31adc0dd85e8580c2e4659a3c5ddc888abdc44`
- Upstream CSV blob SHA: `fd7cbd26c71ac10c850a1217929adb7140f63ac7`
- Source URL at pinned commit: https://github.com/github/innovationgraph/blob/8d31adc0dd85e8580c2e4659a3c5ddc888abdc44/data/languages.csv
- Parsed data rows: 190,246
- Duplicate Q4 grain keys for selected years: 0
- All six requested Q4 snapshots were present.

### 12.1 Q4 coverage

| Year | Reported economies | Programming-language/economy rows | Distinct programming labels |
|---:|---:|---:|---:|
| 2020 | 139 | 4,779 | 257 |
| 2021 | 144 | 5,103 | 266 |
| 2022 | 154 | 5,796 | 293 |
| 2023 | 157 | 6,222 | 314 |
| 2024 | 166 | 6,532 | 304 |
| 2025 | 172 | 7,226 | 310 |

### 12.2 Annual Top 10

Values below are sums of the reported economy-level unique-pusher counts for Q4. They are not annual totals and not mutually exclusive market shares.

| Rank | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---:|---|---|---|---|---|---|
| 1 | JavaScript — 1,944,738 | JavaScript — 2,192,171 | JavaScript — 2,702,788 | JavaScript — 3,047,854 | JavaScript — 3,516,423 | JavaScript — 4,796,513 |
| 2 | Python — 1,170,038 | Python — 1,310,888 | Python — 1,623,098 | Python — 1,907,885 | Python — 2,299,134 | Python — 3,457,974 |
| 3 | Shell — 1,123,467 | Shell — 1,190,472 | Shell — 1,419,345 | Shell — 1,261,330 | Shell — 1,353,992 | TypeScript — 2,175,422 |
| 4 | Java — 754,043 | Java — 765,669 | Java — 883,955 | TypeScript — 967,388 | TypeScript — 1,232,206 | Shell — 1,924,701 |
| 5 | C++ — 462,320 | Dockerfile — 548,919 | TypeScript — 744,070 | Java — 908,666 | Dockerfile — 953,821 | Dockerfile — 1,434,493 |
| 6 | Dockerfile — 449,806 | TypeScript — 530,695 | Dockerfile — 685,524 | Dockerfile — 807,822 | Java — 917,654 | Java — 1,037,822 |
| 7 | Ruby — 430,705 | C++ — 470,932 | C++ — 600,253 | C++ — 652,716 | C++ — 722,855 | C++ — 891,073 |
| 8 | Makefile — 408,047 | C — 448,629 | C — 574,351 | C — 641,362 | C — 701,074 | C — 870,506 |
| 9 | C — 404,350 | Makefile — 435,940 | Makefile — 506,079 | Makefile — 535,712 | Makefile — 581,553 | Makefile — 730,346 |
| 10 | TypeScript — 395,619 | PHP — 399,590 | PHP — 437,410 | PHP — 464,063 | PHP — 496,797 | PHP — 558,373 |

**Interpretation constraint:** GitHub's upstream `language_type=programming` classification includes labels such as Dockerfile and Makefile. They are retained because the source classifies them as `programming`; this is not a manually curated list of general-purpose programming languages. If a stricter language taxonomy is desired, it must be a separate, documented view rather than silently changing the source classification.

### 12.3 Reproducible artifacts committed

- `data/top10-q4-2020-2025.csv`: 60 ranked observations.
- `data/coverage-q4-2020-2025.csv`: per-year economy and row coverage.
- `scripts/build_dataset.py`: standard-library Python extraction and validation script using the pinned upstream commit.

The extraction and ranking results were computed from the retrieved source ranges in this execution. The Python script is committed for reproducibility but has **not** been executed in a local Python runtime here. The CSV artifacts are therefore source-derived outputs, not a claim that the committed script passed an independent runtime test.

## 13. Revised execution status

| Work item | Status | Evidence |
|---|---|---|
| Scope and source definition | `VERIFIED` | User-approved scope and upstream datasheet |
| Source commit and CSV blob pinned | `VERIFIED` | Commit SHA and blob SHA above |
| Full CSV retrieved and parsed | `VERIFIED` | 190,246 parsed rows; final source quarter 2026 Q2 |
| Six Q4 snapshots present | `VERIFIED` | Coverage table |
| Duplicate selected grain keys | `PASS` | 0 duplicates |
| Top-10 rankings calculated | `VERIFIED` | 60 rows in ranked CSV |
| Reproducibility script committed | `COMMITTED / NOT RUN` | `scripts/build_dataset.py` |
| Local script test | `NOT RUN` | Python runtime unavailable in this execution |
| Motion graphics source | `COMMITTED / NOT RUN` | `scripts/render_animation.py` |
| 900-frame MP4 render and QA | `NOT RUN` | Next stage |

The animation source is committed and consumes the complete Q4 series CSV. The next gate is runtime testing, followed by rendering and FFprobe verification. No MP4 is claimed as delivered.


### 12.4 Complete series for interpolation

A second extraction pass generated `data/q4-language-series-2020-2025.csv`, containing 1,744 year-language observations across the six Q4 snapshots. This is the complete set of source-classified programming labels with reported values, not only the Top 10. The animation uses this file to calculate the live Top 10 at each interpolated frame.

When a language has no reported row in a particular snapshot, the renderer uses zero **reported count** for interpolation only. This is not an assertion that the true number of developers is zero; suppression and missing reporting remain limitations of the upstream metric.

### 12.5 Animation source and runtime

- `scripts/render_animation.py`: 1920×1080 Matplotlib renderer, 30 fps, 900 frames, 2-second intro, 26-second race, 2-second outro.
- `scripts/verify_render.py`: FFprobe-based acceptance checks for H.264, dimensions, frame rate, frame count and duration.
- `requirements.txt`: Python visualization dependencies.
- External runtime requirement: FFmpeg with H.264 encoding support and FFprobe.

The main animation uses 130 frames per annual snapshot interval; the 2025 state is held for the final 130 frames of the race. Intermediate values are eased visual interpolation between Q4 snapshots, not observed quarterly data.

## 14. Production execution commands

From the project directory:

```bash
python -m pip install -r requirements.txt
python scripts/build_dataset.py
python scripts/render_animation.py
python scripts/verify_render.py
```

The build script downloads the source at the pinned commit. The render script consumes the committed Q4 series CSV. The verification script must pass before the MP4 is marked `PASS` or distributed.


## 15. Engineering validation added (2026-12-11)

A regression test module now covers:
- six-year Q4 input coverage;
- rejection of non-Q4 observations;
- duplicate `(year, language)` keys;
- negative reported counts;
- annual transition boundaries and smoothstep midpoint behavior.

The renderer's CSV loader now validates quarter, numeric fields, non-negative counts, non-empty language labels, and duplicate year-language keys before animation. This closes a prior silent-overwrite risk in which duplicate rows could replace one another in memory.

Run the focused suite from this project directory:

```bash
python -m unittest discover -s tests -v
```

Runtime execution has not been performed in this environment. Therefore the tests are **committed / NOT RUN**, not PASS. MP4 rendering and FFprobe acceptance remain **NOT RUN**.
