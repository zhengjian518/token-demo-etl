"""Command-line entry point: python -m pipeline.run"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Also allow running this file directly (python pipeline/run.py, or the
# editor's Run button), not only as python -m pipeline.run.
if not __package__:
    sys.path[0] = str(ROOT)

from pipeline.clean import clean
from pipeline.io import read_transactions, write_csv


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Run the transaction ETL.")
    parser.add_argument("--input", default=ROOT / "data" / "raw" / "transactions.csv")
    parser.add_argument("--out-dir", default=ROOT / "data" / "out")
    args = parser.parse_args(argv)

    df = clean(read_transactions(args.input))
    write_csv(df, Path(args.out_dir) / "clean.csv")
    print(f"wrote {len(df)} rows to {Path(args.out_dir) / 'clean.csv'}")


if __name__ == "__main__":
    main()
