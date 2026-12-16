# Lever 1: tool output compression (slide 18)

Two runs of the same prompt: setting **off**, then setting **on**. Same model both times.

Setting, in VS Code `settings.json`:
```
"chat.tools.compressOutput.enabled": true
```

Prompt (paste in a new chat after `reset`):
```
Run python scripts/patch_data.py, then run git diff data/raw/transactions.csv and pytest -m contract -v. Tell me in two sentences what changed in the data and whether all contract tests pass.
```

Why this prompt: `patch_data.py` edits 40 scattered rows, so `git diff` prints
many small hunks across a 1,000-row file, and `pytest -m contract -v` prints
300 test lines. That is exactly the noisy terminal output compression targets.

Compare in Agent Debug Logs › Summary: input tokens and credits, off vs. on.
