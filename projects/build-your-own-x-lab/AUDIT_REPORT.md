# Build Your Own X — Upstream Audit Report

**Prepared for EKTA:** 2026-12-11  
**Upstream snapshot audited:** 2026-11-19  
**Repository:** https://github.com/codecrafters-io/build-your-own-x  
**Default branch at snapshot:** `master`  
**Upstream commit:** `94e4be4102452119008fe47199f3cb915abe0c50`  
**README blob:** `106e5657e728748ecd60682ce27bf571bf3edaab`  
**Audit status:** STATIC INSPECTION COMPLETED; LIVE LINK AND EXECUTION TESTS NOT RUN

> Freshness boundary: this report uses the latest observed README commit dated 2026-11-19. Repository metadata was checked on 2026-12-11. Link health, all PR states, and tutorial execution were not comprehensively revalidated.

## 1. Executive conclusion

`codecrafters-io/build-your-own-x` is a high-value, community-curated index of tutorials and projects for reconstructing technologies from first principles. It is not itself a runnable learning platform, framework, test harness, or quality-assured catalogue. Its primary value is discovery and breadth. The missing engineering layer is structured metadata, source-health validation, prerequisite mapping, hardware-fit assessment, reproducibility, and measurable completion evidence.

The audited README snapshot contained **383 resource bullets across 31 sections**, including `Uncategorized`. These counts are parser-derived and must be revalidated against the current README before reuse as live metrics.

## 2. Repository facts observed

- Public repository: https://github.com/codecrafters-io/build-your-own-x
- Maintainer identity displayed in repository metadata: CodeCrafters; origin attributed to Daniel Stefanovic.
- Repository metadata checked 2026-12-11: 568,591 stars; 53,085 forks; 6,799 subscribers. These counters are volatile and are not quality metrics.
- Repository created: 2018-05-09.
- Latest observed push at refresh: 2026-11-19 05:32:02 UTC (commit `94e4be4102452119008fe47199f3cb915abe0c50`).
- Root files observed: `.gitattributes`, `ISSUE_TEMPLATE.md`, `README.md`, `codecrafters-banner.png`.
- No application source or root `.github/workflows` directory was present in the inspected root listing.
- README displays a CC0 1.0 declaration. GitHub API metadata did not return a recognized SPDX license value. Treat this as the upstream repository's stated compilation license, not a blanket license for linked books, tutorials, code, images, or videos.
- The repository's `open_issues_count` metadata must not be interpreted as pure issue count because GitHub's counter can include pull requests.

## 3. Quantitative inventory

The snapshot parser found 383 resource bullets and 31 section headings. `Uncategorized` contained 64 entries (16.7%). Programming Language contained 44 entries, Game 35, and Blockchain / Cryptocurrency 21. The extraction counts list bullets; they do not measure quality, freshness, reproducibility, or implementation completeness.

The full count is in [CATEGORY_INVENTORY.csv](CATEGORY_INVENTORY.csv). Extraction used the README at the pinned commit above; headings and list bullets were counted separately, with the parser resetting at every Markdown heading.

## 4. Structural defects and limitations

### 4.1 Navigation drift — resolved in refreshed snapshot

The 2026-11-13 audit found that the table of contents omitted `Distributed Systems`. The refreshed 2026-11-19 README includes it in the table of contents. This specific defect is therefore marked resolved in the newer snapshot.

### 4.2 Contribution taxonomy drift

The issue template did not match the README taxonomy. It omitted categories including Distributed Systems, Memory Allocator, Processor, and Web Browser, while using `Web Search Engine` where the README used `Search Engine`.

### 4.3 Unclassified resources

`Uncategorized` contained 64 entries, including examples such as Nand2Tetris, video player, hash table, terminal emulator, system call, MQTT broker, debugger, module bundler, DNS server, recommender systems, and video encoding. This is a material taxonomy debt, not a negligible remainder.

### 4.4 No integrated execution or evidence layer

The root repository is an index. The inspected structure did not provide a built-in prerequisite engine, learner profile, machine-readable catalogue, project runner, test harness, or evidence ledger.

### 4.5 External-source variability

A listed link is not evidence that the resource is alive, current, free, reproducible, accessible, secure, or commercially reusable. Each linked resource needs independent review.

## 5. Activity and proposed additions observed at snapshot

The latest observed upstream commit is `94e4be4102452119008fe47199f3cb915abe0c50` (2026-11-19), merging PR #2074 and adding **Building a Coding Agent From Scratch (Python)** to AI Model. The refreshed inventory also reflects changes in other sections.

The following PR states were recorded in the older 2026-11-13 audit and are historical only; refresh them before relying on their status:
- PR #2097 — Reasoning Model from Scratch: https://github.com/codecrafters-io/build-your-own-x/pull/2097
- PR #2098 — Custom LLM Evaluation Harness: https://github.com/codecrafters-io/build-your-own-x/pull/2098
- PR #2100 — AI Engineering course: https://github.com/codecrafters-io/build-your-own-x/pull/2100
- PR #2086 — stale-link refresh proposal: https://github.com/codecrafters-io/build-your-own-x/pull/2086

