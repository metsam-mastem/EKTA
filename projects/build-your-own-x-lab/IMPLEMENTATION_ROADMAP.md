# Build Your Own X Lab — Implementation Roadmap

**Version:** 0.1.0  
**Status:** PROPOSED  
**Execution mode:** staged, additive, evidence-gated

## Work packages

| ID | Work package | Deliverable | Acceptance criteria | Initial status |
|---|---|---|---|---|
| BYOX-WP-01 | Snapshot ingestion | Deterministic README parser | Stable IDs, repeatable counts, parser tests | NOT STARTED |
| BYOX-WP-02 | Structured catalogue | JSON Schema + JSON records | Required fields, uniqueness, canonical URLs | NOT STARTED |
| BYOX-WP-03 | Taxonomy mapping | External-to-EKTA crosswalk | No uncontrolled global taxonomy changes | NOT STARTED |
| BYOX-WP-04 | Provenance and license audit | Source register | Per-resource scope and evidence | PARTIAL: curated sample only |
| BYOX-WP-05 | Link validation | Link checker and report | Redirect-aware, rate-limit-aware, timestamped | NOT STARTED |
| BYOX-WP-06 | Prerequisite graph | Typed dependency records | Explicit relation types and cycle handling | NOT STARTED |
| BYOX-WP-07 | Hardware fit | Resource profiles | Device constraints and measured evidence | NOT STARTED |
| BYOX-WP-08 | Learning paths | Path definitions | Objectives, prerequisites, acceptance criteria | NOT STARTED |
| BYOX-WP-09 | Execution and tests | Isolated runner | Resource limits, logs, reproducible environment | NOT STARTED |
| BYOX-WP-10 | Offline explorer | Static web interface | Search, filters, source links, offline operation | NOT STARTED |
| BYOX-WP-11 | Productization assessment | Opportunity records | Problem/customer/value/cost/validation evidence | NOT STARTED |

## Suggested sequence

### Phase 0 — Baseline and integrity
- Preserve the upstream snapshot and SHA.
- Reconcile category inventory with parser output.
- Establish source IDs and source register schema.
- Confirm EKTA taxonomy mappings without mutating global taxonomy.

### Phase 1 — Machine-readable catalogue
- Implement parser and tests.
- Store source records in JSON/YAML.
- Generate CSV and Markdown as deterministic projections.
- Add schema and duplicate detection.

### Phase 2 — Assurance
- Implement link, freshness, provenance, and license checks.
- Add hardware-fit fields.
- Generate machine-readable evidence records.
- Add CI validation for catalogue integrity.

### Phase 3 — Learning and execution
- Build prerequisite graph and learning-path generator.
- Define small exercises with expected outputs.
- Add isolated execution only after security design and explicit approvals.
- Capture logs and artifacts.

### Phase 4 — Offline workbench
- Build a static local-first interface.
- Search by domain, technology, language, difficulty, hardware, and validation status.
- Expose provenance and uncertainty in every resource view.

### Phase 5 — Productization
- Select opportunities using user pain, willingness to pay, implementation cost, support burden, and legal feasibility.
- Pilot one local-document search/knowledge product before expanding into a general platform.
- Do not treat technical novelty as market validation.

## Resource-efficient pilot

Recommended initial pilot:
1. Parse the upstream README into structured records.
2. Fully assess 5–10 resources rather than shallowly claiming all 360 are validated.
3. Run one small Python learning exercise and one small database exercise in a disposable environment.
4. Build a static search page from the catalogue.
5. Measure storage, startup time, memory, and offline behavior on target hardware.

The pilot must not require a paid model API, cloud database, GPU, or deployment service.

## Exit criteria for v0.2

- Parser tests pass against a pinned fixture.
- All records have unique stable IDs.
- Every record has source URL, observed date, and license status.
- Unknown rights are blocked from reuse.
- Category counts reconcile to the pinned snapshot.
- Validation output records NOT RUN where checks were not executed.
- No existing EKTA subsystem or taxonomy was modified unintentionally.
