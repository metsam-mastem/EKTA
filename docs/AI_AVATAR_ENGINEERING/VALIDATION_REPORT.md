# Validation and Evidence Report

**Scope:** AI Avatar plugin black-box analysis, source registration, atlas registration, CPU-only planning utilities and targeted CI definition.  
**Date:** 2026-12-23  
**Evidence policy:** no PASS without an executed command and recorded result.

| Check | Status | Evidence |
|---|---|---|
| Repository governance inspected | PASS | `AGENTS.md` and subsystem authorities inspected |
| AI Avatar tool schemas inspected | PASS | Availability checker, prompt generator and partner-link tool descriptions/schemas |
| Prompt generation behavior sampled | PASS | Synthetic fictional-subject request returned structured prompt, negative prompt, three variations and tips |
| Video planner / size guide callable schemas | BLOCKED | Availability flags exposed; callable schemas absent from current tool inventory |
| SOURCE duplicate IDs checked before insertion | PASS | Ten unique source IDs; canonical catalog count 149 |
| Derived resource projection reconciled | PASS | 209 records; 149 SOURCE_CATALOG records |
| Atlas registry | PASS | EKTA-ATL-000013 resolves to its entry document |
| Python compilation | PASS | Targeted Actions run 51246956993 |
| Metadata validator | PASS | Five validator checks passed in run 51246956993 |
| CPU planning unit tests | PASS | 9 tests passed in run 51246956993 |
| SOURCE acquisition validation | PASS | Actions run 51246956855 |
| Atlas registry validation | PASS | Actions run 51246956891 |
| Resource registry validation | PASS | Actions run 51246957044 |
| Full repository validation | NOT RUN / IN PROGRESS | Run 51246957026 and subsequent PR-head run must be checked |
| JSON Schema semantic validation | NOT RUN | Schemas parse as JSON; no formal JSON Schema validator invoked |
| Model inference | NOT RUN | No model weights acquired or runtime connected |
| GPU benchmark | NOT RUN | No target GPU worker executed |
| Commercial license review | BLOCKED | Third-party model/data terms remain unresolved for several candidates |
| Merge | NOT PERFORMED | PR review and explicit owner approval remain required |

## Reproduction commands

```bash
python -m py_compile tools/avatar_engineering/prompt_compiler.py tools/avatar_engineering/validate.py
python tools/avatar_engineering/validate.py
python -m unittest discover -s tests -p 'test_avatar_*.py' -v
```

## CI evidence

- [AI Avatar validation — run 51246956993](https://github.com/metsam-mastem/EKTA/actions/runs/51246956993)
- [SOURCE acquisition validation — run 51246956855](https://github.com/metsam-mastem/EKTA/actions/runs/51246956855)
- [Atlas Registry Validation — run 51246956891](https://github.com/metsam-mastem/EKTA/actions/runs/51246956891)
- [Resource Registry Validation — run 51246957044](https://github.com/metsam-mastem/EKTA/actions/runs/51246957044)

## Known limitations

- The local prompt compiler is a native EKTA implementation, not a reconstruction of private plugin code.
- Subtitle timing is word-count estimation and must be aligned to actual audio.
- Canvas profiles are generic production presets, not verified platform upload policies.
- External model repositories are registered as metadata only; no source archive or checkpoint was downloaded.
- A repository's code license does not clear model weights, training datasets, bundled dependencies, voices or sample media.
