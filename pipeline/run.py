"""Command-line entry point: python -m pipeline.run"""

from __future__ import annotations

import argparse
from pathlib import Path

from .clean import clean
from .io import read_transactions, write_csv


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Run the transaction ETL.")
    parser.add_argument("--input", default="data/raw/transactions.csv")
    parser.add_argument("--out-dir", default="data/out")
    args = parser.parse_args(argv)

    df = clean(read_transactions(args.input))
    write_csv(df, Path(args.out_dir) / "clean.csv")
    print(f"wrote {len(df)} rows to {Path(args.out_dir) / 'clean.csv'}")


if __name__ == "__main__":
    main()
