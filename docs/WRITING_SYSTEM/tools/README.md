# Writing System tools

Run from the repository root:

```bash
python docs/WRITING_SYSTEM/tools/writing_lint.py docs/WRITING_SYSTEM/*.md
python docs/WRITING_SYSTEM/tools/markdown_integrity.py docs/WRITING_SYSTEM/*.md
python docs/WRITING_SYSTEM/tools/terminology_lint.py docs/WRITING_SYSTEM/*.md
python docs/WRITING_SYSTEM/tools/document_governance.py --root .
python -m unittest discover -s docs/WRITING_SYSTEM/tests -v
```

- `writing_lint.py`: conservative language-script and whitespace checks.
- `markdown_integrity.py`: relative Markdown file links and heading fragments in supplied files.
- `terminology_lint.py`: explicit aliases from a provisional Writing System registry; no semantic inference.
- `document_governance.py`: validates document IDs, unique paths, repository containment, lifecycle status, semantic version, review dates, successor metadata and evidence required for `VALIDATED` status.

The document registry is `tools/document-registry.json`; its schema is `schemas/document-registry.schema.json`. It is a scoped index for this subsystem, not a replacement for EKTA's asset registry or governance policy. `docs/CANONICAL_ARTIFACT_POLICY.md` remains the lifecycle policy authority.

All tools are read-only and offline. Unreviewed and overdue documents produce warnings; structural and lifecycle-integrity violations are errors. The initial registry uses reviewed_at: null until an actual human review is recorded. No automatic rewriting or status promotion occurs. The terminology registry is provisional. External URL availability, semantic citation validity, full CommonMark behavior, visual bidi rendering, grammar, factual accuracy and translation quality are not guaranteed by these tools.
