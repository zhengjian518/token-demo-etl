"""Reading and writing transaction files."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

RAW_COLUMNS = [
    "transaction_id",
    "account_id",
    "iban",
    "amount",
    "currency",
    "booked_at",
    "description",
]


def read_transactions(path: str | Path) -> pd.DataFrame:
    """Read a raw transactions CSV. Every column is kept as text; empty cells stay ''."""
    df = pd.read_csv(path, dtype=str, keep_default_na=False)
    missing = set(RAW_COLUMNS) - set(df.columns)
    if missing:
        raise ValueError(f"missing columns: {sorted(missing)}")
    return df[RAW_COLUMNS]


def write_csv(df: pd.DataFrame, path: str | Path) -> None:
    """Write a DataFrame to CSV, creating the folder if needed."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)
