from pathlib import Path

import pandas as pd
import pytest

from pipeline.clean import clean
from pipeline.io import RAW_COLUMNS, read_transactions


def test_clean_trims_and_normalises(raw_df):
    out = clean(raw_df)
    assert out.loc[0, "iban"] == "NL91DEMO0123456789"
    assert out.loc[1, "currency"] == "USD"
    assert out.loc[1, "amount"] == "3.20"


def test_clean_parses_timestamps_as_utc(raw_df):
    out = clean(raw_df)
    assert str(out["booked_at"].dt.tz) == "UTC"
    assert out.loc[2, "booked_at"] == pd.Timestamp("2026-11-02T08:15:00Z")


def test_read_transactions_requires_all_columns(tmp_path: Path):
    path = tmp_path / "bad.csv"
    path.write_text("transaction_id,amount\nT1,1.00\n", encoding="utf-8")
    with pytest.raises(ValueError, match="missing columns"):
        read_transactions(path)


def test_read_transactions_keeps_empty_cells_as_text(tmp_path: Path):
    path = tmp_path / "ok.csv"
    header = ",".join(RAW_COLUMNS)
    path.write_text(header + "\nT1,ACC001,,,EUR,2026-11-01T09:00:00Z,x\n", encoding="utf-8")
    df = read_transactions(path)
    assert df.loc[0, "iban"] == ""
    assert df.loc[0, "amount"] == ""
