# How to run a measured demo

Same rules for every run, so the numbers are comparable.

## Before each run
1. `.\scripts\reset.ps1` (or `bash scripts/reset.sh`): back to the `baseline` tag.
2. Close **all** editor tabs. Open files can be sent as context and skew the numbers.
3. Start a **new chat** in agent mode.
4. Pick the model for this run and do not switch it during the run
   (except in the lever 3 demo, where switching is the point).

## During the run
- Paste the prompts exactly as written, one per turn.
- If the agent asks a question, reply `Use your judgement.` and count it as a turn.
- Allow the agent to run terminal commands (`pytest`, `python -m pipeline.run`).

## After the run
Read the numbers and write them into `demo/results-template.csv`:
- **Context window control** in the chat input: session credits and token breakdown.
- **Agent Debug Logs › Summary**: total tokens, tool calls, duration, cache reuse.
- Run `pytest -q` yourself and note how many tests pass.

Run each scenario **3 times** and use the average on the slides. LLM output varies
from run to run; one run proves nothing.

## Which file goes with which slide
| File | Slide |
|---|---|
| `A-drip-feed.md`, `B-upfront-spec.md` | 13–15 (experiment) |
| `lever1-compress.md` | 18 |
| `lever2-model-choice.md` | 19 |
| `lever3-cache.md` | 20–21 |
| `lever4-concise.md` | 22 |
