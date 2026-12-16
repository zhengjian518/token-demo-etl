#!/usr/bin/env bash
# One-time setup on macOS/Linux, run from the repo root:
#   bash scripts/setup_repo.sh
set -euo pipefail

python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt

.venv/bin/python scripts/generate_data.py
.venv/bin/python -m pytest -q

git init
git add .
git commit -m "Baseline for token demo"
git tag -f baseline
echo "Ready. Baseline tagged as 'baseline'."
