# token-demo-etl

A deliberately small transaction ETL (Python, pandas, pytest) used to **measure
GitHub Copilot token usage** in the "Every token counts" hackathon talk.
All data is synthetic: IBANs use the made-up bank code `DEMO`.

## What's in the baseline
| Path | Contents |
|---|---|
| `pipeline/io.py` | `read_transactions()`, `write_csv()` |
| `pipeline/clean.py` | `clean()`: trim text, normalise IBAN and currency, parse UTC timestamps |
| `pipeline/validate.py` | `validate_iban()` (mod-97), **no tests yet** (used in lever 2) |
| `pipeline/run.py` | `python -m pipeline.run` → `data/out/clean.csv` |
| `data/raw/transactions.csv` | 1,000 rows, ~5% deliberately dirty (empty IBAN/amount, zero amount, messy currency) |
| `data/fx_rates.csv` | Static demo FX rates, not market data |
| `tests/` | 4 fast unit tests, plus 300 noisy row-level tests marked `contract` (skipped by default) |
| `scripts/` | data generator, data patcher, setup and reset scripts |
| `demo/` | the exact prompts for every demo, the run protocol and a results sheet |

Not implemented on purpose (that is what Copilot builds in the experiment):
rejects, EUR conversion, daily totals, data quality report.

## Setup (once)
Windows:
```
.\scripts\setup_repo.ps1
```
macOS/Linux:
```
bash scripts/setup_repo.sh
```
This creates `.venv`, installs pandas and pytest, runs the tests, commits
everything and tags the commit `baseline`.

## Before every demo run
```
.\scripts\reset.ps1        # or: bash scripts/reset.sh
```
Then close all editor tabs and start a new chat. Full rules: `demo/00-protocol.md`.

## Useful commands
```
pytest                     # fast unit tests
pytest -m contract -v      # 300 noisy tests, for the compression demo
python -m pipeline.run     # run the pipeline
python scripts/generate_data.py --seed 43   # regenerate different data
```
