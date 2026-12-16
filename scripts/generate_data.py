"""Generate synthetic transactions for the demo. No real accounts or people.

IBANs use the made-up bank code DEMO with valid NL check digits, plus a few
with deliberately wrong check digits. Some rows are dirty on purpose:
empty IBAN, empty amount, zero amount, lower-case currency with spaces.

    python scripts/generate_data.py            # seed 42, 1000 rows
    python scripts/generate_data.py --seed 43  # different data
"""

from __future__ import annotations

import argparse
import csv
import random
from datetime import datetime, timedelta, timezone
from pathlib import Path

CURRENCIES = ["EUR", "USD", "GBP", "CHF"]
CURRENCY_WEIGHTS = [70, 15, 10, 5]
DESCRIPTIONS = [
    "Card payment", "Salary", "Rent", "Groceries", "Online order",
    "Transfer", "Refund", "Utilities", "Insurance", "Subscription",
]


def nl_iban(rng: random.Random) -> str:
    bban = "DEMO" + "".join(str(rng.randint(0, 9)) for _ in range(10))
    rearranged = bban + "NL00"
    digits = "".join(str(int(ch, 36)) for ch in rearranged)
    check = 98 - int(digits) % 97
    return f"NL{check:02d}{bban}"


def broken_iban(rng: random.Random) -> str:
    good = nl_iban(rng)
    wrong = (int(good[2:4]) + 1) % 100
    return f"NL{wrong:02d}{good[4:]}"


def generate(seed: int, rows: int) -> list[dict[str, str]]:
    rng = random.Random(seed)
    accounts = [(f"ACC{n:03d}", nl_iban(rng)) for n in range(1, 26)]
    accounts += [(f"ACC{n:03d}", broken_iban(rng)) for n in range(26, 29)]
    start = datetime(2026, 11, 1, tzinfo=timezone.utc)

    out = []
    for i in range(1, rows + 1):
        account_id, iban = rng.choice(accounts)
        amount = round(rng.lognormvariate(3.5, 1.0), 2)
        if rng.random() < 0.05:
            amount = -amount
        currency = rng.choices(CURRENCIES, CURRENCY_WEIGHTS)[0]
        booked_at = start + timedelta(seconds=rng.randint(0, 14 * 24 * 3600))
        row = {
            "transaction_id": f"T{i:05d}",
            "account_id": account_id,
            "iban": iban,
            "amount": f"{amount:.2f}",
            "currency": currency,
            "booked_at": booked_at.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "description": rng.choice(DESCRIPTIONS),
        }
        r = rng.random()
        if r < 0.02:
            row["iban"] = ""
        elif r < 0.04:
            row["amount"] = ""
        elif r < 0.05:
            row["amount"] = "0.00"
        elif r < 0.08:
            row["currency"] = f" {currency.lower()} "
        out.append(row)
    return out


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--rows", type=int, default=1000)
    parser.add_argument("--out", default="data/raw/transactions.csv")
    args = parser.parse_args()

    rows = generate(args.seed, args.rows)
    path = Path(args.out)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"wrote {len(rows)} rows to {path}")


if __name__ == "__main__":
    main()