PR state is time-sensitive and requires a fresh check before relying on it.

## 6. Selected complementary resources

| Resource | Main engineering value | Constraints / caution |
|---|---|---|
| AI Engineering — https://github.com/Amey-Thakur/AI-ENGINEERING | 50 lessons / 10 phases; Python, neural networks, language models, retrieval, agents, evaluation, safety, attention and Transformer blocks | Candidate low-cost pilot; author describes standard-library-only offline lessons. Independently run checks and inspect license before reuse. |
| LLMs from Scratch — https://github.com/rasbt/LLMs-from-scratch | Tokenization, embeddings, attention, Transformer, pretraining and fine-tuning | PyTorch dependencies; author describes conventional-laptop use for core chapters. License metadata was `NOASSERTION` in inspected response; commercial code reuse requires legal clarification. |
| RAG from Scratch — https://github.com/langchain-ai/rag-from-scratch | Indexing, retrieval, generation, notebook-based learning | Last observed push 2025-06-26; license metadata not recognized in the inspected response. Treat as a learning reference pending maintenance/license review. |
| Vector Database from Scratch — https://github.com/skyzh/vector-db-from-scratch | Arrow/DataFusion, IVFFlat, NSW, HNSW, IVF-PQ, query planning and benchmarking | Advanced Rust/database course. Code is Apache-2.0; book/text/figures are CC BY-NC-SA 4.0. SIFT1M benchmark data is acquired separately. |
| Build Your Own Kafka — https://github.com/buildthingsuseful/build-your-own-kafka | Broker-like distributed messaging system | MIT-licensed repository in the inspected metadata; advanced exercise. |
| Nand2Tetris — https://www.nand2tetris.org/ | Computer architecture from logic gates through software stack | Strong foundational curriculum; appeared under Uncategorized in the snapshot. |
| Ray Tracing in One Weekend — https://raytracing.github.io/books/RayTracingInOneWeekend.html | CPU ray tracer and rendering fundamentals | Good small rendering exercise; check book/code licensing independently for reuse. |
| Build Your Own X with Vibe Coding — https://github.com/inFaaa/build-your-own-x-vibe-coding | Prompt recipes and AI-assisted short build/test loops | Snapshot root contained README and `mini-gpt`; README described a broader structure not present in the inspected root. License metadata absent; treat as prototype/inspiration. |

## 7. Engineering opportunities

1. Convert README entries into stable structured records.
2. Normalize technology taxonomy without modifying upstream.
3. Track source health, license, provenance, freshness, and access constraints independently.
4. Model prerequisites and hardware requirements.
5. Turn selected tutorials into small reproducible exercises.
6. Record test evidence and distinguish learning completion from product readiness.
7. Identify product opportunities only after technical, legal, and market validation.

## 8. Suitability for constrained local-first development

Recommended first exercises:
- AI Engineering: low-cost conceptual and Python pilot, subject to independent execution.
- A small database tutorial: storage, indexing, and query concepts.
- Search engine: local indexing and retrieval for EKTA documents.
- Ray tracing: small CPU-only rendering exercise.

Defer initially:
- Large model pretraining or fine-tuning.
- Advanced vector database benchmarks requiring large datasets.
- Full operating-system or browser implementations.
- Large distributed systems requiring multiple machines.

Hardware fit is not verified by this audit. Assess each tutorial against actual runtime, RAM, storage, architecture, toolchain, and network requirements before assigning a compatibility status.

## 9. Risk register

| Risk | Severity | Required control |
|---|---|---|
| Stale or dead links | Medium | Scheduled HTTP status checks with redirect and content-type review |
| License ambiguity | High | Per-resource license/provenance record; unknown means no redistribution |
| Stale snapshot | High | Refresh timestamp and upstream commit SHA on every ingestion |
| Taxonomy inconsistency | Medium | Controlled category IDs and alias map |
| Unreproducible tutorials | High | Pinned environment, setup instructions, deterministic tests |
| Hardware mismatch | Medium | Resource profile and measured run evidence |
| False completion claims | High | PASS/FAIL/NOT RUN/BLOCKED with artifact and command evidence |
| Upstream drift | Medium | Snapshot diff and source-change review |

## 10. Audit boundary and non-claims

- The README and selected repository files were statically inspected.
- Selected PRs, metadata, and complementary project READMEs were inspected.
- All 383 upstream links were **not** live-tested.
- No external tutorial code was cloned or executed as part of this audit. The refreshed inventory is static extraction only.
- No benchmark was run on the user's phone or computer.
- No legal opinion was produced.
- No upstream repository content was modified.
- No claim is made that the proposed Build Your Own X Lab has been implemented.

## 11. Recommendation

Treat upstream Build Your Own X as a discovery index. Build an independent, additive EKTA subsystem that enriches selected records with provenance, licensing, prerequisites, hardware fit, reproducibility, validation evidence, and productization pathways. Start with a small pilot before ingesting and validating the full catalogue.
