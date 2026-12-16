# Lever 4: be concise (slide 22)

Two runs from baseline, same model, new chat each time. Watch the **output** tokens.

**Verbose**
```
Hi Copilot! I was wondering if you could maybe take a look at the pipeline and, if it's not too much trouble, add some kind of check for the amounts, because sometimes they might be wrong, I think...
```

**Concise**
```
In pipeline/clean.py, reject rows where amount is null or <= 0 and write them to rejects.csv. Add a pytest. Code only, no explanation.
```

The verbose prompt is vague on purpose: the agent has to explore more and
usually explains more. Record input, output and credits for both.
