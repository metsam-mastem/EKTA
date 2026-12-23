# Writing System tools

Run from the repository root:

```bash
python docs/WRITING_SYSTEM/tools/writing_lint.py docs/WRITING_SYSTEM/*.md
python -m unittest discover -s docs/WRITING_SYSTEM/tests -v
```

The linter is intentionally conservative and read-only. Findings are suggestions, not automatic edits. It does not validate grammar, semantic accuracy, translation quality, link availability, or visual bidi rendering.
