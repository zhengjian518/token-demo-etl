# Scenario B: upfront spec (1 turn)

Same requirements as scenario A, in one prompt with constraints and "done" criteria.

```
Implement the following in this repo. Use pandas, keep amounts as decimal.Decimal (never float), and do not add dependencies.

1. Rejects (pipeline/rejects.py): split_rejects(df) -> (valid, rejects). A row is rejected when iban or amount is empty after cleaning. rejects gets a reason column: missing_iban or missing_amount (missing_iban wins if both are empty).
2. FX (pipeline/fx.py): load_fx_rates(path) reads data/fx_rates.csv into {currency: Decimal}. to_eur(df, rates) adds amount_eur = Decimal(amount) * rate, rounded to 2 decimals with ROUND_HALF_UP. An unknown currency raises ValueError naming the currency.
3. Daily totals (pipeline/aggregate.py): daily_totals(df) returns one row per account_id and booking date (UTC) with total_eur (Decimal, 2 decimals) and tx_count.
4. Data quality (pipeline/quality.py): quality_report(raw_df, rejects_df) returns a dict with rows_in, rows_valid, rows_rejected, reject_rate (float, 4 decimals) and rejects_by_reason.
5. Wire it into pipeline/run.py so it writes data/out/clean.csv, data/out/rejects.csv, data/out/daily_totals.csv and data/out/dq_report.json.
6. Tests in tests/ using small in-memory DataFrames: both reject reasons, the rounding rule, the unknown-currency error, two transactions on the same day being summed, and the reject rate.

Done when pytest passes and python -m pipeline.run writes all four files. Run both at the end and fix anything that fails.
```
