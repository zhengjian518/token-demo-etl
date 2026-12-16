"""Row-level checks on the raw file, one test per row.

Marked `contract` and skipped by default (see pyproject.toml). They exist to
produce long, noisy `pytest -v` output for the tool-output-compression demo:

    pytest -m contract -v
"""

from pathlib import Path

import pandas as pd
import pytest

RAW = Path(__file__).resolve().parents[1] / "data" / "raw" / "transactions.csv"
FX = Path(__file__).resolve().parents[1] / "data" / "fx_rates.csv"
ROWS_CHECKED = 300

_raw = pd.read_csv(RAW, dtype=str, keep_default_na=False)
_known = set(pd.read_csv(FX, dtype=str)["currency"])

pytestmark = pytest.mark.contract


@pytest.mark.parametrize("i", range(ROWS_CHECKED))
def test_raw_row_contract(i):
    row = _raw.iloc[i]
    assert row["transaction_id"].startswith("T")
    assert row["currency"].strip().upper() in _known
    pd.Timestamp(row["booked_at"])
