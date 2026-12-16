# One-time setup on Windows (PowerShell), run from the repo root:
#   .\scripts\setup_repo.ps1
$ErrorActionPreference = "Stop"

python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt

.\.venv\Scripts\python scripts\generate_data.py
.\.venv\Scripts\python -m pytest -q

git init
git add .
git commit -m "Baseline for token demo"
git tag -f baseline
Write-Host "Ready. Baseline tagged as 'baseline'."
