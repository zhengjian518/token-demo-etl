"""Basic cleaning of raw transactions."""

from __future__ import annotations

import pandas as pd


def clean(df: pd.DataFrame) -> pd.DataFrame:
    """Trim text, normalise IBAN and currency, parse booking timestamps as UTC.

    Amounts stay as text here. Nothing is rejected yet.
    """
    out = df.copy()
    for col in out.columns:
        out[col] = out[col].astype(str).str.strip()
    out["iban"] = out["iban"].str.replace(" ", "", regex=False).str.upper()
    out["currency"] = out["currency"].str.upper()
    out["booked_at"] = pd.to_datetime(out["booked_at"], utc=True)
    return out
