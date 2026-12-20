# Repository Intelligence Workflows

## Workflow A — GitHub presentation and first discovery

1. Open [EKTA GitHub repository](https://github.com/metsam-mastem/EKTA).
2. Read the root README and its navigation.
3. Follow the [Repository Intelligence index](README.md).
4. Confirm the default branch and latest commit before analysis.
5. Review the existing governance, architecture and validation workflows.
6. Record missing metadata as a finding; do not infer settings that were not read.

## Workflow B — Local bounded ingestion

From the repository root:

```bash
python tools/repo_intelligence.py --profile quick
python tools/repo_intelligence.py --profile architecture
```

For a documented deep-analysis need:

```bash
python tools/repo_intelligence.py --profile full \
  --max-file-bytes 262144 \
  --max-total-chars 1200000 \
  --chunk-chars 160000
```

Inspect:
- `build/repo-intelligence/manifest.json`
- `build/repo-intelligence/SUMMARY.md`
- `build/repo-intelligence/dependency-graph.json`
- `build/repo-intelligence/diagrams/`
- `build/repo-intelligence/gitingest/<profile>/`

The output path must remain under the ignored repository-local `build/` directory, as enforced by the existing tool.

## Workflow C — Hosted GitIngest

1. Confirm the source revision and disclosure classification.
2. Prefer a public, sanitized branch.
3. Open `https://gitingest.com/metsam-mastem/EKTA` or paste the GitHub URL into the service.
4. Use path and file-size controls for a bounded analysis.
5. Inspect summary, tree, included files and omissions.
6. Compare the digest against the local manifest.
7. Do not paste credentials or confidential material.
8. Record the service URL, date, revision and selected scope in the research record.

## Workflow D — GitDiagram generation and review

1. Open `https://gitdiagram.com/metsam-mastem/EKTA`.
2. Inspect the overview, groups, component nodes and labeled edges.
3. Confirm each important path against the repository.
4. Compare with local Mermaid and static import output.
5. Export Mermaid if it materially improves canonical documentation.
6. Review and edit the Mermaid before committing.
7. Regenerate after significant architecture changes.

## Workflow E — AI agent access

- Public Markdown diagram: `https://gitdiagram.com/metsam-mastem/EKTA.md`
- MCP endpoint: `https://gitdiagram.com/mcp`

Before connecting an agent, inspect the current MCP tool list and permissions. Do not assume that the endpoint has write access; its documented purpose is read-oriented repository architecture retrieval. Any agent-authored changes still follow EKTA's branch, test and approval rules.

## Workflow F — Update cadence

| Trigger | Action |
|---|---|
| README / module boundary changed | Re-run quick and GitDiagram |
| Runtime or schema architecture changed | Re-run architecture profile and diagram review |
| Major release/tag | Capture revision-bound digest and architecture snapshot if useful |
| New submodule | Review license, exact commit and ingestion policy |
| Large corpus added | Re-evaluate size limits, exclusions and full-profile budget |
| Security-sensitive change | Prefer local analysis; no hosted upload without approval |

## Evidence record template

```yaml
tool:
source_url:
source_revision:
accessed_at_utc:
profile_or_scope:
include_patterns: []
exclude_patterns: []
limits: {}
output_sha256:
omissions_reviewed: false
privacy_review:
reviewer:
status: NOT_RUN
notes:
```
