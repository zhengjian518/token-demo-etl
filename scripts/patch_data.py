"""Change the description of ~40 scattered rows in the raw file.

Used in the tool-output-compression demo: afterwards `git diff` produces
many small hunks spread over a long file, which is noisy terminal output.
"""

from __future__ import annotations

import csv
import random
from pathlib import Path

PATH = Path("data/raw/transactions.csv")


def main() -> None:
    with PATH.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        fields = reader.fieldnames
        rows = list(reader)

    rng = random.Random(7)
    for idx in sorted(rng.sample(range(len(rows)), 40)):
        rows[idx]["description"] = rows[idx]["description"] + " (corrected)"

    with PATH.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    print(f"patched 40 rows in {PATH}")


if __name__ == "__main__":
    main()
