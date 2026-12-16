# Lever 3: cache (slides 20–21)

Two short sessions with the same three questions. Only difference: in run 2
you switch model before turn 3. Read-only questions, so no reset is needed
between them, but start a new chat for each run.

**Turn 1**
```
Explain what pipeline/clean.py does in three bullets.
```

**Turn 2**
```
Which functions in pipeline/ have no tests yet?
```

**Turn 3**
```
Suggest one more test for clean(). Don't write it, just describe it.
```

- **Run 1 (control):** same model for all three turns.
- **Run 2 (cache break):** switch to a different model before turn 3.

Then open Agent Debug Logs:
- **Summary**: compare cache reuse between the two runs.
- **Cache Explorer**: in run 2, compare the requests of turn 2 and turn 3
  and show where the prefix stops matching.

Optional: in run 1, wait 10+ minutes before turn 3 to show a cache that expired.
