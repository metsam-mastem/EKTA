# Validation and Evidence Report

**Scope:** AI Avatar plugin black-box analysis, source registration, atlas registration, CPU-only planning utilities and CI definition.  
**Date:** 2026-12-23  
**Evidence policy:** no PASS without an executed command and recorded result.

| Check | Status | Evidence |
|---|---|---|
| Repository governance inspected | PASS | `AGENTS.md` read from current main |
| Existing Creative Studio/ImageForge/Media Foundry boundaries inspected | PASS | Current subsystem READMEs and schemas inspected |
| AI Avatar tool schemas inspected | PASS | Availability checker, prompt generator and partner-link tool descriptions/schemas |
| Prompt generation behavior sampled | PASS | Synthetic fictional-subject request returned structured prompt, negative prompt, three variations and tips |
| Video planner / size guide callable schemas | BLOCKED | Availability flags exposed; callable schemas absent from current tool inventory |
| SOURCE duplicate IDs checked before insertion | PASS | Ten new unique IDs added; canonical catalog count 149 |
| Derived resource projection reconciled | PASS | Snapshot contains 209 records and 149 SOURCE_CATALOG records |
| Atlas ID collision checked | PASS | Existing maximum EKTA-ATL-000012; new EKTA-ATL-000013 |
| CPU-only prompt/profile/subtitle utilities | IMPLEMENTED | Python standard-library prototype added |
| Unit tests | NOT RUN | Tests authored; CI execution pending PR |
| Metadata validator | IMPLEMENTED | `tools/avatar_engineering/validate.py` added; not yet executed |
| Targeted GitHub Actions workflow | ADDED | `.github/workflows/ai-avatar-validation.yml`; run pending PR |
| JSON Schema semantic validation | NOT RUN | Schemas parse as JSON by design; formal JSON Schema validator not executed |
| Model inference | NOT RUN | No model weights acquired or runtime connected |
| GPU benchmark | NOT RUN | No target GPU worker executed |
| Commercial license review | BLOCKED | Third-party model/data terms remain unresolved for several candidates |
| Merge | NOT PERFORMED | Feature branch and PR review required; no protected/default branch changes |

## Reproduction commands

```bash
python -m py_compile tools/avatar_engineering/prompt_compiler.py tools/avatar_engineering/validate.py
python tools/avatar_engineering/validate.py
python -m unittest tests.test_avatar_prompt_compiler tests.test_avatar_registry -v
```

The targeted workflow executes these checks on GitHub Actions. Its result must be inspected before any PASS status is recorded.

## Known limitations

- The local prompt compiler is a native EKTA implementation, not a reconstruction of private plugin code.
- Subtitle timing is word-count estimation and must be aligned to actual audio.
- Canvas profiles are generic production presets, not verified platform upload policies.
- External model repositories are registered as metadata only; no source archive or checkpoint was downloaded.
- A repository's code license does not clear model weights, training datasets, bundled dependencies, voices or sample media.
