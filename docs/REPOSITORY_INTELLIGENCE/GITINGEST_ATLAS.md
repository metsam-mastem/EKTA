# GitIngest Atlas

**Document ID:** EKTA-RI-GI-0001  
**Canonical service:** [https://gitingest.com/](https://gitingest.com/)  
**Documentation/API reference:** [https://gitingest.com/docs](https://gitingest.com/docs)  
**AI-agent integration guide:** [https://gitingest.com/llms.txt](https://gitingest.com/llms.txt)  
**Open-source implementation:** [coderamp-labs/gitingest](https://github.com/coderamp-labs/gitingest)  
**License observed in upstream repository:** MIT  
**Status:** RESEARCHED — integration guidance; live service execution NOT RUN.

## 1. Purpose and output model

GitIngest converts a Git repository, repository subdirectory or local directory into a prompt-oriented text digest. Its documented output includes a summary, directory tree and file contents, with statistics such as file/directory structure, extract size and token count. The project also provides a CLI and Python package.

The result is a text-oriented view of selected repository content. It is not a dependency graph, build result, semantic knowledge graph or proof that the included code is correct.

## 2. Access methods

### Hosted web interface

- Open [gitingest.com](https://gitingest.com/).
- Submit a Git repository URL.
- The URL shortcut replaces `github.com` with `gitingest.com` (for example, `https://github.com/owner/repo` → `https://gitingest.com/owner/repo`).
- Configure include/exclude patterns and maximum file size where the UI exposes them.
- Inspect the summary, directory structure and file content before copying or downloading.

### CLI

Upstream documents installation through pip or pipx and the `gitingest` command.

```bash
python -m pip install gitingest
gitingest https://github.com/metsam-mastem/EKTA
gitingest https://github.com/metsam-mastem/EKTA/tree/main/docs/REPOSITORY_INTELLIGENCE
```

Private repositories require a GitHub token. Prefer a short-lived, least-privilege token supplied through a protected environment variable or approved secret manager. Never place a real token in shell history, source files, process logs or generated digests.

### CLI controls for automation

The current agent guide documents:
- `-i / --include-pattern`: include matching files;
- `-e / --exclude-pattern`: exclude matching files;
- `-s / --max-size`: per-file size ceiling in bytes;
- `-b / --branch`: choose a branch;
- `-t / --token`: private-repository token;
- `-o / --output`: output path or `-` for stdout.

The web UI is intended for human interaction. For repeatable agent, CI or batch workflows, use the CLI or Python package rather than browser automation.

### Python API

Upstream documents `ingest()` and `ingest_async()`, returning a tuple containing summary, tree and content. The function accepts a repository URL or local directory, with controls including maximum file size, include/exclude patterns, branch/tag, Git-ignored-file inclusion, submodules, token and optional output path.

```python
from gitingest import ingest

summary, tree, content = ingest(
    "https://github.com/metsam-mastem/EKTA",
    max_file_size=10_000_000,
    include_patterns={"*.md", "*.py", "*.yml", "*.yaml", "*.json"},
    exclude_patterns={"*.lock", "*.svg", "*.png", "*.jpg"},
    include_submodules=False,
)
```

The example is illustrative. Confirm the installed package's current signature and pattern semantics before automating it; upstream APIs can change.

### Self-hosted API

The hosted documentation currently exposes a FastAPI/OpenAPI surface with:
- `GET /health`
- `GET /llms.txt`
- `GET /api` (OpenAPI document)
- `POST /api/ingest`
- `GET /api/{user}/{repository}`
- `GET /api/download/file/{ingest_id}`

Read the live OpenAPI schema before writing a client. Do not infer request/response field names from endpoint names alone.

## 3. Inclusion and exclusion controls

Upstream documents:
- `.gitignore` exclusions by default;
- `.gitingestignore` support;
- include/exclude glob patterns;
- a per-file size threshold;
- optional branch/tag selection;
- optional submodule inclusion;
- optional inclusion of Git-ignored files.

For EKTA:
- Start with documentation and source code, not all binary assets.
- Exclude credentials, environment files, private identity material, caches, build outputs, generated datasets, model weights, archives and irrelevant binary media.
- Keep `include_submodules=False` unless each submodule is separately authorized and intentionally in scope.
- Do not set `include_gitignored=True` for routine analysis.
- Prefer a narrow subsystem path when researching a domain.
- Use the local EKTA bundle generator first for a bounded, reviewable input.

## 4. Privacy and security

The service's website states that a supplied PAT is not stored in its backend, is used for cloning and discarded from memory, browser caching is not used, and cloned repositories are deleted after processing. These are provider statements, not an independent security audit or contractual guarantee.

EKTA policy:
1. Treat every hosted ingest as external disclosure of the selected source files.
2. Never ingest secrets or sensitive user data.
3. Prefer public, sanitized branches for hosted experiments.
4. For private repositories, review token scope, retention claims, data processing terms and organizational policy before use.
5. For confidential code, use local GitIngest or EKTA's local generator and keep model access inside the approved trust boundary.

## 5. EKTA integration

Existing local implementation:
- `tools/repo_intelligence.py`
- `tests/test_repo_intelligence.py`
- `docs/REPOSITORY_INTELLIGENCE.md`

The local generator is intentionally separate from the hosted service. It prepares deterministic, bounded, hash-traceable bundles without network calls. Use its `quick`, `architecture` and `full` profiles as the first selection stage.

Recommended mapping:

| EKTA output | GitIngest use |
|---|---|
| `build/repo-intelligence/manifest.json` | Provenance and completeness check |
| `build/repo-intelligence/gitingest/<profile>/part-*.txt` | Bounded content inputs |
| `SUMMARY.md` | Run summary |
| `dependency-graph.json` | Separate static Python import evidence |
| `diagrams/*.mmd` | Local visualization evidence |

Do not treat the local generator's output as an exact replica of GitIngest's formatting or filtering behavior.

## 6. Operational procedure

1. Confirm the source repository and full commit SHA.
2. Confirm public/private classification and disclosure permission.
3. Run local `quick` profile and inspect the manifest.
4. Run `architecture` for subsystem architecture.
5. Run `full` only with a documented need and reviewed output budget.
6. If hosted ingest is justified, use a sanitized public source or approved least-privilege private access.
7. Record the date, tool version, source SHA, selected path, filters, maximum sizes and output hash.
8. Review omitted/truncated files and compare against the actual repository tree.
9. Convert durable findings into EKTA documentation, tests or ADRs; do not commit raw sensitive digests.

## 7. Known limitations

- Text digest is not semantic understanding.
- File selection and size limits can omit important source.
- Dynamic loading, plugin registries, generated code and runtime wiring may not be obvious from a text dump.
- Submodules are not included unless explicitly requested.
- A digest is revision-specific and becomes stale when the source changes.
- Token counts and size statistics depend on the tool's tokenizer and implementation version.

## Sources

- [GitIngest official site](https://gitingest.com/)
- [GitIngest API documentation](https://gitingest.com/docs)
- [GitIngest AI-agent integration guide](https://gitingest.com/llms.txt)
- [Upstream README](https://github.com/coderamp-labs/gitingest)
- [Upstream ingestion entrypoint](https://github.com/coderamp-labs/gitingest/blob/main/src/gitingest/entrypoint.py)
- [Upstream MIT license](https://github.com/coderamp-labs/gitingest/blob/main/LICENSE)
