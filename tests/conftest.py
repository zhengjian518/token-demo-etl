import pandas as pd
import pytest


@pytest.fixture
def raw_df() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "transaction_id": ["T1", "T2", "T3"],
            "account_id": ["ACC001", "ACC001", "ACC002"],
            "iban": [" nl91demo0123456789 ", "NL91DEMO0123456789", ""],
            "amount": ["10.50", " 3.20 ", ""],
            "currency": ["EUR", " usd ", "GBP"],
            "booked_at": ["2026-11-01T09:00:00Z", "2026-11-01T17:30:00Z", "2026-11-02T08:15:00Z"],
            "description": ["Groceries", "Card payment", "Refund"],
        }
    )
