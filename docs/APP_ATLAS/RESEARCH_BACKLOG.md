# Application Atlas Research Backlog

**Status:** active; no completion claim until all gates pass.

## Phase 0 — Source integrity and sequence
- [x] Open original ZIP and extract four full-resolution JPEGs.
- [x] Record dimensions, byte sizes and SHA-256 hashes.
- [x] Inspect representative crops from all four images.
- [x] Detect alphabetical continuity: supplied order is not alphabetical.
- [ ] Upload original ZIP/JPEG binaries to EKTA and verify byte-for-byte.
- [x] Add a reproducible icon-slot detector and stable candidate slot IDs.\n- [ ] Generate and upload verified contact sheets/crops.

## Phase 1 — Observation ledger
- [x] Preserve initial OCR candidate strings from screenshots 1–3.
- [x] Perform segmented English OCR across screenshots 1–4.
- [x] Perform Persian OCR on screenshot 4 upper sections.
- [ ] Complete visual label transcription for every row in all four screenshots.
- [x] Generate a 924-entry projection-based icon-slot coordinate ledger.\n- [ ] Visually confirm each candidate slot and reconcile the 92-slot difference.\n- [ ] Record one observation per confirmed icon, including coordinate and crop.
- [ ] Separate folders/categories/system shortcuts from app icons.
- [ ] Record repeated icons and duplicate-looking labels without premature merging.
- [ ] Count all visible icons and reconcile count against ledger.

## Phase 2 — Identity resolution
For each observation:
- [ ] Verify official app name and publisher (seven seed records started: Termux, UserLAnd, Acode, OpenCode, F-Droid, Spck Editor, Pydroid 3).
- [ ] Capture Android package ID and official store URL.
- [ ] Confirm icon and label match.
- [ ] Resolve aliases, clones, variants and duplicate candidates.
- [ ] Close ambiguous/not-found items with an explicit reason.

## Phase 3 — Technical research
For each identity:
- [ ] Purpose and feature inventory.
- [ ] Platform/Android compatibility and architecture.
- [ ] Account, cloud and network requirements.
- [ ] Offline behavior and local execution tests/evidence.
- [ ] Pricing, in-app purchase and licensing.
- [ ] Privacy policy, permissions and data handling.
- [ ] API, SDK, CLI, webhook and export/import support.
- [ ] Maintenance signals, releases, issue tracker and known limitations.

## Phase 4 — Source-code and ecosystem mapping
- [x] Find and record initial official repositories for Termux, UserLAnd, Acode and OpenCode.\n- [ ] Find official source repositories for the remaining app identities.
- [ ] Identify repository role: app, backend, SDK, plugin, docs, sample or community integration.
- [ ] Verify license and reuse conditions.
- [ ] Capture README, docs, release, changelog, issues and build instructions.
- [ ] Search related GitHub projects only after identity resolution.
- [ ] Search Hugging Face models, datasets and Spaces only when technically relevant.
- [ ] Record alternative projects and explain functional equivalence/difference.

## Phase 5 — EKTA integration assessment
- [ ] Map capabilities to EKTA subsystems.
- [ ] Identify reusable source code and license compatibility.
- [ ] Identify APIs and automation interfaces.
- [ ] Assess local/offline fit and dependency footprint.
- [ ] Record security, privacy, maintenance and vendor-lock-in risks.
- [ ] Propose adopt/adapt/integrate/replace/reference/avoid decision.

## Phase 6 — Quality assurance and publication
- [x] Add JSONL/schema and cross-reference validator script.\n- [x] Run validator in a clean GitHub Actions checkout; APP ATLAS validation passed (run 50628111059).
- [ ] Validate all URLs and repository ownership.
- [ ] Run duplicate and alias consistency checks.
- [ ] Check every factual claim has evidence.
- [ ] Generate category, publisher, platform, offline, license and integration indexes.
- [ ] Generate unknown/ambiguous/duplicate reports.
- [ ] Verify original assets in a clean clone.
- [ ] Publish a versioned atlas snapshot and change log.

## Priority research waves

1. **EKTA foundation:** Termux, UserLAnd, GitHub, GitLab, Spck Editor, Pydroid 3, Obsidian, Supabase, SQLite Editor, OpenCode, Replit.
2. **AI/agent ecosystem:** Claude, ChatGPT, Gemini, DeepSeek, Qwen, Kimi, Grok, Poe, Perplexity, Manus, Cursor, Hermes Agent, LocalRAG, LobeHub, AnyLLM.
3. **Creation pipeline:** Figma, Canva, Adobe apps, Meshy, Polycam, Nomad Sculpt, PixVerse, Viggle, Suno, InShot, FlipaClip.
4. **Capture and knowledge:** scanning, screenshot, OCR, PDF, notes, cloud storage and clipboard tools.
5. **Communications and infrastructure:** browsers, VPNs, messaging, hosting, server, cloud, networking and automation tools.
6. **Persian/local services:** banking, payments, maps, local marketplaces, messaging and government/service apps.
7. **Remaining long tail:** all other app observations and icon-only entries.

Priority is a work order, not a judgment of app quality.
