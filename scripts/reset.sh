#!/usr/bin/env bash
# Put the repo back to the baseline before every run (macOS/Linux).
# WARNING: throws away every change made since the baseline, including new files.
#   bash scripts/reset.sh
set -euo pipefail

git reset --hard baseline
git clean -fd -e .venv
rm -rf data/out
echo "Reset to baseline. Now: close all editor tabs and start a NEW chat."
