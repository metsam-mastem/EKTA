# Writing System tools

Run from the repository root:

```bash
python docs/WRITING_SYSTEM/tools/writing_lint.py docs/WRITING_SYSTEM/*.md
python docs/WRITING_SYSTEM/tools/markdown_integrity.py docs/WRITING_SYSTEM/*.md
python docs/WRITING_SYSTEM/tools/terminology_lint.py docs/WRITING_SYSTEM/*.md
python -m unittest discover -s docs/WRITING_SYSTEM/tests -v
```

- `writing_lint.py` performs conservative language-script and whitespace checks.
- `markdown_integrity.py` validates relative Markdown file links and heading fragments within the supplied files.
- `terminology_lint.py` reads the provisional `terminology.json` registry and reports non-canonical aliases. The registry is explicitly scoped to the Writing System and is not yet EKTA's repository-wide canonical glossary.

All tools are read-only and offline. External URL availability, reference semantics, renderer-specific anchors, HTML links, and links outside supplied documents are not validated. Findings are never auto-fixed. The terminology checker does not infer synonyms or semantic equivalence, and its small initial registry is not authoritative. No tool validates grammar, factual accuracy, translation quality, or visual bidi rendering.
