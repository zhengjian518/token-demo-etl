# Put the repo back to the baseline before every run (Windows PowerShell).
# WARNING: throws away every change made since the baseline, including new files.
#   .\scripts\reset.ps1
$ErrorActionPreference = "Stop"

git reset --hard baseline
git clean -fd -e .venv
if (Test-Path data\out) { Remove-Item data\out -Recurse -Force }
Write-Host "Reset to baseline. Now: close all editor tabs and start a NEW chat."
