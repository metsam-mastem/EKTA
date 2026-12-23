# Writing System tools

Run from the repository root:

```bash
python docs/WRITING_SYSTEM/tools/writing_lint.py docs/WRITING_SYSTEM/*.md
python docs/WRITING_SYSTEM/tools/markdown_integrity.py docs/WRITING_SYSTEM/*.md
python -m unittest discover -s docs/WRITING_SYSTEM/tests -v
```

`writing_lint.py` performs conservative language-script and whitespace checks. `markdown_integrity.py` validates relative file links and Markdown heading fragments within the supplied files. Both tools are read-only and offline; external URL availability, reference semantics, renderer-specific anchors, HTML links, and links outside the supplied documents are not validated. Findings are never auto-fixed. Neither tool validates grammar, semantic accuracy, translation quality, or visual bidi rendering.
